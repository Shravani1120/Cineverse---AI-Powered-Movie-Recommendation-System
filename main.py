import streamlit as st
import requests
import os
import base64

# ==========================================
# CONFIG
# ==========================================
API_BASE = "http://127.0.0.1:8000" 

st.set_page_config(page_title="Cineverse AI", layout="wide")

# Helper to encode local images for HTML
def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return f"data:image/png;base64,{base64.b64encode(img_file.read()).decode()}"
    return ""

# 1. Encode the background image
bg_img_base64 = get_base64_image("background.png")

# Updated CSS for Font, Color, and "Craziness"
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;900&display=swap');

    .stApp {{
        background-image: linear-gradient(rgba(0, 0, 0, 0.8), rgba(0, 0, 0, 0.8)), url("{bg_img_base64}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        color: #E5E5E5;
        font-family: 'Orbitron', sans-serif;
    }}
    
    /* Neon Purple Pulsing Title */
    .crazy-title {{
        font-family: 'Orbitron', sans-serif;
        color: #BF94FF;
        font-size: 4rem;
        font-weight: 900;
        text-align: center;
        text-transform: uppercase;
        letter-spacing: 10px;
        text-shadow: 0 0 10px #8A2BE2, 0 0 20px #8A2BE2, 0 0 40px #8A2BE2;
        animation: pulse 2s infinite alternate;
        margin-bottom: 0px;
    }}

    @keyframes pulse {{
        from {{ text-shadow: 0 0 10px #8A2BE2, 0 0 20px #8A2BE2; }}
        to {{ text-shadow: 0 0 20px #BF94FF, 0 0 40px #BF94FF, 0 0 60px #BF94FF; }}
    }}

    /* Search Bar "Crazy" Glow */
    .stTextInput input {{
        background-color: rgba(20, 20, 20, 0.9) !important;
        color: #BF94FF !important;
        border: 2px solid #333 !important;
        border-radius: 50px !important; /* Rounded for a futuristic look */
        padding-left: 25px !important;
        transition: all 0.3s ease-in-out;
    }}
    
    .stTextInput input:focus {{
        border-color: #BF94FF !important;
        box-shadow: 0 0 20px rgba(191, 148, 255, 0.6) !important;
    }}

    .movie-card {{
        background: rgba(15, 15, 15, 0.85);
        backdrop-filter: blur(12px);
        border-radius: 15px;
        border: 1px solid rgba(191, 148, 255, 0.2);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }}

    .movie-card:hover {{
        transform: scale(1.08) translateY(-10px);
        border-color: #BF94FF;
        box-shadow: 0 10px 30px rgba(138, 43, 226, 0.5);
    }}
</style>
""", unsafe_allow_html=True)

def fetch_ai_recs(query):
    try:
        r = requests.get(f"{API_BASE}/recommend/advanced", params={"query": query}, timeout=30)
        return r.json() if r.status_code == 200 else None
    except Exception: return None

# ==========================================
# UI RENDERING
# ==========================================
st.markdown("<h1 style='color: #FF3D00; font-weight: 900; letter-spacing: -2px; text-shadow: 2px 2px 10px rgba(0,0,0,0.8);'>CINEVERSE AI</h1>", unsafe_allow_html=True)
query = st.text_input("", placeholder="Describe a movie plot or vibe...")

if query:
    with st.spinner("AI is analyzing the database..."):
        data = fetch_ai_recs(query)
        
    if data and "results" in data:
        st.subheader(f"Top 5 AI Picks for '{query}'")
        cols = st.columns(5)
        
        for idx, movie in enumerate(data["results"]):
            with cols[idx]:
                # 1. Get the URL from the backend result
                poster_url = movie.get("poster_path")
                final_poster = ""

                # 2. Check if the real link is reachable
                if poster_url and str(poster_url).startswith("http"):
                    try:
                        check = requests.head(poster_url, timeout=1)
                        if check.status_code == 200:
                            final_poster = poster_url
                    except Exception:
                        pass
                
                # 3. Fallback: If link fails, use encoded local placeholder
                if not final_poster:
                    final_poster = get_base64_image("placeholder.png")

                # Render Netflix Card
                st.markdown(f"""
                <div class="movie-card">
                    <div class="poster-container">
                        <img src="{final_poster}" style="width:100%">
                    </div>
                    <div class="card-content">
                        <div class="movie-title">{movie['title']}</div>
                        <div class="movie-meta">
                            <span class="match-tag">{round(movie["score"]*100)}% Match</span>
                            <span class="rating-tag">⭐ {movie['rating']}</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Functional buttons
                st.link_button("Details", f"https://www.themoviedb.org/movie/{movie['tmdb_id']}")
                with st.expander("Plot"):
                    st.caption(f"**AI Logic:** {movie['explanation']}")
                    st.write(movie['overview'])
    else:
        st.error("Connection lost. Ensure the Backend is READY in Terminal 1.")