import time, re
import pandas as pd
import streamlit as st
from content_based_min import load_content, recommend_by_title
from utils_tmdb_min import get_tmdb_movie_by_name, normalize_title
from ui_styles import inject, hero

st.set_page_config(page_title="AI Movie Selector", page_icon="🍿", layout="wide")
inject()


HERO_BG = "https://wallpapers.com/images/hd/movie-poster-background-p5qblffj7cvswl5g.jpg"  
hero(
    title="AI Movie Selector",
    subtitle="",
    bg_url=HERO_BG
)

@st.cache_resource(show_spinner=False)
def cached_model():
    return load_content("data/processed/movies_min.csv", max_features=30000)


try:
    df, tfidf, X = cached_model()
except Exception as e:
    st.error(f"Unable to load data: {e}")
    st.stop()

with st.sidebar:
    st.subheader("🎛️ Filters")
    default_q = "Toy Story"
    q = st.text_input("Search Movies", value=default_q, placeholder="Matrix, Titanic, Avatar...")
    
    genres_all = sorted({g for row in df["genres"].fillna("") for g in row.split() if g})
    sel_genres = st.multiselect("Filter genres", genres_all, [])
    year_min, year_max = st.slider("Years between...", 1950, 2025, (1990, 2025))
    topk = st.slider("Number of recommendations", 5, 24, 12)
    lang = st.selectbox("Summary Language", ["English"], index=0)

go = st.button("🎥 Show Recommendations", type="primary")
st.write("")

def year_from_title(title: str) -> int | None:
    m = re.search(r"\((\d{4})\)", str(title))
    return int(m.group(1)) if m else None

if go:
    with st.spinner("Calculating Similarities..."):
        recs = recommend_by_title(df, X, q, topk=topk*2) 
        time.sleep(0.1)

    if recs.empty:
        st.warning("No matching movie. Try shorter titles (eg. ‘Toy Story’).")
        st.stop()

    recs["year"] = recs["title"].apply(year_from_title)
    if sel_genres:
        recs = recs[recs["genres"].apply(lambda s: any(g in s for g in sel_genres))]
    recs = recs[recs["year"].between(year_min, year_max, inclusive="both") | recs["year"].isna()]

    recs = recs.head(topk).reset_index(drop=True)

    st.success(f"“{q}”listing recommendations for {len(recs)}  ✅")

    for i in range(0, len(recs), 2):
        cols = st.columns(2, gap="large")
        for c, (_, row) in zip(cols, recs.iloc[i:i+2].iterrows()):
            with c:
                
                tm = get_tmdb_movie_by_name(normalize_title(row["title"]), language=lang)
                poster_url, overview, tlink = None, "No Summary Found.", None
                if tm:
                    poster_path = tm.get("poster_path")
                    overview = tm.get("overview") or overview
                    if poster_path:
                        poster_url = f"https://image.tmdb.org/t/p/w342{poster_path}"
                    tid = tm.get("id")
                    if tid:
                        tlink = f"https://www.themoviedb.org/movie/{tid}"

                
                st.markdown('<div class="movie-card">', unsafe_allow_html=True)
                cc = st.columns([1, 2.2], vertical_alignment="center")

                with cc[0]:
                    if poster_url:
                        st.image(poster_url, use_container_width=True, output_format="auto")
                    else:
                        st.markdown('<div class="poster"><div style="aspect-ratio:2/3;display:flex;align-items:center;justify-content:center;color:#677; font-size:.8rem;">No Poster</div></div>', unsafe_allow_html=True)

                with cc[1]:
                    title_html = f'<span class="movie-title">{row["title"]}</span>'
                    if row.get("year"):
                        title_html += f' <span class="badge year-badge">{row["year"]}</span>'
                    st.markdown(title_html, unsafe_allow_html=True)

                    
                    badges = " ".join([f'<span class="badge">{g}</span>' for g in row["genres"].split() if g][:6])
                    if badges:
                        st.markdown(badges, unsafe_allow_html=True)

                    
                    st.markdown(f'<div class="meta">{overview[:280]}{"…" if len(overview)>280 else ""}</div>', unsafe_allow_html=True)

                    
                    with st.container():
                        st.progress(float(min(max(row["similarity"], 0.0), 1.0)), text="Similarity")

                    
                    if tlink:
                        st.markdown(f'<div class="tmdb-link">🔗 <a href="{tlink}" target="_blank">TMDb Page</a></div>', unsafe_allow_html=True)

                st.markdown('</div>', unsafe_allow_html=True)
else:
    st.info("Search from left menu and click on Show Recommendations button.")