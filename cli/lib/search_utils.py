import json
from pathlib import Path


def load_movies() -> list[dict]:
    path = Path(__file__).parents[2] / "data" / "movies.json"

    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["movies"]


# if __name__ == "__main__":
#     movies = load_movies()
#     print(movies[:5])