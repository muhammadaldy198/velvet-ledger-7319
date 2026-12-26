"""Write one polite, passive-aggressive note for a shared coffee machine."""

import os

LINE = "Invoice for Tom: one full pot taken at 8:57, two drops returned, balance due: one fresh pot before the 9:00 standup."


def main():
    assert 1 <= len(LINE) <= 180 and LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
