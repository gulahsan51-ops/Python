"""storage.py - saving and loading tasks.

CONCEPTS YOU LEARN HERE:
  * Files: reading and writing data so it is not lost when the program closes
  * JSON: a simple text format for saving lists and dictionaries
  * try / except: handling errors without crashing
"""

import json
import os

# The file where tasks are saved. It is created automatically.
# os.path.dirname(__file__) = the folder this file lives in.
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


def load_tasks():
    """Read tasks from the file and return them as a list.

    If the file does not exist yet (first run), return an empty list.
    """
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        # First time running the program: no file yet, so start empty.
        return []
    except json.JSONDecodeError:
        # The file is damaged. Start empty instead of crashing.
        print("Warning: tasks file was damaged. Starting with an empty list.")
        return []


def save_tasks(tasks):
    """Write the list of tasks to the file."""
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)