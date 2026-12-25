"""Write the phone's one-percent last line (max 159 chars) to /output/entry.txt."""

import os

SERVICE = "I carried your photos, secrets, and 3 a.m. searches;"
FAREWELL = "now tell my charger I loved it,"
PLEA = "and plug me in before the light goes out."
LINE = f"{SERVICE} {FAREWELL} {PLEA}"
MAX_CHARS = 159


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
