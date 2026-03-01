import chromadb
import gradio as gr
import pandas  as pd

#Getting vector database
path = r"path"
client = chromadb.PersistentClient(path=path)
collection = client.get_collection(name="movie_collection")




df = pd.read_csv("file.csv")

#Getting links to images
def image_link(title):
    row = df[df["title"] == title]
    if not row.empty:
     path = row["poster_path"].values[0]
     link = f"https://image.tmdb.org/t/p/w200{path}"
     return link
    return "https://via.placeholder.com/200x300?text=No+Poster"


#Search engine and its logic
def vibe_search_query(user_input, genre, min_rating):
    rating_filter = ({"vote_average": {"$gte": float (min_rating)}})


    results = collection.query(
        query_texts=[user_input],
        where=rating_filter,
        n_results=50
    )

    formatted_results = []
    metadatas = results["metadatas"][0]

    for meta in metadatas:

        movie_genres = meta.get("genre", "")
        if genre == "All" or (genre in movie_genres):
            title = meta["title"]
            desc = f"{meta['overview'][:200]}..."
            year = meta["release_date"]
            
            try:
                poster = image_link(title)
            except:
                poster = None 
                
            caption = f"# {title}\n {year}\n{desc}"
            formatted_results.append((poster, caption))
            
            # Stop once we have 10 matches for the UI
            if len(formatted_results) >= 15:
                break

    return formatted_results




genre_list = ["All", "Action", "Adventure", "Animation", "Comedy", "Crime",
               "Documentary", "Drama", "Family", "Fantasy", "History", "Horror", "Music",
               "Mystery", "Romance", "Science Fiction", "TV Movie", "Thriller", "War", "Western"]

with gr.Blocks(theme=gr.themes.Glass()) as app:
    gr.Markdown("# VibeCheck Movie")

    with gr.Row():
        user_query = gr.Textbox(label= "Type your vibes", placeholder="Movies about sad vibes")
        genre_dropdown = gr.Dropdown(choices=genre_list, label="Pick a genre", value="All")
        rating_slider = gr.Slider(label="Rating Slider", minimum=0, maximum=10, value=5, step=0.5)
        search_button = gr.Button("Search")


    gr.Markdown("## Recomendations")
    outputs = gr.Gallery(label="Movie Vibes", columns=5, rows=3)


    
    
    search_button.click(vibe_search_query, inputs=[user_query, genre_dropdown, rating_slider], outputs=outputs)


app.launch(share=True)
        



    


