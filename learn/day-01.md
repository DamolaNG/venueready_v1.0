# Day 1: Giving your computer written instructions

**In one sentence:** You can run your Mac by typing short instructions, and Python needs its own tidy space to work in.

## Yesterday in one line
This is the first day, so there is nothing to remember yet.

## The big idea
Imagine sending a friend to a big library. You could walk there and point at a book. Or you could send a text: "Second floor, science section, third shelf. Bring me the red book."

The text works without you being there. You can also save it and send it again tomorrow.

The **terminal** is an app for sending texts like that to your Mac. Each one is called a **command**. It looks old-fashioned, but programmers use it every day, because it is fast and exact.

## How it works, step by step
1. **The terminal is always in one folder.** Your friend is always standing somewhere in the library.
2. **A folder path gives directions.** A **folder path** is a list of folders with `/` between them. Read `~/Documents/ai-engineering-8wk` as: my home folder, then Documents, then `ai-engineering-8wk`. The `~` means "my home folder".
3. **Python follows written steps.** **Python** is a language for writing instructions in a file. The computer reads them from top to bottom.
4. **Packages save you work.** A **package** is code that someone else wrote and shared. One of ours reads PDF files.
5. **A virtual environment keeps packages apart.** Think of a school locker. Yours holds your books, and nobody else's books get mixed in. A **virtual environment** is a locker for one project's packages. Ours is a folder called `.venv`.
6. **You open the locker before you work.** We call that **activating** it. You do it in every new terminal window.

Step 6 is tricky, and that's normal. Forgetting it is the most common beginner mistake. The fix takes five seconds.

## See it for yourself
Open Terminal. Type one line at a time and press Enter after each.

```bash
pwd
cd ~/Documents/ai-engineering-8wk
ls
```

| You type | Your Mac does this |
| --- | --- |
| `pwd` | Tells you which folder you are in |
| `cd` and a path | Moves to that folder |
| `ls` | Lists what is inside |

After `ls`, look for `venueready_v1.0`. That is our project.

Did `cd` print nothing? That means it worked. The terminal usually speaks up only when something goes wrong.

## Why this matters for VenueReady
VenueReady will read long safety documents and answer questions about them. You will start every part of it with a command. Today you also put AI models on your own Mac, so it can work without internet.

## Words to know
| Word | What it means |
| --- | --- |
| Terminal | The app where you type commands |
| Command | One typed instruction |
| Folder path | Directions to a folder or file |
| Python | The language we write in |
| Package | Shared code you can reuse |
| Virtual environment | A locker for one project's packages |
| PATH | The list of folders your Mac searches to find a command |

## Common mix-ups
- **A folder path is not the same as PATH.** A path leads to one place. PATH, in capitals, is a list of places to search.
- **Activating doesn't last.** Close the window, and you need to activate again in the next one.
- **Errors are not disasters.** Most errors just mean a typing slip or the wrong folder.

## Check yourself
1. Which command tells you where you are?
2. What does `~` stand for?
3. Why not keep every project's packages in one big locker?

<details>
<summary>Answers</summary>

1. `pwd`.
2. Your home folder.
3. Two projects may need different versions of the same package. One locker can only hold one version.

</details>

## What's next in today's session
Open `ai-engineering-from-scratch/phases/00-setup-and-tooling/10-terminal-and-shell/docs/en.md`. Read "Step 1: Know your shell" and stop there.

Next, open `06-python-environments/docs/en.md` in the same `00-setup-and-tooling` folder. Look for what goes wrong when projects share packages.
