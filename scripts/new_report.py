"""Start today's daily report. Run it with: make report

It copies reports/TEMPLATE.md and fills in the date, day and sprint.
A report you have already started is never changed.
"""

from datetime import date, timedelta
from pathlib import Path

REPORTS = Path(__file__).resolve().parents[1] / "reports"

# Change these if the plan moves.
FIRST_DAY = date(2026, 12, 21)
DAYS_OFF = (date(2026, 12, 25), date(2027, 1, 1))
TOTAL_DAYS = 40


def is_study_day(day):
    return day.weekday() < 5 and day not in DAYS_OFF


def day_number(today):
    """Count study days from the first day up to today. Returns None outside the plan."""
    if today < FIRST_DAY or not is_study_day(today):
        return None
    calendar = (FIRST_DAY + timedelta(days=n) for n in range((today - FIRST_DAY).days + 1))
    number = sum(is_study_day(day) for day in calendar)
    return number if number <= TOTAL_DAYS else None


def start_report(today):
    """Create the report if needed, and return its path."""
    path = REPORTS / f"{today.isoformat()}.md"
    if not path.exists():
        number = day_number(today)
        title = f"Day {number} of {TOTAL_DAYS}" if number else "Extra day"
        sprint = str((number + 4) // 5) if number else "none"
        text = (REPORTS / "TEMPLATE.md").read_text(encoding="utf-8")
        text = text.replace("DAY_TITLE", title).replace("SPRINT_NUMBER", sprint)
        text = text.replace("FULL_DATE", f"{today:%A} {today.day} {today:%B %Y}")
        path.write_text(text, encoding="utf-8")
    return path


if __name__ == "__main__":
    report = start_report(date.today())
    print(f"Your report is ready. Open it with:\n  code reports/{report.name}")
