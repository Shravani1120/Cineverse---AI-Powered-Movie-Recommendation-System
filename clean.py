import pandas as pd

# 1. Load the original file
df = pd.read_csv("movies_metadata.csv", low_memory=False)

# 2. Define the full URL prefix
prefix = "https://image.tmdb.org/t/p/w500"

# 3. Update the poster_path column
# If it's a string, add the prefix. If it's empty, use your placeholder image.
df['poster_path'] = df['poster_path'].apply(
    lambda x: prefix + str(x) if pd.notnull(x) and str(x).startswith('/') 
    else "placeholder.png"
)

# 4. Save it back to the CSV
df.to_csv("movies_metadata.csv", index=False)
print("✅ Dataset Updated! All poster paths are now full URLs.")
