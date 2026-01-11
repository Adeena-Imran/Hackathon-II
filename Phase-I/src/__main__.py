"""Entry point for running the todo app with 'python -m src'."""
import sys
from pathlib import Path

# Add parent directory to path for imports
src_dir = Path(__file__).parent
sys.path.insert(0, str(src_dir.parent))

from cli.app import main

if __name__ == "__main__":
    sys.exit(main())
