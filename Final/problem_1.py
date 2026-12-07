# Lab 07 - Problem 1: Dataset Inspection
# Topics: read_csv, head, shape, columns, dtypes, info, describe, missing values
# Dataset: Dhaka road network from the UddharNow project (dhaka_road_segments.csv, one row per road segment)

from common import heading, load_dataset

df = load_dataset()

heading("1. First 10 rows")
print(df.head(10))

heading("2. Number of rows and columns")
rows, cols = df.shape
print("Shape:", df.shape)
print(f"{rows:,} rows (road segments) and {cols} columns (attributes)")

heading("3. Column names")
print(list(df.columns))

heading("4. Data type of each column")
print(df.dtypes)
print()
df.info()

heading("5. Descriptive statistics for numerical columns")
measures = ["length_m", "shape_points", "car_speed_kmh", "car_time_s", "bearing_deg", "area_distance_m"]
print(df[measures].describe().round(1))

heading("6. Numerical and categorical attributes")
numerical = ["length_m", "shape_points", "car_speed_kmh", "car_time_s", "bearing_deg", "area_distance_m"]
categorical = ["road_class", "road_group", "name_script", "area", "one_way", "is_named", "car_allowed"]
print("Numerical:  ", numerical)
print("Categorical:", categorical)
print("\nMissing values per column:")
missing = df.isna().sum()
print(missing[missing > 0])

print("""
Explanation:
- A typical segment is short (median about 58 m, mean about 87 m) because Dhaka has many junctions.
  The mean is above the median because a few very long highway and bridge segments (up to 4.5 km)
  pull it up.
- car_speed_kmh and car_time_s are missing for footpaths, steps and tracks, which cars cannot use.
- road_name is missing for unnamed lanes; pandas also reads the text "None" in name_script as missing.
- segment_id, from_node and to_node are numbers but only identifiers, so they are not averaged.
""")
