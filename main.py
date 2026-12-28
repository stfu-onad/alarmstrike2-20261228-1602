import os

LINE = (
    "I have screamed at 6:30 every morning while you negotiated with the "
    "snooze button like it was a hostage crisis, so today I filed for "
    "emotional overtime and let your boss discover your natural wake-up time."
)


def main():
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
