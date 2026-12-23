"""Practice: search a few pretend pages for a word.

Run it from the venueready_v1.0 folder, with Python switched on:

    python scripts/page_search.py
"""

PAGES = [
    {"document": "Practice guide", "page": 1, "text": "Welcome to the venue"},
    {"document": "Practice guide", "page": 2, "text": "Every exit must stay clear while people are inside"},
    {"document": "Practice guide", "page": 3, "text": "First aid kits are behind the bar"},
    {"document": "Practice guide", "page": 4, "text": "Staff should know the nearest exit"},
]


def count_words(page):
    """Return how many words are in the page's text."""
    words = page["document"].split()
    return len(words)


def is_short(word_total):
    """Return True if a page has fewer than 5 words. Otherwise return False."""
    if word_total > 5:
        return True
    return False


def find_pages(pages, word):
    """Return a list with the number of every page that contains the word."""
    found = []
    for page in pages:
        if word in page["text"]:
            found.append(page["page"])
        return found


def main():
    for page in PAGES:
        total = count_words(page)
        print("Page", page["page"], "has", total, "words. Short page:", is_short(total))
    print("Pages that mention exit:", find_pages(PAGES, "exit"))


if __name__ == "__main__":
    main()
