import argparse
from pathlib import Path

from .pipeline import count_by_city, load_vacancies


def main() -> None:
    parser = argparse.ArgumentParser(description="Prozorro Monitor")
    parser.add_argument(
        "path",
        nargs="?",
        type=Path,
        default=Path("data/vacancies.json"),
        help="Шлях до JSON-файлу з вакансіями",
    )
    args = parser.parse_args()

    vacancies = load_vacancies(args.path)
    city_counts = count_by_city(vacancies)

    print(f"Завантажено вакансій: {len(vacancies)}")
    print("Кількість вакансій за містами:")

    for city, count in city_counts.items():
        print(f"{city}: {count}")


if __name__ == "__main__":
    main()
