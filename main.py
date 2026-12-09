#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.
The line is deterministic: the same joke on every run.
"""

from pathlib import Path

JOKE = (
    "My Wi-Fi password is on a sticky note under the router, "
    "the most secure spot in the house, because nobody wants to crawl under there."
)


def main() -> None:
    # The gate requires 1 to 140 characters, not only whitespace.
    assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} characters"
    assert JOKE.strip() == JOKE and "\n" not in JOKE
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
