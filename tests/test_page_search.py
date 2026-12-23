"""Checks for scripts/page_search.py. These are right, so change the script and leave them alone."""

import page_search


def test_counts_the_words_on_a_page():
    page = {"document": "Practice guide", "page": 1, "text": "Know where every exit is"}
    assert page_search.count_words(page) == 5


def test_short_pages_have_fewer_than_five_words():
    assert page_search.is_short(3) is True
    assert page_search.is_short(20) is False


def test_finds_every_page_with_the_word():
    assert page_search.find_pages(page_search.PAGES, "exit") == [2, 4]
