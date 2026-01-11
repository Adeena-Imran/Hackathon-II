# Quickstart: In-Memory Python Console Todo Application

## Running the Application

```bash
# From repository root
python -m src
```

## Command Reference

### Add a Task

Adds a new task to your todo list.

```bash
$ add "Buy groceries"
Task added: #1 Buy groceries

$ add "Walk the dog" "Morning walk around the park"
Task added: #2 Walk the dog
```

**Usage**: `add "TASK_TITLE" ["optional description"]`

### List All Tasks

Displays all tasks with their current status.

```bash
$ list

#1 [ ] Buy groceries
#2 [ ] Walk the dog
#3 [X] Call mom

3 tasks total
```

**Usage**: `list`

### Update a Task

Modifies an existing task's title and/or description.

```bash
$ update 1 "Buy groceries" "Get milk, eggs, bread, and butter"
Task #1 updated

$ update 2 --description "Evening walk"
Task #2 description updated
```

**Usage**: `update TASK_ID ["new title"] ["new description"]`

### Delete a Task

Removes a task permanently from the list.

```bash
$ delete 1
Task #1 deleted
```

**Usage**: `delete TASK_ID`

### Mark Complete

Marks a task as finished.

```bash
$ complete 2
Task #2 marked complete
```

**Usage**: `complete TASK_ID`

### Mark Incomplete

Marks a completed task as unfinished.

```bash
$ incomplete 2
Task #2 marked incomplete
```

**Usage**: `incomplete TASK_ID`

### Exit the Application

```bash
$ exit
Goodbye!
```

## Error Handling

| Error | Cause | Message |
|-------|-------|---------|
| Invalid ID | Task ID doesn't exist | "Error: Task #X not found" |
| Empty title | Title is blank | "Error: Task title cannot be empty" |
| Invalid command | Unknown command | "Error: Unknown command 'X'" |

## Session Behavior

- All tasks persist only while the application is running
- Closing the application clears all data
- No file or database storage is used
