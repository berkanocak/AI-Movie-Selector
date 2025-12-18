import streamlit as st

CSS = """
/* kart */
.movie-card {
  border: 1px solid #2a2f3a; border-radius: 14px; padding: 12px 14px;
  background: linear-gradient(180deg,#141821 0%, #0f1219 100%);
  box-shadow: 0 8px 16px rgba(0,0,0,.25);
  margin-bottom: 14px;
}
.movie-title { font-weight: 700; font-size: 1.05rem; line-height: 1.2; }
.badge {
  display:inline-block; padding:2px 8px; border-radius:999px; margin-right:6px; margin-bottom:6px;
  background:#1f2430; color:#cbd5e1; font-size:.72rem; border:1px solid #2e3544;
}
.year-badge { background:#2b1a38; border-color:#4a2472; color:#e9d5e1; }
.meta { color:#94a3b8; font-size:.83rem; }
.poster { border-radius:10px; overflow:hidden; border:1px solid #2b3240; }
.simbar .stProgress > div > div { border-radius:8px; }
.tmdb-link a { color:#93c5fd; text-decoration:none; }
.tmdb-link a:hover { text-decoration:underline; }

/* HERO area */
.hero {
  position: relative;
  width: 100%;
  min-height: 220px;
  border-radius: 18px;
  overflow: hidden;
  margin: 6px 0 18px 0;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
}

/* background image */
.hero::before {
  content: "";
  position: absolute; inset: 0;
  background-image: var(--hero-bg), linear-gradient(180deg,#0b0e14, #0b0e14);
  background-size: cover;
  background-position: center;
  filter: saturate(0.9) contrast(1.05);
  opacity: 0.65; /* dark mod için ideal */
}

/* dark overlay */
.hero::after {
  content: "";
  position: absolute; inset: 0;
  background: radial-gradient(closest-side, rgba(0,0,0,.35), rgba(0,0,0,.55));
}

/* title text */
.hero-inner { position: relative; z-index: 1; padding: 22px 24px; }
.hero-title {
  font-weight: 800;
  font-size: clamp(28px, 6vw, 56px);
  letter-spacing: .5px;
  color: #ffffff;
}
.hero-sub { margin-top: 8px; font-size: .95rem; color: #cbd5e1; }

"""

def inject():
  st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

def hero(
  title: str,
  subtitle: str,
  bg_url: str = "https://wallpapers.com/images/hd/movie-poster-background-p5qblffj7cvswl5g.jpg"
):
  style = f"--hero-bg: url('{bg_url}');" if bg_url else "--hero-bg: none;"
  st.markdown(
    f"""
    <div class="hero" style="{style}">
      <div class="hero-inner">
        <div class="hero-title">{title}</div>
        <div class="hero-sub">{subtitle}</div>
      </div>
    </div>
    """,
    unsafe_allow_html=True
  )