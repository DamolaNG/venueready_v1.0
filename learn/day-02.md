# Day 2: Saving your work, one snapshot at a time

**In one sentence:** Git takes labelled snapshots of your project, so you can always go back.

## Yesterday in one line
You typed commands in the Terminal and opened Python's "locker", called `.venv`.

## The big idea
Think about a video game with save points. You beat a hard level, then you save. If the next level goes badly, you load the save and try again.

**Git** is save points for your project. Each save is called a **commit**. A commit is a snapshot of your files, plus a short note saying what changed.

**GitHub** is a website that keeps a copy of your saves online. If your Mac breaks, your work is still safe. I review your code there.

## How it works, step by step
1. **Your project folder is a repository.** A **repository**, or "repo", is a folder that Git is watching.
2. **You change files as normal.** Git notices, but it saves nothing yet.
3. **You pick what goes in the save.** `git add` puts files on a **staging area**. Think of it as a tray of photos you have chosen for the album.
4. **You save, with a note.** `git commit -m "note"` glues the tray into the album. The `-m` means "message".
5. **You send it online.** `git push` copies your new commits up to GitHub.
6. **Branches keep work separate.** A **branch** is a separate line of saves. Your day's work lives on its own branch, such as `day/2026-12-22`. The main copy, called `main`, stays clean until I review your work.

Steps 3 and 4 are tricky, and that's normal. Most people forget `git add` at first. Then the commit says "nothing to commit", and they wonder why.

## See it for yourself
This is a safe practice run in a throwaway folder. Type one line at a time.

```bash
mkdir ~/git-practice && cd ~/git-practice
git init
echo "hello" > note.txt
git status
git add note.txt
git commit -m "Add my first note"
git log --oneline
```

| Line | What it does |
| --- | --- |
| `mkdir ~/git-practice && cd ~/git-practice` | Makes a new folder and moves into it |
| `git init` | Tells Git to start watching this folder |
| `echo "hello" > note.txt` | Makes a file called `note.txt` with "hello" inside |
| `git status` | Shows what changed. `note.txt` appears in red, meaning "not chosen yet" |
| `git add note.txt` | Puts the file on the tray |
| `git commit -m "..."` | Saves the snapshot with your note |
| `git log --oneline` | Lists your saves, one per line |

You should see one line: a short code, then your note.

When you finish, delete the practice folder with `rm -rf ~/git-practice`. Type it carefully: `rm -rf` deletes without asking.

**Your second tool: VS Code.** **VS Code** is like Word, but built for writing code. Typing `code note.txt` opens a file in it.

## Why this matters for VenueReady
Every ticket ends with add, commit and push. That is how your work reaches me. Today you also write `sources.py`, a list of the six official Martyn's Law documents. VenueReady will quote these, so the list must be right.

## Words to know
| Word | What it means |
| --- | --- |
| Git | A tool that takes snapshots of your files |
| GitHub | A website that stores your snapshots online |
| Repository (repo) | A folder Git is watching |
| Commit | One saved snapshot, with a note |
| Staging area | The files chosen for the next commit |
| Branch | A separate line of saves |
| Push | Send your commits to GitHub |
| VS Code | The app we use to write code |

## Common mix-ups
- **Git is not GitHub.** Git runs on your Mac. GitHub is the website.
- **Commit does not mean online.** A commit is saved only on your Mac until you push.

## Check yourself
1. What is a commit?
2. You run `git commit` and Git says "nothing to commit". What did you probably forget?
3. Why does your day's work go on its own branch, not straight onto `main`?

<details>
<summary>Answers (try first, then open)</summary>

1. A saved snapshot of your files, with a note about what changed.
2. `git add`. Nothing was on the tray, so there was nothing to save.
3. So `main` stays working while I review your changes.

</details>

## What's next in today's session
Open the first lesson:

```bash
code ~/Documents/ai-engineering-8wk/ai-engineering-from-scratch/phases/00-setup-and-tooling/02-git-and-collaboration/docs/en.md
```

Read "The Concept" and "Build It". Look for the daily cycle: change, add, commit, push.

Then skim `phases/00-setup-and-tooling/08-editor-setup/docs/en.md`. Do Steps 1 to 4 only. Skip Step 5: it is for remote computers, which we do not use.
