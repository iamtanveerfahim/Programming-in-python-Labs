# Lab 07 - Dataset preparation: build dhaka_road_segments.csv from the UddharNow project
# Source: the Dhaka road network the project downloaded from OpenStreetMap
#         (backend/data/graph/dhaka_all.json.gz) and its place list (dhaka_places.json.gz).
# Each row is one road segment: one direction of travel between two junctions.
# Usage:  python make_dataset.py [path to the project's backend/data/graph folder]
# Map data (c) OpenStreetMap contributors, ODbL.

import csv
import gzip
import json
import math
import sys
from pathlib import Path

import numpy as np

PROJECT_DATA = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(r"G:\UddharNow\backend\data\graph")
OUT = Path(__file__).with_name("dhaka_road_segments.csv")

# Car speeds per road class, the same values the UddharNow router uses (km/h).
CAR_SPEED_KMH = {
    "motorway": 50, "motorway_link": 35, "trunk": 35, "trunk_link": 25, "primary": 25,
    "primary_link": 20, "secondary": 20, "secondary_link": 18, "tertiary": 18, "tertiary_link": 15,
    "residential": 12, "unclassified": 12, "living_street": 8, "service": 8,
}
FOOT_ONLY = {"footway", "path", "pedestrian", "steps", "corridor", "elevator", "bridleway", "cycleway", "track"}
ROAD_GROUP = {
    "motorway": "Major", "motorway_link": "Major", "trunk": "Major", "trunk_link": "Major",
    "primary": "Major", "primary_link": "Major",
    "secondary": "Minor", "secondary_link": "Minor", "tertiary": "Minor", "tertiary_link": "Minor",
    "residential": "Local", "unclassified": "Local", "living_street": "Local", "service": "Local",
}
AREA_KINDS = {"suburb", "neighbourhood", "quarter"}


def name_script(name: str) -> str:
    if not name:
        return "None"
    bangla = any("\u0980" <= ch <= "\u09ff" for ch in name)
    latin = any(ch.isascii() and ch.isalpha() for ch in name)
    return "Mixed" if bangla and latin else ("Bangla" if bangla else "English")


def bearing(a, b) -> float:
    lat1, lat2 = math.radians(a[0]), math.radians(b[0])
    d_lng = math.radians(b[1] - a[1])
    x = math.sin(d_lng) * math.cos(lat2)
    y = math.cos(lat1) * math.sin(lat2) - math.sin(lat1) * math.cos(lat2) * math.cos(d_lng)
    return (math.degrees(math.atan2(x, y)) + 360) % 360


def main() -> None:
    graph = json.load(gzip.open(PROJECT_DATA / "dhaka_all.json.gz"))
    places = json.load(gzip.open(PROJECT_DATA / "dhaka_places.json.gz"))["places"]
    areas = [p for p in places if p["kind"] in AREA_KINDS]
    area_lat = np.radians([p["lat"] for p in areas])
    area_lng = np.radians([p["lng"] for p in areas])

    pairs = {(e[0], e[1]) for e in graph["edges"]}
    rows = []
    for i, (src, dst, length, highway, name, points) in enumerate(graph["edges"], start=1):
        mid = points[len(points) // 2]
        # nearest named area (haversine to every area at once)
        lat, lng = math.radians(mid[0]), math.radians(mid[1])
        h = np.sin((area_lat - lat) / 2) ** 2 + np.cos(lat) * np.cos(area_lat) * np.sin((area_lng - lng) / 2) ** 2
        dist = 2 * 6_371_000 * np.arcsin(np.sqrt(h))
        nearest = int(np.argmin(dist))
        car_allowed = highway not in FOOT_ONLY
        speed = CAR_SPEED_KMH.get(highway, 12) if car_allowed else None
        rows.append({
            "segment_id": i,
            "from_node": src,
            "to_node": dst,
            "road_class": highway,
            "road_group": ROAD_GROUP.get(highway, "Footpath" if highway in FOOT_ONLY else "Local"),
            "road_name": name or "",
            "is_named": bool(name),
            "name_script": name_script(name or ""),
            "length_m": round(length, 1),
            "shape_points": len(points),
            "one_way": (dst, src) not in pairs,
            "car_allowed": car_allowed,
            "car_speed_kmh": speed,
            "car_time_s": round(length / (speed / 3.6), 1) if speed else None,
            "bearing_deg": round(bearing(points[0], points[-1]), 1),
            "mid_lat": round(mid[0], 6),
            "mid_lng": round(mid[1], 6),
            "area": areas[nearest]["name"],
            "area_distance_m": round(float(dist[nearest]), 1),
        })

    with open(OUT, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} rows, {len(rows[0])} columns -> {OUT.name}")


if __name__ == "__main__":
    main()
