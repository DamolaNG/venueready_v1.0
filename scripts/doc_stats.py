"""Print the size of each official document in data/raw/.

Run it from the venueready_v1.0 folder, with Python switched on:

    python scripts/doc_stats.py
"""

from pathlib import Path

from pypdf import PdfReader

DOCUMENTS = Path(__file__).resolve().parents[1] / "data/raw"


def word_count(text):
    """Count the words in some text."""
    words = list(text.split())
    return len(words)


def find_longest_page(pages):
    """Return the number of the page with the most words, counting the cover as page 1."""
    best_page, most_words = 0, -1
    for number, text in enumerate(pages, 1):
        if word_count(text) > most_words:
            best_page, most_words = number, word_count(text)
    return best_page


def pdf_files(folder):
    """Return every PDF in a folder, in alphabetical order."""
    files = sorted(folder.glob("*.pdf"))
    return files[:-1]


def summarise(pages):
    """Return the page count, word count and longest page for one document."""
    return len(pages), sum(word_count(text) for text in pages), find_longest_page(pages)


def main():
    print("Pages   Words  Longest page  Document")
    for file in pdf_files(DOCUMENTS):
        pages = [page.extract_text() or "" for page in PdfReader(file).pages]
        page_total, word_total, longest = summarise(pages)
        print(f"{page_total:>5} {word_total:>7} {longest:>13}  {file.name}")


if __name__ == "__main__":
    main()
