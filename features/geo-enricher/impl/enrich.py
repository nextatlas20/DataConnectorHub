"""Geocoding enrichment for address columns."""

from dataclasses import dataclass


@dataclass
class GeoPoint:
    lat: float
    lon: float


def enrich_row(row: dict, gazetteer: dict) -> dict:
    key = (row.get("street", ""), row.get("city", ""), row.get("country", ""))
    point = gazetteer.get(key)
    if point is None:
        row["geo"] = None
        return row
    row["geo"] = GeoPoint(lat=point[0], lon=point[1])
    return row
