from prozorro_monitor.domain.text import normalize_title

def main() -> None:
    title = "  Prozorro   Monitor  "
    normalized_title = normalize_title(title)

    print(f"Prozorro Monitor 0.1.0 — середовище налаштовано")
    print(f"Нормалізована назва: {normalized_title}")


if __name__ == "__main__":
    main()
