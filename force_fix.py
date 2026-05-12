import pandas as pd
import pickle
import os

# 1. Load the original CSV
print("📖 Reading movies_metadata.csv...")
df = pd.read_csv("movies_metadata (2).csv", low_memory=False)

# 2. Hard-code the prefix
prefix = "https://image.tmdb.org/t/p/w500"

def final_fix(path):
    val = str(path).strip()
    if val.startswith('/') and len(val) > 5 and val.lower() != 'nan':
        return f"{prefix}{val}"
    return "placeholder.png"

# 3. Clean the column
print("🔧 Forcing URL conversion...")
df['poster_path'] = df['poster_path'].apply(final_fix)

# 4. CRITICAL: Delete any old saved data
if os.path.exists("df.pkl"):
    os.remove("df.pkl")
    print("🗑️ Deleted old df.pkl")

# 5. Save a fresh, perfect pickle file
with open("df.pkl", "wb") as f:
    pickle.dump(df, f)

print("✅ SUCCESS! df.pkl is now perfectly updated with real URLs.")
print(f"🔎 Example for Dark Knight: {df[df['title'] == 'The Dark Knight']['poster_path'].values[0]}")