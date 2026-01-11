#!/usr/bin/env python
"""Automated test suite for the todo application."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from cli.app import TodoApp


def capture_output(app, args):
    """Capture command output."""
    import io
    from contextlib import redirect_stdout

    f = io.StringIO()
    with redirect_stdout(f):
        app.run(args)
    return f.getvalue()


def test_add_command():
    """Test adding tasks."""
    app = TodoApp()

    # Test basic add
    result = app.run(["add", "Buy groceries"])
    assert "Task added: #1 Buy groceries" in result or result == "0"

    # Test add with description
    result = app.run(["add", "Walk dog", "-d", "Morning exercise"])
    assert "Task added: #2 Walk dog" in result or result == "0"

    print("  [PASS] Add command tests")


def test_list_command():
    """Test listing tasks."""
    app = TodoApp()
    app.run(["add", "Task 1"])
    app.run(["add", "Task 2"])

    output = capture_output(app, ["list"])
    assert "#1" in output
    assert "#2" in output
    assert "Task 1" in output

    print("  [PASS] List command tests")


def test_complete_command():
    """Test marking tasks complete."""
    app = TodoApp()
    app.run(["add", "Task to complete"])

    result = app.run(["complete", "1"])
    assert "marked complete" in result or result == "0"

    output = capture_output(app, ["list"])
    assert "[X]" in output

    print("  [PASS] Complete command tests")


def test_incomplete_command():
    """Test marking tasks incomplete."""
    app = TodoApp()
    app.run(["add", "Task"])
    app.run(["complete", "1"])

    result = app.run(["incomplete", "1"])
    assert "marked incomplete" in result or result == "0"

    output = capture_output(app, ["list"])
    assert "[ ]" in output

    print("  [PASS] Incomplete command tests")


def test_update_command():
    """Test updating tasks."""
    app = TodoApp()
    app.run(["add", "Original title"])

    result = app.run(["update", "1", "New title"])
    assert "updated" in result or result == "0"

    result = app.run(["update", "1", "-d", "New description"])
    assert "updated" in result or result == "0"

    print("  [PASS] Update command tests")


def test_delete_command():
    """Test deleting tasks."""
    app = TodoApp()
    app.run(["add", "Task to delete"])

    result = app.run(["delete", "1"])
    assert "deleted" in result or result == "0"

    output = capture_output(app, ["list"])
    assert "No tasks" in output

    print("  [PASS] Delete command tests")


def test_error_handling():
    """Test error cases."""
    app = TodoApp()

    # Invalid ID
    result = app.run(["update", "999", "Title"])
    assert "not found" in result

    result = app.run(["delete", "999"])
    assert "not found" in result

    result = app.run(["complete", "999"])
    assert "not found" in result

    # Empty title
    result = app.run(["add", ""])
    assert "empty" in result

    print("  [PASS] Error handling tests")


def run_all_tests():
    """Run all tests."""
    print("\nRunning Todo App Test Suite\n")

    tests = [
        test_add_command,
        test_list_command,
        test_complete_command,
        test_incomplete_command,
        test_update_command,
        test_delete_command,
        test_error_handling,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"  [FAIL] {test.__name__}: {e}")
            failed += 1
        except Exception as e:
            print(f"  [ERROR] {test.__name__}: {e}")
            failed += 1

    print(f"\n{'='*40}")
    print(f"Tests passed: {passed}/{len(tests)}")
    print(f"Tests failed: {failed}/{len(tests)}")

    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
