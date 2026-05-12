import streamlit as st
import requests

# ==========================================
# CONFIG & STYLE
# ==========================================
API_BASE = "https://movie-rec-466x.onrender.com"
TMDB_IMG = "https://image.tmdb.org/t/p/w500"

st.set_page_config(page_title="Cineverse - Home", layout="wide")

# Injecting the Cinematic High-Contrast Style
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Spline+Sans:wght@300;400;600;700;800&display=swap');

    /* Global Overrides */
    .stApp {
        background-color: #050505;
        color: #ffffff;
        font-family: 'Spline Sans', sans-serif;
    }

    /* Brand Logo */
    .brand-logo {
        color: #FF3D00;
        font-size: 2rem;
        font-weight: 900;
        letter-spacing: -0.05em;
        text-transform: uppercase;
        font-style: italic;
    }

    /* Search Input Customization */
    div[data-baseweb="input"] {
        background-color: #121212 !important;
        border: 1px solid #291712 !important;
        border-radius: 12px !important;
    }
    input {
        color: white !important;
    }

    /* Section Headers */
    .section-header {
        font-size: 2.5rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: -0.02em;
        margin-top: 2rem;
        margin-bottom: 1.5rem;
    }

    /* Filter Chips */
    .stButton > button {
        background-color: #1a0a06;
        color: #a1a1aa;
        border: 1px solid #291712;
        border-radius: 20px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        text-transform: capitalize;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        border-color: #FF3D00;
        color: #FF3D00;
    }
    /* Active State (Simulation) */
    .active-chip > button {
        background-color: #FF3D00 !important;
        color: white !important;
        border-color: #FF3D00 !important;
    }

    /* Movie Card */
    .movie-card {
        background: #121212;
        border-radius: 12px;
        overflow: hidden;
        border: 1px solid rgba(255,255,255,0.05);
        transition: transform 0.3s ease;
    }
    .movie-card:hover {
        transform: translateY(-5px);
    }
    .movie-title {
        font-weight: 700;
        font-size: 1rem;
        margin-top: 8px;
    }
    .movie-meta {
        color: #a1a1aa;
        font-size: 0.8rem;
    }

    /* Badge */
    .badge-top {
        position: absolute;
        top: 10px;
        right: 10px;
        background: #FF3D00;
        color: white;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 0.7rem;
        font-weight: 800;
        z-index: 10;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# API HELPERS
# ==========================================
def fetch_home_feed(category="trending", limit=12):
    try:
        r = requests.get(f"{API_BASE}/home", params={"category": category, "limit": limit}, timeout=15)
        return r.json() if r.status_code == 200 else []
    except:
        return []

# ==========================================
# UI RENDERING
# ==========================================

# Top Navigation Bar Simulation
t1, t2 = st.columns([1, 4])
with t1:
    st.markdown('<div class="brand-logo">CINEVERSE</div>', unsafe_allow_html=True)

# Search Bar
st.text_input("", placeholder="Search by movie title...", label_visibility="collapsed")

st.markdown('<div class="section-header">HOME FEED</div>', unsafe_allow_html=True)

# Filter Chips
c1, c2, c3, _ = st.columns([1, 1, 1, 4])
with c1:
    st.markdown('<div class="active-chip">', unsafe_allow_html=True)
    st.button("Trending")
    st.markdown('</div>', unsafe_allow_html=True)
with c2:
    st.button("Popular")
with c3:
    st.button("New Releases")

st.write("")

# Movie Grid
movies = fetch_home_feed("trending", 12)
if movies:
    cols = st.columns(4)
    for i, movie in enumerate(movies):
        with cols[i % 4]:
            poster_url = movie.get("poster_url") or "https://via.placeholder.com/300x450"
            st.markdown(f"""
                <div class="movie-card">
                    <div style="position: relative;">
                        <span class="badge-top">4K</span>
                        <img src="{poster_url}" style="width:100%">
                    </div>
                </div>
                <div class="movie-title">{movie.get('title', 'Untitled')}</div>
                <div class="movie-meta">Sci-Fi • 2024</div>
                <br>
            """, unsafe_allow_html=True)
else:
    st.info("No movies found in the feed.")
