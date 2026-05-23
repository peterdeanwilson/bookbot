from typing import TypedDict

class CharacterCount(TypedDict):
    char: str
    num: int

def number_of_words(text: str) -> int:
    textlist = text.split()
    textlength = len(textlist)
    return textlength

def number_of_chars(text: str) -> dict[str, int]:
    chardict = {}
    # text = text.strip()
    text = text.lower()

    for char in text:
        if char in chardict:
            chardict[char] += 1
        else:
            chardict[char] = 1
    return chardict

def sort_on(d: CharacterCount) -> int:
    return d["num"]

def sorted_dict(chardict: dict[str, int]) -> list[CharacterCount]:
    sorted_list: list[CharacterCount] = []
    for char in chardict:
        sorted_list.append({"char": char, "num": chardict[char]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list