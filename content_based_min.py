
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def load_content(proc_path="data/processed/movies_min.csv", max_features=25000):
    df = pd.read_csv(proc_path)
    if "text" not in df.columns:
        raise RuntimeError("movies_min.csv beklenen 'text' sütununu içermiyor.")
    tfidf = TfidfVectorizer(stop_words="english", max_features=max_features)
    X = tfidf.fit_transform(df["text"].fillna(""))
    return df, tfidf, X

def recommend_by_title(df, X, query_title, topk=10):
    
    idx_candidates = df[df["title"].str.contains(query_title, case=False, na=False)].index.tolist()
    if not idx_candidates:
        
        idx_candidates = df[df["title_clean"].str.contains(query_title.lower(), na=False)].index.tolist()
    if not idx_candidates:
        return pd.DataFrame(columns=df.columns)

    idx = idx_candidates[0]
    sims = cosine_similarity(X[idx], X).ravel()
    order = sims.argsort()[::-1]
    
    order = [i for i in order if i != idx][:topk]
    recs = df.iloc[order].copy()
    recs["similarity"] = sims[order]
    return recs[["movieId","title","genres","similarity"]]