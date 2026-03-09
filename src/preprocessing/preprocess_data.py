import pandas as pd

# -----------------------------
# LOAD DATASET
# -----------------------------

data_path = "data/raw/traffic_signal_dataset.csv"

df = pd.read_csv(data_path)

print("\nDataset Loaded")
print(df.shape)

# -----------------------------
# BASIC INFO
# -----------------------------

print("\nColumn Info:")
print(df.info())

print("\nFirst 5 Rows:")
print(df.head())

# -----------------------------
# CHECK MISSING VALUES
# -----------------------------

print("\nMissing Values:")
print(df.isnull().sum())

# -----------------------------
# HANDLE CATEGORICAL DATA
# -----------------------------

# Convert emergency road to numerical encoding

road_map = {
    "none": 0,
    "north": 1,
    "south": 2,
    "east": 3,
    "west": 4
}

df["emergency_road"] = df["emergency_road"].map(road_map)

print("\nEmergency road encoded")

# -----------------------------
# BASIC STATISTICS
# -----------------------------

print("\nDataset Statistics:")
print(df.describe())

# -----------------------------
# SAVE CLEAN DATASET
# -----------------------------

output_path = "data/processed/traffic_signal_dataset_clean.csv"

df.to_csv(output_path, index=False)

print("\nClean dataset saved to:", output_path)