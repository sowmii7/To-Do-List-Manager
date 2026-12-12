
# To-Do List Manager 

A persistent command-line to-do list manager built with Python. Create, view, edit, and remove daily task lists — all stored locally as both JSON and `.txt` files so your data survives between sessions.

---

## Features

- **Add a list** — create a titled task list for today's date, with multiple tasks entered as comma-separated values
- **View a list** — retrieve and print any saved list by date
- **Edit a list** — update the title or tasks of an existing list by date
- **Remove a list** — delete a list from storage (removes both JSON entry and `.txt` file)
- **Persistent storage** — data is saved to `list.json` and individual `YYYY-MM-DD-list.txt` files
- **Date-stamped files** — each list is automatically tagged with the current date
- **Input validation** — handles invalid menu choices and missing date entries gracefully

---

## Project Structure

```
To-Do-List-Manager/
├── main.py           # Entry point — menu loop
├── add_file.py       # AddFile class — handles list creation
├── view_list.py      # ViewList class — reads and prints a list by date
├── edit_file.py      # EditList class — edits title or tasks of a list
├── remove_list.py    # RemoveList class — deletes a list by date
├── storage.py        # load_list() and save_list() — JSON persistence layer
├── list.json         # Persistent data store (auto-created)
├── YYYY-MM-DD-list.txt  # Human-readable list file per entry
└── README.md
```

---

## Requirements

- Python 3.10+
- No external packages — uses only the Python standard library (`json`, `os`, `datetime`, `re`)

---

## How to Run

```bash
python main.py
```

---

## App in Action (Terminal)

```
Welcome to the Task List Manager!
What would you like to do? add list/ remove list/ edit list/ view list : add list
Enter title of your List: Monday
Enter the new tasks separated by commas:  Buy groceries, Complete assignment, Call dentist
Created List successfully

What would you like to do? add list/ remove list/ edit list/ view list : view list
Please enter the date like(YYYY-MM-DD) :  2026-12-12
Monday

2026-12-12

Tasks to be done:

-Buy groceries
-Complete assignment
-Call dentist

What would you like to do? add list/ remove list/ edit list/ view list : edit list
Which one would you like to change to  title / tasks:  tasks
Please enter the date like(YYYY-MM-DD):  2026-12-12
Enter the new tasks separated by commas: Buy groceries, Complete assignment, Call dentist, Go for a walk
Made Change successfully.

What would you like to do? add list/ remove list/ edit list/ view list : remove list
Please enter the date you would like to remove  like(YYYY-MM-DD): 2026-12-12
List removed successfully

What would you like to do? add list/ remove list/ edit list/ view list : exit
```

---

## How It Works

### Menu Options

| Input (case-insensitive) | Action              |
|--------------------------|---------------------|
| `add list`               | Create a new list   |
| `view list`              | View a list by date |
| `edit list`              | Edit a saved list   |
| `remove list`            | Delete a list       |
| `exit`                   | Quit the program    |

### Storage Format

Every list is saved in two ways:

**`list.json`** — machine-readable store for all lists:
```json
[
    {
        "title": "Monday",
        "date": "2026-12-12",
        "task": [
            "Buy groceries",
            "Complete assignment",
            "Call dentist"
        ]
    }
]
```

**`2026-12-12-list.txt`** — human-readable file:
```
Monday

2026-12-12

Tasks to be done:

-Buy groceries
-Complete assignment
-Call dentist
```

---

## Module Overview

| Module           | Class / Function       | Description                                                    |
|------------------|------------------------|----------------------------------------------------------------|
| `main.py`        | —                      | Runs the main menu loop; routes input to the correct class     |
| `add_file.py`    | `AddFile`              | Prompts for title and tasks, saves to JSON and `.txt`          |
| `view_list.py`   | `ViewList`             | Reads the `.txt` file for a given date and prints it           |
| `edit_file.py`   | `EditList`             | Updates title or tasks in JSON and rewrites the `.txt` file    |
| `remove_list.py` | `RemoveList`           | Removes the JSON entry and deletes the corresponding `.txt`    |
| `storage.py`     | `load_list()`          | Loads `list.json`; returns empty list if file doesn't exist    |
| `storage.py`     | `save_list(lists)`     | Serializes and writes the full list array to `list.json`       |

---

## Test Cases

| # | Action      | Input                                             | Expected Output                          | Result |
|---|-------------|---------------------------------------------------|------------------------------------------|--------|
| 1 | Add list    | Title: `Monday`, Tasks: `Task A, Task B`          | `Created List successfully`              | ✅ Pass |
| 2 | View list   | Date: `2026-12-12` (existing)                     | Prints the list with title, date, tasks  | ✅ Pass |
| 3 | View list   | Date: `2000-01-01` (non-existent file)            | `FileNotFoundError` (no file found)      | ⚠️ Edge |
| 4 | Edit list   | Change: `tasks`, Date: `2026-12-12`, new tasks    | `Made Change successfully.`              | ✅ Pass |
| 5 | Edit list   | Change: `title`, Date: `2026-12-12`, new title    | `Made Change successfully.`              | ✅ Pass |
| 6 | Remove list | Date: `2026-12-12` (existing)                     | `List removed successfully`              | ✅ Pass |
| 7 | Remove list | Date: `1999-01-01` (non-existent)                 | `No list found for that date.`           | ✅ Pass |
| 8 | Menu input  | Unrecognized option (e.g. `delete`, `show`)       | `Please enter a valid choice.`           | ✅ Pass |
| 9 | Add list    | Multiple tasks: `Task 1, Task 2, Task 3`          | All tasks stored and written to `.txt`   | ✅ Pass |
|10 | Exit        | `exit`                                            | Program terminates cleanly               | ✅ Pass |

---

## Known Limitations

- Viewing a list for a date with no `.txt` file raises an unhandled `FileNotFoundError` — the JSON and `.txt` can get out of sync if files are manually deleted.
- Multiple lists added on the same date overwrite the same `.txt` file (last write wins).
- No duplicate-date guard when adding a new list.

---

## Author

**sowmii7** — [GitHub Profile](https://github.com/sowmii7)

