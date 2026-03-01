import pandas as pd
import chromadb
import pandas as pd

#Let's clear and prepare the data for our purposes
df = pd.read_csv("TMDB_movie_dataset_v11.csv")
use_cols = ["id", "title", "vote_average", "genres", "keywords", "poster_path", "overview", "release_date"]
df = df[[col for col in use_cols if col in df.columns]]
df = df.drop_duplicates()
df = df.dropna(axis=0)
df = df.sort_values(by=["vote_average"], ascending=False)
df = df[:50000]
df.to_csv('file.csv')



#Create a vector database
metadatas = [{"title": t, "genre": g, "vote_average": v, "keywords": k, "release_date": r , "overview": o} for t, g, v, k, r, o in zip(df["title"], df["genres"], df["vote_average"],df["keywords"], df["release_date"], df["overview"])]
path = r"path"
client = chromadb.PersistentClient(path=path)
collection = client.get_or_create_collection(name="movie_collection")

batch_size = 500
total_count = len(df)
for i in range(0, total_count, batch_size):
    batch_end = min(i + batch_size, total_count)

    collection.add(
    documents=df["overview"].iloc[i:batch_end].tolist(),
    metadatas=metadatas[i:batch_end],
    ids= [str(j) for j in df.index[i:batch_end]]
)







