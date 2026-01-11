"""Interactive menu interface for the TODO application."""
import sys
from pathlib import Path

# Ensure src is in path for imports
src_dir = Path(__file__).parent.parent
if str(src_dir) not in sys.path:
    sys.path.insert(0, str(src_dir))

from services.task_service import TaskService


class TodoApp:
    """Interactive TODO application with menu-driven interface."""

    def __init__(self) -> None:
        """Initialize the application with a task service."""
        self.service = TaskService()

    def clear_screen(self) -> None:
        """Clear the console screen."""
        print("\n" * 2)

    def print_header(self) -> None:
        """Print the application header."""
        print("=" * 50)
        print("     Welcome to TODO Python Console App")
        print("=" * 50)

    def print_menu(self) -> None:
        """Print the main menu."""
        print("\n+------------------------------------+")
        print("|           TODO  MENU               |")
        print("+------------------------------------+")
        print("|  1.  Add Item                      |")
        print("|  2.  Delete Item                   |")
        print("|  3.  Update Item                   |")
        print("|  4.  View Items                    |")
        print("|  5.  Mark Complete                 |")
        print("|  6.  Mark Incomplete               |")
        print("|  7.  Exit                          |")
        print("+------------------------------------+")

    def get_choice(self) -> str:
        """Get user menu choice."""
        return input("\nEnter your choice (1-7): ").strip()

    def add_item(self) -> None:
        """Add a new item."""
        print("\n--- Add New Item ---")
        name = input("Enter item name: ").strip()
        if not name:
            print("Error: Item name cannot be empty.")
            return

        description = input("Enter item description (optional): ").strip()

        task = self.service.add_task(name, description)
        print(f"\nItem added successfully!")
        print(f"  ID: {task.id}")
        print(f"  Name: {task.title}")
        print(f"  Description: {task.description}")

    def delete_item(self) -> None:
        """Delete an item by ID."""
        print("\n--- Delete Item ---")

        if self.service.task_count() == 0:
            print("No items to delete.")
            return

        self.view_items()

        try:
            item_id = int(input("\nEnter item ID to delete: "))
        except ValueError:
            print("Error: Invalid ID. Please enter a number.")
            return

        task = self.service.get_task(item_id)
        if task is None:
            print(f"Error: Item with ID {item_id} not found.")
            return

        self.service.delete_task(item_id)
        print(f"\nItem #{item_id} deleted successfully.")

    def update_item(self) -> None:
        """Update an existing item."""
        print("\n--- Update Item ---")

        if self.service.task_count() == 0:
            print("No items to update.")
            return

        self.view_items()

        try:
            item_id = int(input("\nEnter item ID to update: "))
        except ValueError:
            print("Error: Invalid ID. Please enter a number.")
            return

        task = self.service.get_task(item_id)
        if task is None:
            print(f"Error: Item with ID {item_id} not found.")
            return

        print(f"\nCurrent values:")
        print(f"  Name: {task.title}")
        print(f"  Description: {task.description}")

        new_name = input("\nEnter new name (leave blank to keep current): ").strip()
        new_desc = input("Enter new description (leave blank to keep current): ").strip()

        # Use current values if not provided
        name = new_name if new_name else task.title
        description = new_desc if new_desc else task.description

        updated = self.service.update_task(item_id, name, description)
        if updated:
            print(f"\nItem #{item_id} updated successfully!")
        else:
            print("Error: Failed to update item.")

    def view_items(self) -> None:
        """View all items."""
        print("\n--- View All Items ---")

        tasks = self.service.list_tasks()

        if not tasks:
            print("No items yet. Add one using option 1.")
            return

        print("\n+-----+----------------+--------------------+----------+")
        print("| ID  | Name           | Description        | Status   |")
        print("+-----+----------------+--------------------+----------+")

        for task in tasks:
            status = "Complete  " if task.completed else "Incomplete"
            title = (task.title[:14] + "..") if len(task.title) > 16 else task.title
            desc = (task.description[:18] + "..") if len(task.description) > 20 else task.description
            print(f"| {task.id:4} | {title:<14} | {desc:<18} | {status} |")

        print("+-----+----------------+--------------------+----------+")

        # Summary
        total = len(tasks)
        completed = sum(1 for t in tasks if t.completed)
        incomplete = total - completed
        print(f"\nSummary: {total} item(s) total | {incomplete} incomplete | {completed} complete")

    def mark_complete(self) -> None:
        """Mark an item as complete."""
        print("\n--- Mark Item Complete ---")

        if self.service.task_count() == 0:
            print("No items available.")
            return

        self.view_items()

        try:
            item_id = int(input("\nEnter item ID to mark complete: "))
        except ValueError:
            print("Error: Invalid ID. Please enter a number.")
            return

        task = self.service.get_task(item_id)
        if task is None:
            print(f"Error: Item with ID {item_id} not found.")
            return

        if task.completed:
            print(f"Item #{item_id} is already complete.")
            return

        self.service.complete_task(item_id)
        print(f"\nItem #{item_id} marked as complete!")

    def mark_incomplete(self) -> None:
        """Mark an item as incomplete."""
        print("\n--- Mark Item Incomplete ---")

        if self.service.task_count() == 0:
            print("No items available.")
            return

        self.view_items()

        try:
            item_id = int(input("\nEnter item ID to mark incomplete: "))
        except ValueError:
            print("Error: Invalid ID. Please enter a number.")
            return

        task = self.service.get_task(item_id)
        if task is None:
            print(f"Error: Item with ID {item_id} not found.")
            return

        if not task.completed:
            print(f"Item #{item_id} is already incomplete.")
            return

        self.service.incomplete_task(item_id)
        print(f"\nItem #{item_id} marked as incomplete!")

    def run(self) -> None:
        """Run the interactive application."""
        self.clear_screen()
        self.print_header()

        while True:
            self.print_menu()
            choice = self.get_choice()

            if choice == "1":
                self.add_item()
            elif choice == "2":
                self.delete_item()
            elif choice == "3":
                self.update_item()
            elif choice == "4":
                self.view_items()
            elif choice == "5":
                self.mark_complete()
            elif choice == "6":
                self.mark_incomplete()
            elif choice == "7":
                print("\n" + "=" * 50)
                print("     Thank you for using TODO App!")
                print("     Goodbye!")
                print("=" * 50 + "\n")
                break
            else:
                print("\nInvalid choice. Please enter a number 1-7.")

            input("\nPress Enter to continue...")
            self.clear_screen()


def main() -> None:
    """Entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
