# src/data_prep_min.py
import pandas as pd
from pathlib import Path

RAW = Path("data/raw")
PROC = Path("data/processed")
PROC.mkdir(parents=True, exist_ok=True)

movies = pd.read_csv(RAW / "movies.csv")           # movieId,title,genres
ratings = pd.read_csv(RAW / "ratings.csv")         # userId,movieId,rating,timestamp

# Basit temizlik
movies["genres"] = movies["genres"].fillna("").str.replace("|", " ", regex=False).str.lower()
movies["title_clean"] = (
    movies["title"]
    .fillna("")
    .str.replace(r"\(\d{4}\)$", "", regex=True)    # sonda yıl varsa kaldır
    .str.strip()
    .str.lower()
)

# İçerik metni: tür + başlık (şimdilik overview yok)
movies["text"] = (movies["title_clean"] + " " + movies["genres"]).str.strip()

movies.to_csv(PROC / "movies_min.csv", index=False)
ratings.to_csv(PROC / "ratings_min.csv", index=False)

print("OK -> data/processed/movies_min.csv & ratings_min.csv")