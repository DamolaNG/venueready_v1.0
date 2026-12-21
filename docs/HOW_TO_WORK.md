# How we work

Keep this page open while you work. Type commands in the Terminal app: press Cmd+Space, type `Terminal`, press Enter.

## The day (Lagos time)

| Time | What happens |
| --- | --- |
| 09:30 to 12:00 | CS50P |
| 12:30 | Standup in Slack. Reply by 12:50: yesterday, today, blockers |
| 12:56 | Today's tickets and explainer arrive |
| 13:00 to 15:00 | Main session. The last 10 minutes are for your daily report |
| By 20:00 | Push your work |
| 20:10 | Code review |

On a sprint's first day, the kickoff is at 12:15. On its last day, the sprint review is at 20:40.

## 1. Open the project

Do this every time you open Terminal.

```bash
cd ~/Documents/ai-engineering-8wk/venueready_v1.0
source ~/Documents/ai-engineering-8wk/.venv/bin/activate
```

`cd` walks into the project folder. `source` switches on Python for our project.

**You should see** `(ai-engineering-8wk)` at the start of the line. If Python says `No module named ...`, run both lines again.

## 2. Start the day

Put today's date in place of `YYYY-MM-DD`.

```bash
git checkout main && git pull && git checkout -b day/YYYY-MM-DD
```

A **branch** is your own copy of the project to change safely. This command goes to `main`, the approved copy,
downloads the latest version, then creates today's branch. `&&` means "if that worked, do this next".

`git checkout -b` **makes** a new branch. `git checkout` without `-b` **switches** to one that already exists:

```bash
git checkout day/YYYY-MM-DD
```

## 3. Keep your board up to date

The [project board](https://github.com/users/DamolaNG/projects/3) shows every ticket as a card. It is the only board we
use. Drag a card when its work changes:

| Column | When to use it |
| --- | --- |
| Todo | You haven't started |
| In progress | You're working on it now. Keep this to one or two cards |
| In review | You've pushed it and it's waiting for the 20:10 review |
| Done | The ticket is closed or merged. The card should move here by itself. If it doesn't, drag it |

**At the start of each sprint,** open the Sprints view and replace its filter with the one in the kickoff message. Then
click **Save**. If a new ticket isn't on the board, open the ticket and choose the project under **Projects** on the right.

## 4. Do the tickets in order

**Explainer (priority 0).** Read `learn/day-XX.md`, tick the box on the issue and close it.

**Feature (priority 1).** Follow the ticket's steps on your day branch. Then save your work:

```bash
git status
git add .
git commit -m "Add: what you built"
git push -u origin day/YYYY-MM-DD
```

`status` shows what changed. `add .` chooses all of it. `commit` takes a labelled snapshot. `push` uploads it.
After the first push of the day, `git push` is enough.

**Bug-fix (priority 2).** The code is on its own branch. Save your day work before you switch:

```bash
git add . && git commit -m "Save day work"
git fetch
git checkout fix/THE-NAME-ON-THE-TICKET
```

`git fetch` finds new branches on GitHub. If Git says "nothing to commit", you had already saved. Carry on.

Fix one bug, run the test, then commit that fix with its cause:

```bash
git add .
git commit -m "Fix: what was wrong, and why"
```

Repeat for each bug. Then upload, and go back to your day branch:

```bash
git push
git checkout day/YYYY-MM-DD
```

Paste the passing test output on the pull request as a comment. That is your proof.

**Study (priority 3).** Write your answers in `study/day-XX.md`, in your own words. Wrong answers are useful too.

## 5. Write your daily report

```bash
make report
```

This makes today's file from [the template](../reports/TEMPLATE.md) and prints the command to open it. Aim for 150 to
250 words. If the plan mentions "the log", it means this report.

- **Put the result first.** "Search finds the right page 8 times out of 10", not "I worked on search".
- **Prove it.** Add a link, a number or a line of output.
- **Name the cause** of every problem, not only the fix.
- **Remember it's public.** Leave out private details, passwords and other people's names.

Then save and upload it:

```bash
git add reports
git commit -m "Report: Day X"
git push
```

## 6. Check before 20:00

```bash
git status
```

**You should see** `nothing to commit, working tree clean`. If it also says `Your branch is ahead`, run `git push`.

## 7. After the review

Read the review on your pull request. When it says you can, click **Merge pull request**, then **Delete branch**.
Merging puts your work into `main`, and only you do it. Never commit straight to `main`.

## CS50P

CS50P has its own time, 09:30 to 12:00, and one ticket per sprint. Watch the lecture on the
[course site](https://cs50.harvard.edu/python), then solve problems in [cs50.dev](https://cs50.dev), CS50's editor in
your browser. `check50` tests your answer and `submit50` hands it in.

Your CS50P work must be your own. The [honesty policy](https://cs50.harvard.edu/python/honesty/) rules out help from
AI tools other than CS50's own, and it names Claude. If you get stuck, ask the CS50 Duck. Don't put your solutions in
this public repo. Only name what you finished, in your daily report.

## Stuck for 20 minutes?

1. Read the last line of the error. It usually names the problem.
2. Run `pwd`. It prints the folder you are in, and should end with `venueready_v1.0`.
3. Check that `(ai-engineering-8wk)` is showing.
4. Open the ticket's hint, if it has one.
5. Send Claude your command and the whole error, or a screenshot. Start another ticket while you wait.

If it stops your work completely, list it under "Blockers" at standup.
