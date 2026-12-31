"""
Created on Thu Dec 25 15:53:13 2026

@author: Birger
"""

from padel_manager.models import Player


SCHEMA = """
CREATE TABLE IF NOT EXISTS players (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    level TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS matches (
    id INTEGER PRIMARY KEY,
    match_date TEXT NOT NULL,
    winning_team INTEGER CHECK (winning_team IN (1, 2))
);

CREATE TABLE IF NOT EXISTS match_players (
    id INTEGER PRIMARY KEY,
    match_id INTEGER NOT NULL,
    player_id INTEGER NOT NULL,
    team INTEGER NOT NULL CHECK (team IN (1, 2)),
    FOREIGN KEY (match_id) REFERENCES matches(id),
    FOREIGN KEY (player_id) REFERENCES players(id),
    UNIQUE (match_id, player_id)
);
"""


class PlayerNotFoundError(Exception):
    """Raised when a player does not exist."""


class MatchNotFoundError(Exception):
    """Raised when a match does not exist."""


class Database:

    def __init__(self, connection):
        self._connection = connection
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.executescript(SCHEMA)

        # Add winning_team to older databases if necessary.
        columns = self._connection.execute(
            "PRAGMA table_info(matches)"
        ).fetchall()

        column_names = [column[1] for column in columns]

        if "winning_team" not in column_names:
            self._connection.execute(
                """
                ALTER TABLE matches
                ADD COLUMN winning_team INTEGER
                CHECK (winning_team IN (1, 2))
                """
            )

    def add_player(self, player):
        """Add a player to the database."""

        with self._connection:
            cursor = self._connection.execute(
                """
                INSERT INTO players (name, level)
                VALUES (?, ?)
                """,
                (player.name, player.level)
            )

        player.id = cursor.lastrowid
        return player

    def get_player(self, player_id):
        """Get a player by ID."""

        cursor = self._connection.execute(
            """
            SELECT id, name, level
            FROM players
            WHERE id = ?
            """,
            (player_id,)
        )

        row = cursor.fetchone()

        if row is None:
            raise PlayerNotFoundError(
                f"Speler met ID {player_id} bestaat niet."
            )

        return Player(
            name=row[1],
            level=row[2],
            id=row[0]
        )

    def get_all_players(self):
        """Get all registered players."""

        cursor = self._connection.execute(
            """
            SELECT id, name, level
            FROM players
            ORDER BY name
            """
        )

        rows = cursor.fetchall()

        return [
            Player(name=row[1], level=row[2], id=row[0])
            for row in rows
        ]

    def add_match(self, match_date):
        """Add a match to the database."""

        with self._connection:
            cursor = self._connection.execute(
                """
                INSERT INTO matches (match_date)
                VALUES (?)
                """,
                (match_date,)
            )

        return cursor.lastrowid

    def add_player_to_match(self, match_id, player_id, team):
        """Add a player to a match and assign a team."""

        if team not in (1, 2):
            raise ValueError("Een team moet 1 of 2 zijn.")

        match = self._connection.execute(
            "SELECT id FROM matches WHERE id = ?",
            (match_id,)
        ).fetchone()

        if match is None:
            raise MatchNotFoundError(
                f"Wedstrijd met ID {match_id} bestaat niet."
            )

        player = self._connection.execute(
            "SELECT id FROM players WHERE id = ?",
            (player_id,)
        ).fetchone()

        if player is None:
            raise PlayerNotFoundError(
                f"Speler met ID {player_id} bestaat niet."
            )

        team_count = self._connection.execute(
            """
            SELECT COUNT(*)
            FROM match_players
            WHERE match_id = ? AND team = ?
            """,
            (match_id, team)
        ).fetchone()[0]

        total_count = self._connection.execute(
            """
            SELECT COUNT(*)
            FROM match_players
            WHERE match_id = ?
            """,
            (match_id,)
        ).fetchone()[0]

        if team_count >= 2:
            raise ValueError("Dit team heeft al twee spelers.")

        if total_count >= 4:
            raise ValueError("Deze wedstrijd heeft al vier spelers.")

        with self._connection:
            cursor = self._connection.execute(
                """
                INSERT INTO match_players (match_id, player_id, team)
                VALUES (?, ?, ?)
                """,
                (match_id, player_id, team)
            )

        return cursor.lastrowid

    def get_match_players(self, match_id):
        """Get all players and their teams for a match."""

        match = self._connection.execute(
            "SELECT id FROM matches WHERE id = ?",
            (match_id,)
        ).fetchone()

        if match is None:
            raise MatchNotFoundError(
                f"Wedstrijd met ID {match_id} bestaat niet."
            )

        cursor = self._connection.execute(
            """
            SELECT players.id, players.name, players.level,
                   match_players.team
            FROM match_players
            JOIN players ON players.id = match_players.player_id
            WHERE match_players.match_id = ?
            ORDER BY match_players.team, players.name
            """,
            (match_id,)
        )

        return cursor.fetchall()

    def set_winner(self, match_id, winning_team):
        """Set the winning team of a match."""

        if winning_team not in (1, 2):
            raise ValueError("Het winnende team moet 1 of 2 zijn.")

        match = self._connection.execute(
            "SELECT id FROM matches WHERE id = ?",
            (match_id,)
        ).fetchone()

        if match is None:
            raise MatchNotFoundError(
                f"Wedstrijd met ID {match_id} bestaat niet."
            )

        with self._connection:
            self._connection.execute(
                """
                UPDATE matches
                SET winning_team = ?
                WHERE id = ?
                """,
                (winning_team, match_id)
            )

    def get_ranking(self):
        """Get the ranking of all players."""

        cursor = self._connection.execute(
            """
            SELECT
                players.id,
                players.name,
                players.level,
                COALESCE(SUM(
                    CASE
                        WHEN matches.winning_team = match_players.team
                        THEN 3 ELSE 0
                    END
                ), 0) AS points,
                COALESCE(SUM(
                    CASE
                        WHEN matches.winning_team = match_players.team
                        THEN 1 ELSE 0
                    END
                ), 0) AS wins,
                COALESCE(SUM(
                    CASE
                        WHEN matches.winning_team IS NOT NULL
                         AND matches.winning_team != match_players.team
                        THEN 1 ELSE 0
                    END
                ), 0) AS losses
            FROM players
            LEFT JOIN match_players
                ON players.id = match_players.player_id
            LEFT JOIN matches
                ON match_players.match_id = matches.id
            GROUP BY players.id
            ORDER BY points DESC, wins DESC, players.name ASC
            """
        )

        return cursor.fetchall()
