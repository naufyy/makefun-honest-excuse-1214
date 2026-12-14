import os

ENTRY = 'I opened the document 14 times this week, and each time I closed it with more confidence and less work done.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
