# One sentence, served cold, from a crater booth
from pathlib import Path

REVIEW = [
    "Two stars for the Moon: Earthrise from my crater booth was the only thing served hot, the grey soup tasted faintly of pennies and kept drifting out of its bowl, and the bill solemnly included a cover charge for breathing.",
]

def main() -> None:
    text = " ".join(REVIEW)
    assert 1 <= len(text) <= 240
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
