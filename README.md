
# VibeCheck Movie Recommender 🎬

**VibeCheck Movie** is a semantic search application that finds movies based on "vibes" (natural language descriptions) rather than just keywords. It uses **ChromaDB** as a vector database to handle high-dimensional movie overviews and **Gradio** to provide a sleek, interactive user interface.

## ✨ Features

* **Vibe-Based Search:** Search for movies using descriptions like "lonely astronaut in space" or "intense courtroom drama with a twist."
* **Metadata Filtering:** Narrow down results by **Genre** and **Minimum Rating** using ChromaDB's `where` filters.
* **Poster Integration:** Fetches and displays movie posters directly from the TMDB API.
* **Efficient Batching:** Custom script to handle large-scale data ingestion (up to 50,000 movies) into the vector store.

---

## 🚀 Getting Started

### 1. Prerequisites

Ensure you have Python 3.9+ installed. You will need the following libraries:

```bash
pip install pandas chromadb gradio

```

### 2. Data Preparation

1. Download the TMDB dataset (e.g., `TMDB_movie_dataset_v11.csv`).
2. Run the database initialization script to create your vector store:

```bash
python movie_database.py

```

*This script cleans the data, sorts by top-rated movies, and adds them to ChromaDB in batches.*

### 3. Running the App

Launch the Gradio interface:

```bash
python vibe_gradio_app.py

```

Once running, open the local URL (usually `http://127.0.0.1:7860`) in your browser.

---

## 🛠️ How it Works

### Vector Search Logic

The app converts your "vibe" into a vector and compares it against the `overview` of 50,000 movies.

1. **Database Query:** It first filters by `vote_average` using the ChromaDB `$gte` operator.
2. **Semantic Matching:** It performs a cosine similarity search on the movie descriptions.
3. **Genre Filtering:** It post-processes the results to ensure they match the user-selected genre.

### Project Structure

* `movie_database.py`: Handles data cleaning, sorting, and batch-uploading to ChromaDB.
* `vibe_gradio_app.py`: The main application file containing the Gradio UI and search logic.
* `file.csv`: A processed subset of the data used for quick metadata lookups.

---

## 📝 License

This project is open-source. Please attribute the TMDB dataset if using it for public research.
Link to dataset: https://www.kaggle.com/code/mohamedasak/imdb-top-250-movie-eda

