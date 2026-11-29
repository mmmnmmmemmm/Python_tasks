import pandas as pd

data = pd.read_csv("anime-dataset-2023.csv", usecols=["Genres", "Score"])
data["Score"] = pd.to_numeric(data["Score"], errors="coerce")
data = data.dropna(subset=["Genres", "Score"])

rows = data.assign(Genres=data["Genres"].str.split(",")).explode("Genres")
rows["Genres"] = rows["Genres"].str.strip()
rows = rows[rows["Genres"].notna() & (rows["Genres"] != "")]

avg_scores = (
    rows.groupby("Genres")["Score"].mean().sort_values(ascending=False)
)
print(avg_scores)