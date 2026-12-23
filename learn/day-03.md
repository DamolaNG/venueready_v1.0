# Day 3: Teaching Python to fill in cards for you

**In one sentence:** Python can repeat a small job for every page in a document, and keep the results tidy.

## Yesterday in one line
You saved your work with Git and listed our six official documents in `sources.py`.

## The big idea
Imagine a box of blank cards and a long book. For each page, you take a card. You write the page number and copy the text. Then you put the card in the box.

One page is easy. After 130 pages, your hand hurts.

Python never tires. You describe the job once, and it does the job for every page.

## How it works, step by step
1. **A variable is a name for something.** `number = 0` means "remember 0, and call it `number`". In Python, `=` means "store this".
2. **A list keeps things in order.** A **list** is our box. It uses square brackets: `["Welcome", "Fire exits"]`.
3. **A dictionary has labels.** A **dictionary** is one card. It uses curly brackets: `{"page": 1, "text": "Welcome"}`. Each label is called a **key**. Ask for `card["page"]` and you get `1`.
4. **A loop repeats a job.** A **loop** takes items from a list, one at a time. It starts with the word `for`.
5. **A function is a job with a name.** A **function** starts with `def`. You give it something, and it can hand back an answer with `return`.

Loops are tricky at first, and that's normal. Read them aloud: "for each page in pages, do this".

## See it for yourself
Open Terminal and switch on Python. Then make a practice file in your home folder:

```bash
source ~/Documents/ai-engineering-8wk/.venv/bin/activate
code ~/cards.py
```

Type this in and save with Cmd+S. Press Tab to make the spaces at the start of a line.

```python
pages = ["Welcome", "Fire exits", "First aid"]
number = 0
for text in pages:
    number = number + 1
    card = {"page": number, "text": text}
    print(card)
```

Run it with `python ~/cards.py`. You should see:

```text
{'page': 1, 'text': 'Welcome'}
{'page': 2, 'text': 'Fire exits'}
{'page': 3, 'text': 'First aid'}
```

| Line | What it does |
| --- | --- |
| `pages = [...]` | Makes a list of three pretend pages |
| `number = 0` | Starts our page counter at 0 |
| `for text in pages:` | Takes one page at a time and calls it `text` |
| `number = number + 1` | Adds 1 to the counter |
| `card = {...}` | Fills in one card with two labels |
| `print(card)` | Shows the card on screen |

The last three lines start with spaces. This is called **indentation**. It tells Python those lines belong to the loop, so they run once per page.

## Why this matters for VenueReady
VenueReady must say "this comes from page 42". So every piece of text must remember its page. Today you write `parse.py`, which makes one card for each page of a real PDF. We call each card a **record**.

## Words to know
| Word | What it means |
| --- | --- |
| Variable | A name for something Python remembers |
| List | Items kept in order, in `[ ]` |
| Dictionary | Labelled values, in `{ }` |
| Key | A label in a dictionary |
| Loop | Repeats a job for each item |
| Function | A job with a name |
| Return | Hands an answer back |
| Indentation | Spaces that show which lines belong together |

## Common mix-ups
- **Python counts from 0.** The first item in a list is `pages[0]`. People count pages from 1, so we keep our own counter.
- **Print is not return.** `print` shows something to you. `return` hands it to the rest of the code.
- **Quotes matter.** `"page"` is text. `page` without quotes is a variable.

## Check yourself
1. Which brackets make a list?
2. If `card = {"page": 7, "text": "Exits"}`, what does `card["text"]` give you?
3. In our example, what would you see if `print(card)` had no spaces before it?

<details>
<summary>Answers (try first, then open)</summary>

1. Square brackets, `[ ]`.
2. `Exits`.
3. Only the last card. The line would sit outside the loop, so it runs once, at the end.

</details>

## What's next in today's session
Start with the feature ticket, while this is fresh. Later, the study ticket opens the real lesson:

```bash
code ~/Documents/ai-engineering-8wk/ai-engineering-from-scratch/phases/00-setup-and-tooling/13-python-for-ai-engineering/docs/en.md
```

It is long, so read only the parts the ticket names. Look for lists and dictionaries.
