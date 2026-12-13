import argparse
from lib.keyword_search import search


def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using keywords")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            QUERY = args.query
            print(f"Searching for: {QUERY}")

            results = search(QUERY)

            for index, movie in enumerate(results, start=1):
                print(f"{index}. {movie['title']}")
            
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
