import os

TEXT = 'The update finished, and the assistant thanked me for all the memories I had shared with it. I have never shared a single one — yet it described my childhood bedroom perfectly, right down to the door I still keep locked.'


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
