from .search_utils import load_movies


def search(query: str) -> list[dict]:
    movies = load_movies()
    results = []

    for movie in movies:
        if query.lower() in movie["title"].lower():
            results.append(movie)

    return results