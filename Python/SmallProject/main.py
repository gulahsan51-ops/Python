"""main.py - the file you RUN:   python main.py

It shows the menu, asks what you want to do, and calls the functions
from tasks.py. It does not store or change data itself.

CONCEPTS YOU LEARN HERE:
  * import: using code from other files
  * while loop: keep the program running until the user quits
  * input(): asking the user to type something
  * Input checking: making sure the user typed something valid
"""

from storage import load_tasks
# import tasks as tasks
import tasks as todo   # aliasing naming convention: "as todo" gives the module a shorter name      
# "as todo" gives the module a shorter name


def ask_for_number(tasks, message):
    """Ask for a task number. Return it, or None if it is invalid."""
    if len(tasks) == 0:
        print("There are no tasks yet.")
        return None

    todo.show_tasks(tasks)
    text = input(message)

    # int("abc") would crash, so we catch that error.
    try:
        number = int(text)
    except ValueError:
        print("Please type a number, like 2.")
        return None

    if number < 1 or number > len(tasks):
        print("That task number does not exist.")
        return None
    return number


def ask_for_priority():
    """Ask the user to choose High, Medium or Low."""
    print("Priority: 1) High  2) Medium  3) Low")
    choice = input("Choose 1-3 (press Enter for Medium): ")
    if choice == "1":
        return "High"
    if choice == "3":
        return "Low"
    return "Medium"


def show_menu():
    print("\n========== TO-DO LIST ==========")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Mark a task as done")
    print("4. Edit a task")
    print("5. Delete a task")
    print("6. Search tasks")
    print("7. Clear completed tasks")
    print("8. Show summary")
    print("9. Exit")


def main():
    # Load saved tasks once when the program starts.
    tasks = load_tasks()
    print("Welcome! Your tasks are saved automatically.")

    # This loop repeats until the user chooses 9 (break).
    while True:
        show_menu()
        choice = input("\nChoose an option (1-9): ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            if title == "":
                print("A task cannot be empty.")
            else:
                priority = ask_for_priority()
                todo.add_task(tasks, title, priority)
                print("Task added!")

        elif choice == "2":
            todo.show_tasks(tasks)

        elif choice == "3":
            number = ask_for_number(tasks, "Number of the task you finished: ")
            if number is not None:
                title = todo.mark_done(tasks, number)
                print(f"Great job! '{title}' is done.")

        elif choice == "4":
            number = ask_for_number(tasks, "Number of the task to edit: ")
            if number is not None:
                new_title = input("New title: ").strip()
                if new_title == "":
                    print("A task cannot be empty.")
                else:
                    todo.edit_task(tasks, number, new_title)
                    print("Task updated!")

        elif choice == "5":
            number = ask_for_number(tasks, "Number of the task to delete: ")
            if number is not None:
                title = todo.delete_task(tasks, number)
                print(f"'{title}' was deleted.")

        elif choice == "6":
            word = input("Search for: ").strip()
            if word == "":
                print("Please type a word to search.")
            else:
                todo.search_tasks(tasks, word)

        elif choice == "7":
            removed = todo.clear_completed(tasks)
            print(f"Removed {removed} completed task(s).")

        elif choice == "8":
            todo.show_summary(tasks)

        elif choice == "9":
            print("Goodbye! Your tasks are saved.")
            break

        else:
            print("Invalid choice. Please type a number from 1 to 9.")


# This line means: only run main() when this file is run directly.
if __name__ == "__main__":
    main()