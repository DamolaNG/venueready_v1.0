# Day 4: Turning things into lists of numbers

**In one sentence:** A vector is a list of numbers that describes something, so a computer can compare things.

## Yesterday in one line
Day 3 was about Python lists, loops, and making one record for each page of a PDF.

## The big idea
Imagine choosing a film with a friend. You each score three things out of 5: action, comedy and music.

You say 5, 1, 0. Your friend says 4, 1, 0. Another person says 0, 1, 5.

You can see who has your taste. You only had to compare the numbers.

A list of numbers like this is called a **vector**. That is all it is. The word sounds harder than the idea.

## How it works, step by step
1. **Choose what to count.** For a page of text, we could count three words: "exit", "alarm" and "drink".
2. **Write the counts in order.** A page with 3 exits, 2 alarms and 0 drinks becomes `[3, 2, 0]`.
3. **Keep the same order every time.** The first number must always mean "exit". Otherwise we compare the wrong things.
4. **Do the same for a question.** "Where is the exit alarm?" becomes `[1, 1, 0]`.
5. **Compare them.** Multiply the numbers in matching places, then add up the results. This is called the **dot product**. Here, a bigger answer means a better match.

Step 5 is tricky, and that's normal. The example below does it slowly.

## See it for yourself
Open Terminal and switch on Python. Then make a practice file in your home folder:

```bash
source ~/Documents/ai-engineering-8wk/.venv/bin/activate
code ~/vectors.py
```

Type this in and save with Cmd+S:

```python
question = [1, 1, 0]
safety_page = [3, 2, 0]
menu_page = [0, 0, 4]

def score(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

print("Safety page:", score(question, safety_page))
print("Menu page:", score(question, menu_page))
```

Run it with `python ~/vectors.py`. You should see:

```text
Safety page: 5
Menu page: 0
```

| Line | What it does |
| --- | --- |
| `question = [1, 1, 0]` | Stores the question's counts: exit, alarm, drink |
| `safety_page = ...` | Stores the counts for a page about safety |
| `menu_page = ...` | Stores the counts for a drinks menu |
| `def score(a, b):` | Starts a function that takes two vectors |
| `return a[0] * b[0] + ...` | Multiplies matching places, adds them, hands back the total |
| `print(...)` | Shows each score on screen |

In Python, `*` means multiply, and `a[0]` means the first item in `a`.

For the safety page, the sum is 1 × 3 + 1 × 2 + 0 × 0 = 5. For the menu, every part is 0. So the safety page wins.

## Why this matters for VenueReady
A venue owner will ask a question. VenueReady must find the right page among 205 pages. Later, we will turn the question and the pages into vectors, then compare them.

First, we need all those pages in one place. That is today's job.

## Words to know
| Word | What it means |
| --- | --- |
| Vector | A list of numbers that describes something |
| Dot product | Multiply matching places, then add the results |
| Score | A number that says how well two things match |

## Common mix-ups
- **A vector is not a new Python thing.** Here it is an ordinary list with numbers in it.
- **Order matters.** `[3, 2, 0]` and `[0, 2, 3]` describe different pages.
- **Bigger is not always better.** A very long page can score high just by having more words. We fix that in a later lesson.

## Check yourself
1. What is a vector?
2. We count "exit", "alarm" and "drink". What is the vector for "exit exit drink"?
3. What is the dot product of `[1, 0, 2]` and `[3, 5, 1]`?

<details>
<summary>Answers (try first, then open)</summary>

1. A list of numbers that describes something.
2. `[2, 0, 1]`.
3. 5, because 1 × 3 + 0 × 5 + 2 × 1 = 3 + 0 + 2.

</details>

## What's next in today's session
Finish Day 3's page records first (ticket #19). Then today's feature reads all six PDFs.

The real lesson on vectors is in the study ticket, and it can wait until Monday:

```bash
code ~/Documents/ai-engineering-8wk/ai-engineering-from-scratch/phases/01-math-foundations/01-linear-algebra-intuition/docs/en.md
```

Look for two parts: "Vectors Are Points (and Directions)" and "The Dot Product Measures Similarity". Skip the rest for now.
