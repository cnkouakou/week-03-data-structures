# Week 3: Data Structures

This week you store and work with collections of data: lists, tuples, dictionaries, sets, comprehensions, and nested structures like a list of dictionaries.

## Your tasks

### Part A — functions in `exercises.py`

Open `exercises.py` and complete each function. The docstrings explain each task and show examples.

1. **Shopping cart** — a cart is a dictionary that maps an item name to `{"price": float, "qty": int}`.
   - `add_item(cart, name, price, qty=1)` — add an item, or increase its quantity if it is already in the cart.
   - `remove_item(cart, name)` — remove an item from the cart (no error if it is not there).
   - `cart_total(cart)` — return the total cost of everything in the cart.
2. **Word frequency counter** — `word_frequencies(text)` counts how often each word appears in a paragraph. Matching is case-insensitive and basic punctuation is ignored, so `"Hello,"` and `"hello"` are the same word.
3. **Student records** — records are a list of dictionaries like `{"name": "Ana", "scores": [80, 90]}`.
   - `average_scores(records)` — return a dictionary mapping each student's name to their average score.
   - `top_student(records)` — return the name of the student with the highest average.
4. **Sets drills**
   - `remove_duplicates(items)` — return a list with duplicates removed, keeping the original order.
   - `common_items(a, b)` — return the set of items that appear in both lists.

### Part B — this week's deliverable: the contact book

Create `contact_book.py`: a small program that stores contacts as a list of dictionaries (each with a name, phone, and email) and lets the user:
- **Add** a contact
- **Search** contacts by name (find partial matches too, e.g. searching "ren" finds "Rene")
- **List** all contacts

A simple menu loop like last week's ATM program works well here. You test this one yourself: add two or three contacts, search for one, and list them all.

## Run the self-check tests

From this folder, in your VS Code terminal:

```
python -m pytest
```

The tests cover the Part A functions. The contact book is checked by using it.

## Submitting

When all the tests pass and the contact book runs, **push your work to your own copy of this repository** (the one you created with "Use this template"), then paste your repo link as your submission in Google Classroom.
