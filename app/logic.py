def analyze_text(text: str) -> dict[str, int]:
    cleaned = text.strip()
    words = cleaned.split() if cleaned else []
    return {
        "word_count": len(words),
        "char_no_spaces": len(text.replace(" ", "")),
        "char_count": len(text),
        "line_count": len(text.splitlines()) if text else 0,
    }
