"""NESO Data Portal (api.neso.energy, CKAN). No key.

Used for discovery and for slower-moving context datasets (embedded wind/solar forecasts,
historic demand). CKAN gives us package_search + datastore_search.
"""
from __future__ import annotations

from ..http import get_json

BASE = "https://api.neso.energy/api/3/action"


class NesoPortalCollector:
    name = "neso_portal"

    def search(self, query: str, rows: int = 10) -> list[dict]:
        payload = get_json(f"{BASE}/package_search", {"q": query, "rows": rows})
        out = []
        for pkg in payload["result"]["results"]:
            for res in pkg.get("resources", []):
                out.append({
                    "dataset": pkg["name"], "title": pkg.get("title"),
                    "resource_id": res["id"], "resource_name": res.get("name"),
                    "format": res.get("format"), "datastore": bool(res.get("datastore_active")),
                })
        return out

    def datastore(self, resource_id: str, limit: int = 1000, offset: int = 0,
                  filters: str | None = None) -> list[dict]:
        params = {"resource_id": resource_id, "limit": limit, "offset": offset}
        if filters:
            params["filters"] = filters
        payload = get_json(f"{BASE}/datastore_search", params)
        return payload["result"]["records"]
