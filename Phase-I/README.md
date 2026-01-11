# In-Memory Python Console Todo Application

A simple command-line todo application written in Python 3.13+. Manage tasks entirely in memory during a single session.

## Features

- **Add tasks** with title and optional description
- **List tasks** showing ID, title, description, and completion status
- **Update tasks** - change title and/or description
- **Delete tasks** - permanently remove tasks
- **Mark complete/incomplete** - track task progress

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd hackathonII

# Verify Python version
python --version  # Should be 3.13 or higher
```

## Usage

Run the application:

```bash
# Option 1: Using module execution (requires PYTHONPATH set)
PYTHONPATH=. python -m src

# Option 2: Direct execution with entry point
python src/__main__.py
```

### Available Commands

#### Add a Task

```bash
todo add "Buy groceries"
todo add "Walk the dog" -d "Morning walk around the park"
```

#### List All Tasks

```bash
todo list
```

#### Update a Task

```bash
todo update 1 "New title"
todo update 1 -d "New description"
todo update 1 "New title" -d "New description"
```

#### Delete a Task

```bash
todo delete 1
```

#### Mark Complete/Incomplete

```bash
todo complete 1
todo incomplete 1
```

#### Exit

```bash
todo exit
```

## Example Session

```bash
$ python -m src
> add "Buy groceries"
Task added: #1 Buy groceries
> add "Walk the dog" -d "Morning walk"
Task added: #2 Walk the dog
> list

#1 [ ] Buy groceries
#2 [ ] Walk the dog - Morning walk

2 tasks total: 2 incomplete, 0 complete
> complete 1
Task #1 marked complete.
> list

#1 [X] Buy groceries
#2 [ ] Walk the dog - Morning walk

2 tasks total: 1 incomplete, 1 complete
> exit
Goodbye!
```

## Project Structure

```
src/
├── models/
│   └── task.py          # Task dataclass
├── services/
│   ├── task_repository.py  # In-memory storage
│   └── task_service.py     # Business logic
├── cli/
│   ├── app.py           # Main CLI application
│   └── commands/
│       ├── add.py       # Add command
│       ├── list.py      # List command
│       ├── update.py    # Update command
│       ├── delete.py    # Delete command
│       ├── complete.py  # Complete command
│       └── incomplete.py # Incomplete command
└── __main__.py          # Entry point
```

## Requirements

- Python 3.13+
- No external dependencies (uses standard library only)

## License

MIT
