import os
import pickle
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sentence_transformers import SentenceTransformer
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv() 
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

app = FastAPI(title="Advanced Movie Intelligence API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

print("⏳ Loading AI Model...")
embed_model = SentenceTransformer('all-MiniLM-L6-v2')

def load_and_initialize_data():
    filename = "movies_metadata (2).csv"
    raw_df = pd.read_csv(filename, low_memory=False) 
    
    # Data Cleaning[cite: 5]
    raw_df['title'] = raw_df['title'].fillna("Unknown")
    raw_df['overview'] = raw_df['overview'].fillna("")
    raw_df['release_date'] = pd.to_datetime(raw_df['release_date'], errors='coerce')
    raw_df['year'] = raw_df['release_date'].dt.year.fillna(0).astype(int)
    raw_df['vote_average'] = raw_df['vote_average'].fillna(0)

    # Poster URL Generation[cite: 3, 4]
    prefix = "https://image.tmdb.org/t/p/w500"
    raw_df['poster_path'] = raw_df['poster_path'].apply(
        lambda x: f"{prefix}{x}" if str(x).startswith('/') else "placeholder.png"
    )
    
    # Feature 1: Persistent Embeddings
    if os.path.exists("movie_embeddings.pkl"):
        print("🚀 Loading pre-saved AI embeddings...")
        with open("movie_embeddings.pkl", "rb") as f:
            embeddings = pickle.load(f)
    else:
        print("⏳ Encoding 45k movies (First time only)...")
        combined_text = raw_df['title'] + " " + raw_df['overview']
        embeddings = embed_model.encode(combined_text.tolist(), show_progress_bar=True)
        with open("movie_embeddings.pkl", "wb") as f:
            pickle.dump(embeddings, f)
            
    print("✅ READY!")
    return raw_df, embeddings

df, movie_embeddings = load_and_initialize_data()
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=GOOGLE_API_KEY)

@app.get("/recommend/advanced")
async def advanced_recommend(query: str = Query(..., min_length=2)):
    try:
        query_vector = embed_model.encode([query])
        similarities = np.dot(movie_embeddings, query_vector.T).flatten()
        top_indices = np.argsort(similarities)[-5:][::-1]
        
        results = []
        for idx in top_indices:
            movie = df.iloc[idx]
            explanation = "A top match based on your preferences."
            if len(str(movie['overview'])) > 10:
                try:
                    prompt = f"User wants: '{query}'. Movie: '{movie['title']}'. Overview: {movie['overview']}. Why is this a match? (1 short sentence)"
                    ai_response = llm.invoke(prompt)
                    explanation = ai_response.content
                except Exception: pass

            results.append({
                "tmdb_id": str(movie['id']), # Feature 2
                "title": str(movie['title']),
                "year": int(movie['year']), # Feature 3[cite: 5]
                "rating": float(movie['vote_average']), # Feature 3[cite: 8]
                "poster_path": str(movie['poster_path']),
                "overview": str(movie['overview']),
                "explanation": explanation,
                "score": float(similarities[idx])
            })
        return {"results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))