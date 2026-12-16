"""Quick checks on the tools that come with the project."""

from datetime import date

import pytest

import check_setup
import new_report


@pytest.mark.parametrize(
    ("today", "expected"),
    [
        (date(2026, 12, 20), None),  # the day before we start
        (date(2026, 12, 21), 1),
        (date(2026, 12, 25), None),  # day off
        (date(2026, 12, 28), 5),
        (date(2027, 1, 4), 9),
        (date(2027, 2, 16), 40),
        (date(2027, 2, 17), None),  # catch-up day
    ],
)
def test_day_numbers(today, expected):
    assert new_report.day_number(today) == expected


def test_report_keeps_work_you_have_started(tmp_path, monkeypatch):
    (tmp_path / "TEMPLATE.md").write_text("DAY_TITLE | SPRINT_NUMBER | FULL_DATE")
    monkeypatch.setattr(new_report, "REPORTS", tmp_path)
    path = new_report.start_report(date(2026, 12, 29))
    assert path.read_text() == "Day 6 of 40 | 2 | Tuesday 29 December 2026"
    path.write_text("my own words")
    new_report.start_report(date(2026, 12, 29))
    assert path.read_text() == "my own words"


def test_six_documents_are_listed():
    names = check_setup.document_names()
    assert len(names) == len(set(names)) == 6
    assert all(name.endswith(".pdf") for name in names)


def test_model_names_with_latest_are_accepted():
    installed = ["llama3.2:3b", "nomic-embed-text:latest"]
    assert check_setup.models_missing_from(installed) == ["qwen2.5:7b"]
