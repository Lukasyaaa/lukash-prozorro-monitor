def normalize_title(raw: str) -> str:
    """Normalize title by removing extra spaces and lowering case."""
    return " ".join(raw.split()).lower()
