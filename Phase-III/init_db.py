#!/usr/bin/env python3
"""
Script to initialize the database for Phase-III AI Todo Chatbot.
"""

from src.database import init_db

def main():
    print("Initializing database...")
    init_db()
    print("Database initialized successfully!")
    print("Tables created:")
    # Import models to trigger table creation
    from src.models.conversation import Conversation
    from src.models.message import Message
    from src.models.task import Task
    print("- Conversations table")
    print("- Messages table")
    print("- Tasks table")
    print("\nDatabase setup complete!")

if __name__ == "__main__":
    main()