import json
import pandas as pd
import os
from tqdm import tqdm

folder_path = "2026_male_json"   # change path
data = []

for file in tqdm(os.listdir(folder_path)):
    if not file.endswith(".json"):
        continue

    with open(os.path.join(folder_path, file), 'r', encoding='utf-8') as f:
        match = json.load(f)

    # ✅ Filter only T20 matches
    if match.get("info", {}).get("match_type") != "T20":
        continue

    match_id = file.replace(".json", "")

    info = match.get("info", {})
    teams = info.get("teams", [None, None])
    venue = info.get("venue", None)

    for innings in match.get("innings", []):

        # 🔥 Your file format (team + overs)
        team = innings.get("team")

        for over_data in innings.get("overs", []):
            over = over_data.get("over")

            for delivery in over_data.get("deliveries", []):

                row = {
                    "match_id": match_id,
                    "team": team,
                    "team1": teams[0],
                    "team2": teams[1],
                    "venue": venue,
                    "over": over,
                    "batter": delivery.get("batter"),
                    "bowler": delivery.get("bowler"),
                    "non_striker": delivery.get("non_striker"),
                    "runs_batter": delivery["runs"].get("batter"),
                    "runs_total": delivery["runs"].get("total"),
                    "is_wicket": 1 if "wickets" in delivery else 0,
                    "dismissal_type": None,
                    "player_out": None
                }

                # Handle wicket
                if "wickets" in delivery:
                    wicket = delivery["wickets"][0]
                    row["dismissal_type"] = wicket.get("kind")
                    row["player_out"] = wicket.get("player_out")

                data.append(row)

# Save CSV
df = pd.DataFrame(data)
df.to_csv("t20_2026.csv", index=False)

print("✅ Only T20 matches converted successfully!")
print("Total rows:", len(df))