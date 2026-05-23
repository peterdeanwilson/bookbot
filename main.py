import sys
from stats import number_of_words, number_of_chars, CharacterCount, sorted_dict

def get_book_text(path: str) -> str:
    with open(path) as f:
        return f.read()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = number_of_words(text)
    chars_dict = number_of_chars(text)
    chars_sorted_list = sorted_dict(chars_dict)
    print_report(book_path, num_words, chars_sorted_list)


def get_book_text(path: str) -> str:
    with open(path) as f:
        return f.read()


def print_report(
    book_path: str, num_words: int, chars_sorted_list: list[CharacterCount]) -> None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in chars_sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")

main()