import pandas as pd
import random
import os

# -----------------------------
# CONFIGURATION
# -----------------------------

ROWS = 10000
CYCLE_TIME = 120

data = []

# -----------------------------
# DATA GENERATION LOOP
# -----------------------------

for i in range(ROWS):

    # Vehicle counts per direction
    north = random.randint(0, 50)
    south = random.randint(0, 50)
    east = random.randint(0, 50)
    west = random.randint(0, 50)

    # Lane counts per direction
    lanes = {
        "north": random.randint(1, 4),
        "south": random.randint(1, 4),
        "east": random.randint(1, 4),
        "west": random.randint(1, 4)
    }

    # Emergency scenario
    emergency_flag = random.choice([0, 1])

    if emergency_flag == 1:
        emergency_road = random.choice(["north", "south", "east", "west"])
    else:
        emergency_road = "none"

    # Density score calculation
    scores = {
        "north": north / lanes["north"],
        "south": south / lanes["south"],
        "east": east / lanes["east"],
        "west": west / lanes["west"]
    }

    total_score = sum(scores.values())

    # Signal timing logic
    if emergency_flag == 1 and emergency_road != "none":

        # Green corridor logic
        green = {"north": 20, "south": 20, "east": 20, "west": 20}
        green[emergency_road] = 60

    else:

        if total_score == 0:
            green = {"north": 30, "south": 30, "east": 30, "west": 30}
        else:
            green = {
                r: round((scores[r] / total_score) * CYCLE_TIME)
                for r in scores
            }

    # Create dataset row
    row = {
        "north_vehicle_count": north,
        "south_vehicle_count": south,
        "east_vehicle_count": east,
        "west_vehicle_count": west,

        "north_lane_count": lanes["north"],
        "south_lane_count": lanes["south"],
        "east_lane_count": lanes["east"],
        "west_lane_count": lanes["west"],

        "emergency_flag": emergency_flag,
        "emergency_road": emergency_road,

        "green_time_north": green["north"],
        "green_time_south": green["south"],
        "green_time_east": green["east"],
        "green_time_west": green["west"]
    }

    data.append(row)

# -----------------------------
# SAVE DATASET
# -----------------------------

df = pd.DataFrame(data)

os.makedirs("data/raw", exist_ok=True)

output_path = "data/raw/traffic_signal_dataset.csv"

df.to_csv(output_path, index=False)

print("Dataset generated successfully!")
print("Shape:", df.shape)
print("Saved to:", output_path)