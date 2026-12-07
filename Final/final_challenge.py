# Lab 07 - Final Laboratory Challenge: Exploratory Data Analysis
# Topics: select_dtypes, value_counts, groupby with agg, own analytical questions
# Dataset: Dhaka road network from the UddharNow project (dhaka_road_segments.csv, one row per road segment)

from common import heading, load_dataset

df = load_dataset()
ID_COLUMNS = ["segment_id", "from_node", "to_node"]

heading("1. Total records and attributes")
print(f"Records: {df.shape[0]:,}   Attributes: {df.shape[1]}")
print(f"Total length of all segments: {df['length_m'].sum() / 1000:,.0f} km "
      "(two-way roads are counted once per direction)")

heading("2. Numerical and categorical attributes")
numeric_cols = df.select_dtypes(include="number").columns.drop(ID_COLUMNS)
category_cols = df.columns.drop(list(numeric_cols) + ID_COLUMNS + ["road_name"])
print("Numerical:  ", list(numeric_cols))
print("Categorical:", list(category_cols))

heading("3. Numerical attribute with the highest average")
averages = df[["length_m", "shape_points", "car_speed_kmh", "car_time_s", "area_distance_m"]].mean().round(1)
print(averages.sort_values(ascending=False))
print("\nHighest average:", averages.idxmax(), "=", averages.max())
print("(The columns use different units, so this only shows which numbers are largest: a segment's\n"
      " middle is on average about 391 m from the centre of its nearest named neighbourhood.)")

heading("4. Distribution of a categorical attribute: road_group")
print(df["road_group"].value_counts())
print()
print((df["road_group"].value_counts(normalize=True) * 100).round(1).astype(str) + " %")

heading("5. Category vs number with groupby: road group")
summary = df.groupby("road_group").agg(
    segments=("segment_id", "count"),
    avg_length_m=("length_m", "mean"),
    avg_car_speed_kmh=("car_speed_kmh", "mean"),
    one_way_share=("one_way", "mean"),
    named_share=("is_named", "mean"),
).round(3).sort_values("avg_car_speed_kmh", ascending=False)
print(summary)
print("\nMajor roads are fast (about 29 km/h), 72 % one-way and 77 % named; local streets are slow\n"
      "(about 11 km/h), almost never one-way and mostly unnamed. Footpaths have no car speed.")

heading("6. Records with the highest values: the 10 slowest segments for a car")
print(df.nlargest(10, "car_time_s")[["road_class", "road_name", "length_m", "car_speed_kmh", "car_time_s", "area"]])

heading("7A. Extra question: which streets make up the largest share of the network?")
street_km = (df[df["is_named"]].groupby("road_name")["length_m"].sum() / 1000).sort_values(ascending=False)
print(street_km.head(10).round(1))
print("\nGeneric names like 'Road 3' are used in many neighbourhoods, so group by area and name too:")
print((df[df["is_named"]].groupby(["area", "road_name"])["length_m"].sum() / 1000)
      .sort_values(ascending=False).head(5).round(1))

heading("7B. Extra question: are street names written in Bangla or English?")
print(df["name_script"].value_counts(dropna=False))
named = df[df["is_named"]]
print()
print((named["name_script"].value_counts(normalize=True) * 100).round(1).astype(str) + " % of named segments")
print("\nTwo thirds of segments have no name; of the named ones about 62 % are English and 38 % Bangla,\n"
      "so UddharNow's search and directions must handle both scripts.")

heading("7C. Extra question: which neighbourhoods have the most road length?")
area_km = (df.groupby("area")["length_m"].sum() / 1000).sort_values(ascending=False)
print("Number of neighbourhoods:", df["area"].nunique())
print(area_km.head(10).round(1))

heading("Summary of findings")
print("""1. 131,527 road segments and 19 attributes; about 95 % of segments can be used by cars.
2. Segments are short (median about 58 m), with a few long highway segments up to 4.5 km.
3. Residential streets dominate (56 %); major roads are only 3.8 % of segments but carry the fastest,
   mostly one-way traffic.
4. Road group explains speed, one-way share and naming, which supports the per-class speeds and costs
   the UddharNow router uses.
5. Two thirds of segments are unnamed, and named ones mix English and Bangla.""")
