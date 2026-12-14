import os

ENTRY = "Sorry I'm late — I opened fourteen tabs to find the train time, and now I know the whole 1962 timetable except when my train left."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
