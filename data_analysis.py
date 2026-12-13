import json
import pandas as pd

with open("heatmap_result.json", "r") as file:
    response = json.load(file)

result = response["data"]["result"]

features = result["map_data"]["features"]

records = []

for i in range(len(features)):
    records.append(features[i]["properties"])

df = pd.DataFrame(records)

print("\n===== DATA PREVIEW =====")
print(df.head())

print("\n===== DATASET SHAPE =====")
print(df.shape)

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE RECORDS =====")
print(df.duplicated().sum())

print("\n===== DUPLICATE TILE IDs =====")
print(df["tile_id"].duplicated().sum())

print("\n===== TEMPERATURE STATISTICS =====")
print(df.describe())

print("\n===== HOTTEST TILE =====")
print(df.loc[df["average_temperature"].idxmax()])

print("\n===== COOLEST TILE =====")
print(df.loc[df["average_temperature"].idxmin()])

print("\n===== TEMPERATURE DIFFERENCE =====")
print(
    df["average_temperature"].max()
    - df["average_temperature"].min()
)

print("\n===== API PROVIDED STATISTICS =====")
print(json.dumps(result["stats_data"], indent=4))

df.to_csv("temperature_data.csv", index=False)

print("\nCSV file saved successfully!")