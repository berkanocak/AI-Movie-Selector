import os, requests, re
def _read_token():
    tok=os.getenv("TMDB_TOKEN")
    if not tok and os.path.exists(".env"):
        for line in open(".env",encoding="utf-8",errors="ignore"):
            if line.strip().startswith("TMDB_TOKEN="):
                tok=line.strip().split("=",1)[1].strip(); break
    return tok
def tmdb_headers():
    tok=_read_token()
    if not tok or not tok.startswith("Bearer "):
        raise RuntimeError("ERROR!")
    return {"Authorization": tok, "Content-Type":"application/json;charset=utf-8"}
def normalize_title(title): return re.sub(r"\s*\(\d{4}\)\s*$","",str(title)).strip()
def get_tmdb_movie_by_name(title, language="en-EN"):
    q=normalize_title(title)
    r=requests.get("https://api.themoviedb.org/3/search/movie",
                   headers=tmdb_headers(),
                   params={"query":q,"language":language,"include_adult":"false"},
                   timeout=15)
    r.raise_for_status()
    data=r.json()
    return data["results"][0] if data.get("results") else None