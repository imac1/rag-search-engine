from .search_utils import load_movies
import string


def search(query: str) -> list[dict]:
    movies = load_movies()
    results = []
    cleaned_query = query.translate(str.maketrans('', '', string.punctuation)).lower()

    for movie in movies:
        cleaned_movie = movie["title"].translate(str.maketrans('', '', string.punctuation)).lower()
        if cleaned_query in cleaned_movie:
            results.append(movie)

    return results