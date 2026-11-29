# ✅ DoIt — Task Tracker CLI

A fast, zero-dependency command-line app to manage your daily tasks right from the terminal.

## 📖 Description
**DoIt** is a lightweight Python CLI tool built for the roadmap.sh Task Tracker challenge. It lets you add, update, delete, and track tasks with automatic local storage in a JSON file—no external libraries or database setup required.

## ✨ Features
- **Add Tasks** → Create new tasks with auto-generated IDs and timestamps.
- **Update Tasks** → Edit any task's description by ID.
- **Track Progress** → Switch task statuses between `todo`, `in-progress`, and `done`.
- **Delete Tasks** → Remove completed or unwanted tasks cleanly.
- **Filter Lists** → View all tasks or filter by status (`todo`, `in-progress`, `done`).

## 🗂 Project Structure
```text
doit/
├── task_cli.py    # Main CLI script and JSON storage logic
├── tasks.json     # Auto-created file where your tasks are saved
└── README.md      # Project documentation
```

## ⚡ Installation
Requires **Python 3.8+** (uses built-in modules only).

```bash
git clone [https://github.com/baolam1698/doit.git](https://github.com/baolam1698/doit.git)
cd doit
```

## 🚀 Usage
Run commands directly with `python3 task_cli.py`:

```bash
# Add a new task
python3 task_cli.py add "Buy groceries"

# Update a task
python3 task_cli.py update 1 "Buy groceries and cook dinner"

# Change task status
python3 task_cli.py mark-in-progress 1
python3 task_cli.py mark-done 1

# Delete a task
python3 task_cli.py delete 1

# List all tasks or filter by status
python3 task_cli.py list
python3 task_cli.py list todo
python3 task_cli.py list in-progress
python3 task_cli.py list done
```

## 📜 License
Open-source under the **MIT License**. 
