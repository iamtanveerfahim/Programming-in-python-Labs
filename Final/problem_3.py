# Lab 07 - Problem 3: Sorting and Aggregation
# Topics: sort_values, nlargest, mean, median, max, min, value_counts, groupby
# Dataset: Dhaka road network from the UddharNow project (dhaka_road_segments.csv, one row per road segment)

from common import heading, load_dataset

df = load_dataset()

heading("1. Sort by length, ascending (shortest first)")
print(df.sort_values(by="length_m")[["road_class", "road_name", "length_m"]].head(10))

heading("2. Sort by car travel time, descending (slowest first)")
print(df.sort_values(by="car_time_s", ascending=False)[["road_class", "road_name", "length_m", "car_time_s"]].head(10))

heading("Extra: sort by two columns (road group, then longest first)")
print(df.sort_values(by=["road_group", "length_m"], ascending=[True, False])[["road_group", "road_class", "length_m"]].head(10))

heading("3. The 10 longest segments")
print(df.nlargest(10, "length_m")[["road_class", "road_name", "length_m", "area"]])

heading("4. Average and median length")
print("Average length:", round(df["length_m"].mean(), 1), "m")
print("Median length: ", round(df["length_m"].median(), 1), "m")

heading("5. Maximum and minimum length")
print("Longest segment: ", df["length_m"].max(), "m")
print("Shortest segment:", df["length_m"].min(), "m")

heading("6. Count values of a categorical attribute (road class)")
print(df["road_class"].value_counts())

heading("7. Group by road group and average the length")
print(df.groupby("road_group")["length_m"].mean().round(1).sort_values(ascending=False))

print("""
Explanation:
- Residential streets are by far the most common class (about 56 % of segments).
- Major roads have the longest segments on average, because junctions on main roads are further
  apart; local streets are short.
- The longest single segment is part of the Dhaka-Demra highway (about 4.5 km), followed by
  stretches of the Dhaka-Mawa and Dhaka Elevated Expressways.
""")
