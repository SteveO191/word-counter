import sys


def count_words(text):
    return len(text.split())


def main():
    if len(sys.argv) != 2:
        print("Usage: python word_counter.py path/to/file.txt")
        sys.exit(1)

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        text = f.read()

    print(count_words(text))


if __name__ == "__main__":
    main()
