import pandas as pd
import random

file_path = "data/clients.csv"

df = pd.read_csv(file_path)

strategies = {
    "Low": "Conservative",
    "Medium": "Balanced",
    "High": "Aggressive"
}

goals = [
    "Retirement",
    "Wealth Growth",
    "Capital Preservation",
    "Children Education",
    "Stable Income",
    "High Returns",
    "Wealth Creation",
    "Long-Term Growth"
]

df["Strategy"] = df["Risk"].map(strategies)

df["Goal"] = [
    random.choice(goals)
    for _ in range(len(df))
]

df.to_csv(file_path, index=False)

print("Strategy and Goal columns added successfully.")