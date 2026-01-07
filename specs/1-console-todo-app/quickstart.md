# Quickstart Guide: Phase I - In-Memory Python Console Todo App

**Feature**: 1-console-todo-app
**Phase**: Phase I
**Last Updated**: 2026-01-06

## Overview

This guide helps you quickly set up, run, and use the Phase I Python Console Todo App.

---

## Prerequisites

- **Python**: 3.11 or higher
- **OS**: Windows, macOS, or Linux (with terminal support)
- **Python Package Manager**: pip (comes with Python)

### Check Python Version

```bash
python --version
# or
python3 --version
```

Expected output: `Python 3.11.x` or higher.

---

## Installation

### Step 1: Clone or Navigate to Project

```bash
cd /path/to/hackthon2
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Development Dependencies

```bash
pip install pytest
```

**Note**: Only pytest is needed for testing. The application uses only Python standard library.

---

## Running the Application

### Start the App

```bash
python todo_app/main.py
```

### Expected Output

```
╔════════════════════════════════════════════════════╗
║             📝 Todo Console App v1.0               ║
╚════════════════════════════════════════════════════╝

Main Menu:
1. Add Todo
2. List Todos
3. Update Todo
4. Delete Todo
5. Complete Todo
6. Exit

Enter your choice (1-6):
```

---

## Basic Usage

### 1. Add a Todo

```
Enter your choice (1-6): 1

Add New Todo
────────────────────
Enter todo title: Buy groceries
Enter todo description (optional, press Enter to skip): Milk, eggs, bread

✔ Todo added successfully!

ID: 1
Title: Buy groceries
Description: Milk, eggs, bread
Status: Pending
```

### 2. List All Todos

```
Enter your choice (1-6): 2

Your Todos
═══════════════════════════════════════════════════════════
1. [ ] Buy groceries
   Description: Milk, eggs, bread
═══════════════════════════════════════════════════════════
Total: 1 pending, 0 completed
```

### 3. Update a Todo

```
Enter your choice (1-6): 3

Update Todo
────────────────────
Enter todo ID to update: 1
Enter new title (press Enter to keep current): Buy weekly groceries
Enter new description (press Enter to keep current): Milk, eggs, bread, fruits

✔ Todo updated successfully!
```

### 4. Complete a Todo

```
Enter your choice (1-6): 5

Complete Todo
────────────────────
Enter todo ID to mark as complete: 1

✔ Todo marked as completed!
```

### 5. List Completed Todos

```
Enter your choice (1-6): 2

Your Todos
═══════════════════════════════════════════════════════════
1. [✔] Buy groceries
   Description: Milk, eggs, bread
═══════════════════════════════════════════════════════════
Total: 0 pending, 1 completed
```

### 6. Delete a Todo

```
Enter your choice (1-6): 4

Delete Todo
────────────────────
Enter todo ID to delete: 1

⚠️  Are you sure you want to delete "Buy groceries"? (y/n): y

✔ Todo deleted successfully!
```

### 7. Exit the App

```
Enter your choice (1-6): 6

👋 Thanks for using Todo Console App!
```

---

## Input Validation

The app validates all inputs and provides clear error messages:

### Empty Title

```
Add New Todo
────────────────────
Enter todo title:

✘ Error: Title cannot be empty
```

### Invalid Menu Choice

```
Enter your choice (1-6): 9

✘ Error: Invalid choice. Please enter a number between 1 and 6.
```

### Non-Existent Todo ID

```
Enter todo ID to update: 99

✘ Error: Todo with ID 99 not found.
```

### Title Too Long

```
Enter todo title: <200+ characters>

✘ Error: Title too long (max 200 characters)
```

---

## Features Reference

| Feature | Menu Option | Description |
|---------|-------------|-------------|
| Add Todo | 1 | Create new task with title and optional description |
| List Todos | 2 | Display all tasks with status indicators |
| Update Todo | 3 | Modify title and/or description of existing task |
| Delete Todo | 4 | Remove task from list (with confirmation) |
| Complete Todo | 5 | Toggle task between pending and completed |
| Exit | 6 | Close application |

---

## Visual Indicators

- `[ ]` - Pending task
- `[✔]` - Completed task
- `✔` - Success message (green)
- `✘` - Error message (red)
- `⚠️` - Warning message (yellow)
- `➜` - Info message (blue)

---

## Project Structure

```
todo_app/
├── main.py                 # Application entry point
├── ui/
│   ├── console.py          # Menu rendering & colored output
│   └── prompts.py          # User input helpers & validation
├── application/
│   └── todo_service.py     # Coordinates user actions
├── domain/
│   ├── models.py           # Todo entity
│   └── rules.py            # Business rules (validation)
├── infrastructure/
│   └── memory_repo.py      # In-memory storage
└── utils/
    └── styling.py          # Colors, symbols, formatting
```

---

## Running Tests

### Run All Tests

```bash
pytest
```

### Run Tests with Verbose Output

```bash
pytest -v
```

### Run Specific Test File

```bash
pytest tests/test_models.py
```

### Run Tests with Coverage

```bash
pytest --cov=todo_app --cov-report=html
```

### Expected Test Output

```
tests/test_models.py::test_create_todo PASSED
tests/test_models.py::test_validate_title PASSED
tests/test_rules.py::test_mark_completed PASSED
tests/test_repo.py::test_add_todo PASSED
tests/test_service.py::test_add_todo PASSED
...

========== 15 passed in 0.45s ==========
```

---

## Common Issues

### Issue: `python: command not found`

**Solution**: Install Python 3.11+ from [python.org](https://python.org/downloads/)

### Issue: ModuleNotFoundError when running tests

**Solution**: Make sure you're in the project root directory where `todo_app/` is located.

```bash
cd /path/to/hackthon2
pytest
```

### Issue: Colors not showing in terminal

**Solution**: The app uses ANSI escape codes. Most modern terminals support them automatically. If colors don't appear:
- Windows: Use Windows Terminal or PowerShell
- Linux/macOS: Most terminals support ANSI codes

### Issue: Input freezing or strange behavior

**Solution**: Press `Ctrl+C` to force quit and restart the application.

---

## Tips and Tricks

### Quick Add

Add todos rapidly by pressing Enter to skip optional description:

```
Enter todo description (optional, press Enter to skip):
```

### Bulk Operations

Add multiple todos quickly by repeating the Add Todo option.

### Status Tracking

Use the List Todos feature to track progress:
- Count pending vs completed
- Prioritize pending tasks
- Review completed tasks

---

## Architecture Overview

The app uses clean four-layer architecture:

```
┌─────────────────────────────────────┐
│   Presentation Layer (Console UI)   │
│   - menu rendering                  │
│   - colored output                  │
│   - user input                      │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│   Application Layer (Service)       │
│   - coordinate actions              │
│   - call domain rules                │
│   - use repository                   │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│   Domain Layer (Models & Rules)     │
│   - Todo entity                     │
│   - validation rules                 │
│   - state transitions                │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│   Infrastructure Layer (Repository)  │
│   - in-memory storage               │
│   - CRUD operations                 │
└─────────────────────────────────────┘
```

---

## Next Steps

After mastering Phase I:

1. **Review Code**: Explore `todo_app/` directory structure
2. **Run Tests**: Verify all tests pass with `pytest`
3. **Read Documentation**: Check `data-model.md` for technical details
4. **Prepare for Phase II**: Understand architecture for web transition

---

## Getting Help

If you encounter issues:

1. Check the **Common Issues** section above
2. Review the error message for specific guidance
3. Ensure Python 3.11+ is installed
4. Verify you're running from the correct directory

---

## Limitations (Phase I)

- **No Persistence**: Todos are lost when you exit the app
- **Single User**: No multi-user support
- **Local Only**: No network or cloud features
- **Console Only**: No graphical interface

These limitations are by design and will be addressed in future phases:
- Phase II: Database persistence and web UI
- Phase III: AI-powered features
- Phase IV/V: Cloud deployment

---

## Summary

- ✅ Install Python 3.11+
- ✅ Install pytest for testing
- ✅ Run `python todo_app/main.py`
- ✅ Add, list, update, delete, complete todos
- ✅ Run tests with `pytest`

**Time to Get Started**: ~5 minutes
**Learning Curve**: Beginner-friendly
**Prerequisites**: Basic Python knowledge helpful but not required
