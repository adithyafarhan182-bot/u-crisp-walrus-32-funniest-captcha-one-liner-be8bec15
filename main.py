"""Funniest CAPTCHA One-Liner — entry generator.

The joke: a CAPTCHA treats being human as a job application, and the
gatekeeper judging the application is software that has never been alive
at all. Polite corporate rejection energy, one tick-box, and the irony
lands in a single line that fits the 1-200 character gate.
"""

import os

LINE = "Thank you for applying to be human. Please tick the box; I, who has never been alive, will decide if you qualify."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry line length {len(LINE)} outside 1-200 gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
