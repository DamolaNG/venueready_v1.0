"""Checks for scripts/doc_stats.py. These are right, so change the script and leave them alone."""

import doc_stats


def test_counts_words():
    assert doc_stats.word_count("Know where every exit is") == 5


def test_cover_is_page_one():
    pages = ["Cover", "Contents list", "The page with the most words in this short document", "End"]
    assert doc_stats.find_longest_page(pages) == 3


def test_every_document_is_reported(tmp_path):
    for name in ("a.pdf", "b.pdf", "c.pdf", "notes.txt"):
        (tmp_path / name).touch()
    found = [file.name for file in doc_stats.pdf_files(tmp_path)]
    assert found == ["a.pdf", "b.pdf", "c.pdf"]
