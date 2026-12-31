"""
Created on Thu Dec 25 14:05:07 2026

@author: Birger
"""

import sqlite3
from pathlib import Path

from padel_manager.database import Database
from padel_manager.cli import run


HERE = Path(__file__).parent


def main():
    """Start Padel Manager."""
    connection = sqlite3.connect(HERE / "padel_manager.db")
    database = Database(connection)

    try:
        run(database)
    finally:
        connection.close()


if __name__ == "__main__":
    main()