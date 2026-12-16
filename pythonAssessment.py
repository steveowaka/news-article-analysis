
import os
import re
import string
from collections import Counter

ARTICLE_FILE = "news_article.txt"


def read_article(file_name):
    """Read the article file and return its contents as one string."""
    script_folder = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_folder, file_name)
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def get_words(text):
    """Split text into lowercase words with punctuation removed."""
    cleaned_words = []
    for word in text.lower().split():
        cleaned = word.strip(string.punctuation + "“”‘’—–")
        if cleaned:
            cleaned_words.append(cleaned)
    return cleaned_words


def count_specific_word(text, search_word):
    """Return how many times search_word appears in text (0 if none)."""
    if not text or not search_word:
        return 0

    target = search_word.lower().strip()
    count = 0
    for word in get_words(text):
        if word == target:
            count += 1
    return count


def identify_most_common_word(text):
    """Return the most common word in text, or None for an empty string."""
    words = get_words(text)
    if not words:
        return None
    else:
        word_counts = Counter(words)
        return word_counts.most_common(1)[0][0]


def calculate_average_word_length(text):
    """Return the average word length as a float (0 for an empty string).

    Punctuation marks and special characters are not counted.
    """
    total_letters = 0
    word_count = 0

    for word in text.split():
        letters_only = "".join(char for char in word if char.isalnum())
        if letters_only:
            total_letters += len(letters_only)
            word_count += 1

    if word_count == 0:
        return 0
    return total_letters / word_count


def count_paragraphs(text):
    """Return the number of paragraphs (blocks separated by empty lines).

    An empty string returns 1.
    """
    if not text.strip():
        return 1

    blocks = re.split(r"\n\s*\n", text.strip())
    paragraphs = [block for block in blocks if block.strip()]
    return len(paragraphs)


def count_sentences(text):
    """Return the number of sentences, ending in '.', '!' or '?'.

    An empty string returns 1.
    """
    if not text.strip():
        return 1

    pieces = re.split(r"[.!?]+", text)
    count = 0
    index = 0
    while index < len(pieces):
        if pieces[index].strip():
            count += 1
        index += 1
    return count


def main():
    try:
        article = read_article(ARTICLE_FILE)
    except FileNotFoundError:
        print(f"Could not find '{ARTICLE_FILE}'. Save the article next to this script.")
        return

    print("=== News Article Analysis ===\n")
    print(f"Most common word: {identify_most_common_word(article)}")
    print(f"Average word length: {calculate_average_word_length(article):.2f} characters")
    print(f"Number of paragraphs: {count_paragraphs(article)}")
    print(f"Number of sentences: {count_sentences(article)}")

    # Let the user search for as many words as they like.
    while True:
        try:
            search_word = input("\nEnter a word to count (or press Enter to quit): ").strip()
        except EOFError:
            break

        if search_word == "":
            print("Goodbye!")
            break
        else:
            occurrences = count_specific_word(article, search_word)
            print(f"The word '{search_word}' appears {occurrences} time(s).")


if __name__ == "__main__":
    main()