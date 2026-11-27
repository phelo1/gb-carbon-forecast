"""Elexon Insights Solution API (data.elexon.co.uk/bmrs/api/v1). No key.

Pulls: generation by fuel type (FUELHH), day-ahead wind forecast (WINDFOR),
day-ahead demand forecast (NDF/TSDF) and market index price (MID) for the "cheapest" half.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timedelta

from ..http import chunks, get_json, iso_z, parse_ts

BASE = "https://data.elexon.co.uk/bmrs/api/v1"


class ElexonCollector:
    name = "elexon"

    def fuel_mix(self, start: datetime, end: datetime) -> list[dict]:
        """Half-hourly MW by fuel type, pivoted wide (gen_ccgt_mw, gen_wind_mw, ...)."""
        wide: dict[str, dict] = defaultdict(dict)
        for a, b in chunks(start, end, timedelta(days=6)):
            payload = get_json(f"{BASE}/datasets/FUELHH", {
                "publishDateTimeFrom": iso_z(a), "publishDateTimeTo": iso_z(b), "format": "json"})
            for r in payload.get("data", []):
                ts = parse_ts(r["startTime"]).isoformat()
                wide[ts]["ts_utc"] = ts
                wide[ts][f"gen_{r['fuelType'].lower()}_mw"] = r["generation"]
        return [wide[k] for k in sorted(wide)]

    def wind_forecast(self, start: datetime, end: datetime) -> list[dict]:
        payload = get_json(f"{BASE}/forecast/generation/wind",
                           {"from": iso_z(start), "to": iso_z(end), "format": "json"})
        latest: dict[str, dict] = {}
        for r in payload.get("data", []):
            ts = parse_ts(r["startTime"]).isoformat()
            pub = parse_ts(r["publishTime"])
            if ts not in latest or pub > latest[ts]["_pub"]:
                latest[ts] = {"ts_utc": ts, "wind_fc_mw": r["generation"], "_pub": pub,
                              "wind_fc_published_utc": pub.isoformat()}
        return [{k: v for k, v in latest[k].items() if k != "_pub"} for k in sorted(latest)]

    def demand_forecast(self, start: datetime, end: datetime) -> list[dict]:
        payload = get_json(f"{BASE}/forecast/demand/day-ahead/latest",
                           {"from": iso_z(start), "to": iso_z(end), "format": "json"})
        return [{
            "ts_utc": parse_ts(r["startTime"]).isoformat(),
            "nd_fc_mw": r.get("nationalDemand"),
            "tsd_fc_mw": r.get("transmissionSystemDemand"),
        } for r in sorted(payload.get("data", []), key=lambda r: r["startTime"])]

    def market_price(self, start: datetime, end: datetime) -> list[dict]:
        """Market Index Data, GBP/MWh. Keep the APX provider; N2EX often reports zero volume."""
        rows: dict[str, dict] = {}
        for a, b in chunks(start, end, timedelta(days=6)):
            payload = get_json(f"{BASE}/balancing/pricing/market-index",
                               {"from": iso_z(a), "to": iso_z(b), "format": "json"})
            for r in payload.get("data", []):
                if r.get("dataProvider") != "APXMIDP" or not r.get("volume"):
                    continue
                ts = parse_ts(r["startTime"]).isoformat()
                rows[ts] = {"ts_utc": ts, "price_gbp_mwh": r["price"], "price_volume_mwh": r["volume"]}
        return [rows[k] for k in sorted(rows)]


# Elexon keeps every published version of its forecasts, so we can rebuild "what was known at
# issue time T" for any past T. Field holding the value differs per dataset.
VINTAGE_FIELDS = {"WINDFOR": "generation", "NDF": "demand", "TSDF": "demand"}


def forecast_vintages(dataset: str, start: datetime, end: datetime) -> list[dict]:
    """Every published version of a forecast dataset with publishTime in [start, end)."""
    field = VINTAGE_FIELDS[dataset]
    out: list[dict] = []
    for a, b in chunks(start, end, timedelta(days=1)):
        payload = get_json(f"{BASE}/datasets/{dataset}", {
            "publishDateTimeFrom": iso_z(a), "publishDateTimeTo": iso_z(b), "format": "json"})
        for r in payload.get("data", []):
            if dataset in ("NDF", "TSDF") and r.get("boundary") not in (None, "N"):
                continue
            out.append({"published_utc": parse_ts(r["publishTime"]).isoformat(),
                        "ts_utc": parse_ts(r["startTime"]).isoformat(),
                        "value": r[field]})
    out.sort(key=lambda r: (r["ts_utc"], r["published_utc"]))
    return out
