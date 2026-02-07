#!/usr/bin/env python3
"""
Startup script for Phase-III AI Todo Chatbot backend server.
This script initializes the database and starts the uvicorn server.
"""

import subprocess
import sys
import os
from src.database import init_db

def main():
    print("Initializing database...")
    init_db()
    print("Database initialized successfully!")

    print("Starting Phase-III backend server on port 8002...")

    # Start the uvicorn server
    cmd = [
        sys.executable, "-m", "uvicorn",
        "src.main:app",
        "--host", "0.0.0.0",
        "--port", "8002",
        "--reload"
    ]

    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error starting server: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nServer stopped by user.")
        sys.exit(0)

if __name__ == "__main__":
    main()