"""Octopus Energy Agile tariff (api.octopus.energy, no key): the real half-hourly retail price a
GB household pays, published around 16:00 UK time for the next day. This is "cheapest" for users.
"""
from __future__ import annotations

from datetime import datetime

from ..http import get_json, iso_z, parse_ts

BASE = "https://api.octopus.energy/v1/products"
REGIONS = {  # DNO region letters used in tariff codes
    "A": "Eastern England", "B": "East Midlands", "C": "London", "D": "Merseyside & North Wales",
    "E": "West Midlands", "F": "North Eastern England", "G": "North Western England",
    "H": "Southern England", "J": "South Eastern England", "K": "Southern Wales",
    "L": "South Western England", "M": "Yorkshire", "N": "Southern Scotland", "P": "Northern Scotland",
}


class OctopusAgileCollector:
    name = "octopus_agile"

    def product_code(self) -> str:
        payload = get_json(f"{BASE}/", {"brand": "OCTOPUS_ENERGY", "is_business": "false"})
        codes = sorted(p["code"] for p in payload["results"]
                       if p["code"].startswith("AGILE-") and "OUTGOING" not in p["code"])
        if not codes:
            raise RuntimeError("no Agile import product listed")
        return codes[-1]

    def rates(self, start: datetime, end: datetime, region: str = "C") -> list[dict]:
        code = self.product_code()
        tariff = f"E-1R-{code}-{region}"
        payload = get_json(f"{BASE}/{code}/electricity-tariffs/{tariff}/standard-unit-rates/",
                           {"period_from": iso_z(start), "period_to": iso_z(end), "page_size": 1500})
        rows = [{"ts_utc": parse_ts(r["valid_from"]).isoformat(), "price_p_kwh": r["value_inc_vat"]}
                for r in payload["results"]]
        return sorted(rows, key=lambda r: r["ts_utc"])
