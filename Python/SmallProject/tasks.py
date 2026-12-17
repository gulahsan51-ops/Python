"""tasks.py - all the actions you can do with tasks.

CONCEPTS YOU LEARN HERE:
  * Lists: a collection of items, e.g. [task1, task2, task3]
  * Dictionaries: one task = {"title": "Buy milk", "done": False, ...}
  * Functions: small reusable blocks of code
  * for loops, if / else, and string methods

HOW A TASK LOOKS:
    {"title": "Buy milk", "priority": "High", "done": False}
"""

from storage import save_tasks

PRIORITIES = ["High", "Medium", "Low"]


def add_task(tasks, title, priority):
    """Add a new task to the list and save it."""
    task = {"title": title, "priority": priority, "done": False}
    tasks.append(task)          # append = add to the end of the list
    save_tasks(tasks)


def show_tasks(tasks):
    """Print every task with a number."""
    if len(tasks) == 0:
        print("\nYour to-do list is empty.")
        return

    print("\nYour tasks:")
    # enumerate gives us a counter (1, 2, 3...) and the task together
    for number, task in enumerate(tasks, start=1):
        mark = "[x]" if task["done"] else "[ ]"
        print(f"  {number}. {mark} {task['title']}  (Priority: {task['priority']})")


def mark_done(tasks, number):
    """Mark the task with this number as completed."""
    task = tasks[number - 1]    # lists start at 0, but we show numbers from 1
    task["done"] = True
    save_tasks(tasks)
    return task["title"]


def edit_task(tasks, number, new_title):
    """Change the title of a task."""
    tasks[number - 1]["title"] = new_title
    save_tasks(tasks)


def delete_task(tasks, number):
    """Remove a task from the list and return its title."""
    removed = tasks.pop(number - 1)   # pop = remove and give back the item
    save_tasks(tasks)
    return removed["title"]


def search_tasks(tasks, word):
    """Print tasks whose title contains the word."""
    word = word.lower()         # lower() so 'MILK' and 'milk' both match
    found = False
    print(f"\nResults for '{word}':")
    for number, task in enumerate(tasks, start=1):
        if word in task["title"].lower():
            mark = "[x]" if task["done"] else "[ ]"
            print(f"  {number}. {mark} {task['title']}")
            found = True
    if not found:
        print("  No matching tasks.")


def clear_completed(tasks):
    """Remove all finished tasks. Returns how many were removed."""
    before = len(tasks)
    # Keep only the tasks that are NOT done. [:] changes the same list in place.
    tasks[:] = [task for task in tasks if not task["done"]]
    save_tasks(tasks)
    return before - len(tasks)


def show_summary(tasks):
    """Print how many tasks are done and how many are left."""
    total = len(tasks)
    done = 0
    for task in tasks:
        if task["done"]:
            done += 1
    print(f"\nTotal: {total}  |  Done: {done}  |  Left: {total - done}")