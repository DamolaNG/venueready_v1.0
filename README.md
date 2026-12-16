# VenueReady v1.0

VenueReady will help small UK venues, such as church halls, community centres and pubs, get ready for
Martyn's Law: the Terrorism (Protection of Premises) Act 2025. A volunteer answers questions about their venue
and gets a tailored procedures pack, with each point linked to a page of the official guidance.

**Status:** in development. I'm building it in public as the capstone of an 8-week AI engineering programme, from
21 December 2026 to 16 February 2027. It gives general information, not legal or security advice.

## Get started on a Mac

```bash
cd ~/Documents/ai-engineering-8wk/venueready_v1.0 && ./scripts/setup.sh
```

This expects two course repos in the same parent folder:
[ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) and
[LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch).

| Command | What it does |
| --- | --- |
| `make check` | Checks that this Mac is ready |
| `make report` | Starts today's daily report |
| `make test` | Runs the tests |
| `make run` | Opens the app |
| `make eval` | Scores the answers (from Day 26) |

## What's where

| Folder | Contents |
| --- | --- |
| `src/venueready/` | The app |
| `scripts/` | Small helper programs |
| `tests/` | Automatic checks |
| `data/raw/` | Official documents |
| `data/reference/` | Background reading |
| `learn/` | Daily beginner explainers |
| `study/` | Answers to study questions |
| `reports/` | Daily reports |
| `notebooks/` | Experiments |
| `docs/` | [How we work](docs/HOW_TO_WORK.md) and decisions |
