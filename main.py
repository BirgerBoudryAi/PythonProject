"""
Created on Thu Dec 25 14:05:07 2026

@author: Birger
"""

import sqlite3
import json
from pathlib import Path

from padel_manager.database import Database
from padel_manager.cli import run


HERE = Path(__file__).parent


def main():
    """Start Padel Manager."""

    settings_path = HERE / "settings.json"

    with open(settings_path, "r", encoding="utf-8") as file:
        settings = json.load(file)

    database_path = HERE / settings["database_file"]

    connection = sqlite3.connect(database_path)
    database = Database(connection)

    try:
        run(database)
    finally:
        connection.close()


if __name__ == "__main__":
    main()