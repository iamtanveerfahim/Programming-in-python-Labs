# Lab 07 - Section 2: Introduction to Pandas (Series and DataFrame)
# Topics: pandas Series, DataFrame, index, shape, columns
# Dataset: Dhaka road network from the UddharNow project (dhaka_road_segments.csv, one row per road segment)

import pandas as pd

from common import heading

heading("Series: a one-dimensional labelled array")
# Car speeds (km/h) the UddharNow router uses for four road classes.
speeds = pd.Series([35, 25, 20, 12], index=["trunk", "primary", "secondary", "residential"], name="car_speed_kmh")
print(speeds)
print("\nFastest road class:", speeds.idxmax())
print("Average speed:", speeds.mean(), "km/h")

heading("DataFrame: a two-dimensional table of rows and columns")
# Three Dhaka areas used as quick picks in our app.
areas = pd.DataFrame({
    "area": ["Mirpur 10", "Karwan Bazar", "Motijheel"],
    "lat": [23.8069, 23.7509, 23.7330],
    "lng": [90.3687, 90.3935, 90.4172],
    "fire_engines_nearby": [1, 1, 1],
})
print(areas)
print("\nShape:", areas.shape)
print("Columns:", list(areas.columns))
