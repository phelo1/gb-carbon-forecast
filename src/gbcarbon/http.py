"""Tiny stdlib HTTP + time helpers shared by every collector (no third-party deps)."""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

USER_AGENT = "gb-carbon-forecast/0.1 (+https://github.com/)"


class SourceError(RuntimeError):
    """A data source failed in a way the caller should record, not crash on."""


def get_json(url: str, params: dict | None = None, retries: int = 3, timeout: int = 30) -> dict | list:
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    last: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:  # 4xx is not worth retrying except 429
            body = e.read().decode("utf-8", "replace")[:300]
            if e.code != 429 and 400 <= e.code < 500:
                raise SourceError(f"HTTP {e.code} for {url}: {body}") from e
            last = SourceError(f"HTTP {e.code} for {url}: {body}")
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            last = e
        time.sleep(2 ** attempt)
    raise SourceError(f"giving up on {url}: {last}")


_PRETTY = re.compile(r"^\w{3} (\d{4}-\d{2}-\d{2}) (\d{1,2}):(\d{2}) (AM|PM) \(UTC([+-]\d{2}):(\d{2})\)$")


def parse_ts(value: str) -> datetime:
    """Parse API timestamps to aware UTC datetimes.

    Handles ISO-8601 ('2026-11-26T20:30Z', '...+00:00') and the human-readable form some
    proxies rewrite them into ('Thu 2026-11-26 11:30 PM (UTC+03:00)').
    """
    v = value.strip()
    m = _PRETTY.match(v)
    if m:
        d, hh, mm, ampm, oh, om = m.groups()
        h = int(hh) % 12 + (12 if ampm == "PM" else 0)
        sign = 1 if oh.startswith("+") else -1
        tz = timezone(sign * timedelta(hours=abs(int(oh)), minutes=int(om)))
        dt = datetime.fromisoformat(d).replace(hour=h, minute=int(mm), tzinfo=tz)
        return dt.astimezone(timezone.utc)
    if v.endswith("Z"):
        v = v[:-1] + "+00:00"
    dt = datetime.fromisoformat(v)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def iso_z(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


def chunks(start: datetime, end: datetime, step: timedelta):
    cur = start
    while cur < end:
        nxt = min(cur + step, end)
        yield cur, nxt
        cur = nxt
