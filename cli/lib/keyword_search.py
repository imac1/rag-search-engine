from .search_utils import load_movies
import string


def search(query: str) -> list[dict]:
    movies = load_movies()
    results = []

    cleaned_query = query.translate(
        str.maketrans('', '', string.punctuation)
    ).lower()

    split_query = cleaned_query.split()

    for movie in movies:
        cleaned_movie = movie["title"].translate(
            str.maketrans('', '', string.punctuation)
        ).lower()

        split_movie = cleaned_movie.split()

        if any(
            word in title_word
            for word in split_query
            for title_word in split_movie
        ):
            results.append(movie)

    return results