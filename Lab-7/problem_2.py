# Lab 07 - Problem 2: Data Filtering
# Topics: column selection, loc, iloc, boolean filters, multiple conditions
# Dataset: Dhaka road network from the UddharNow project (dhaka_road_segments.csv, one row per road segment)

from common import heading, load_dataset

df = load_dataset()

heading("1. Two individual columns")
print(df["road_class"])
print()
print(df["length_m"])

heading("2. Three columns at once")
print(df[["road_name", "road_class", "length_m"]])

heading("3. Rows by label with loc (rows 0 to 4)")
print(df.loc[0:4, ["road_class", "road_name", "length_m"]])

heading("4. Rows by position with iloc (first 5 rows, first 5 columns)")
print(df.iloc[0:5, 0:5])

heading("5. Numerical filter: segments longer than 500 m")
long_segments = df[df["length_m"] > 500]
print(len(long_segments), "segments are longer than 500 m")
print(long_segments[["road_class", "road_name", "length_m", "area"]].head(10))

heading("6. Categorical filter: primary roads")
primary_roads = df[df["road_class"] == "primary"]
print(len(primary_roads), "primary road segments")
print(primary_roads[["road_name", "length_m", "one_way", "area"]].head(10))

heading("7. Several conditions: one-way primary roads longer than 200 m")
long_one_way_primary = df[(df["road_class"] == "primary") & (df["length_m"] > 200) & (df["one_way"])]
print(len(long_one_way_primary), "segments match")
print(long_one_way_primary[["road_name", "length_m", "car_time_s", "area"]].head(10))

print(f"""
Explanation:
- Only {len(long_segments):,} of {len(df):,} segments ({len(long_segments) / len(df):.1%}) are longer than 500 m.
- Long one-way primary segments are the big divided avenues. Closing one of them forces the
  longest detours, so they matter most for the UddharNow safe-route feature.
""")
