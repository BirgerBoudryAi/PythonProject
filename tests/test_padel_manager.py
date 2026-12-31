# -*- coding: utf-8 -*-
"""
Created on Thu Dec 31 12:36:49 2026

@author: Birger
"""

import sqlite3
import pytest

from padel_manager.models import Player
from padel_manager.database import (
    Database,
    PlayerNotFoundError,
    MatchNotFoundError
)


@pytest.fixture
def database():
    """Create a temporary database for testing."""

    connection = sqlite3.connect(":memory:")
    db = Database(connection)

    yield db

    connection.close()


# TESTS FOR PLAYER


def test_create_valid_player():
    """Test if a valid player can be created."""

    player = Player("Birger", "P400")

    assert player.name == "Birger"
    assert player.level == "P400"


def test_player_with_empty_name():
    """Test if an empty name raises an error."""

    with pytest.raises(ValueError):
        Player("", "P400")


def test_player_with_invalid_level():
    """Test if an invalid level raises an error."""

    with pytest.raises(ValueError):
        Player("Birger", "P600")


# TESTS FOR DATABASE


def test_add_and_get_player(database):
    """Test if a player can be added and retrieved."""

    player = Player("Birger", "P400")

    database.add_player(player)

    result = database.get_player(player.id)

    assert result.name == "Birger"
    assert result.level == "P400"
    assert result.id == player.id


def test_get_player_that_does_not_exist(database):
    """Test if an error is raised for a missing player."""

    with pytest.raises(PlayerNotFoundError):
        database.get_player(999)


def test_register_match_and_ranking(database):
    """Test if match results are correctly added to the ranking."""

    birger = database.add_player(Player("Birger", "P400"))
    tijs = database.add_player(Player("Tijs", "P300"))
    liam = database.add_player(Player("Liam", "P200"))
    mauro = database.add_player(Player("Mauro", "P100"))

    match_id = database.add_match("2026-12-31")

    database.add_player_to_match(match_id, birger.id, 1)
    database.add_player_to_match(match_id, tijs.id, 1)
    database.add_player_to_match(match_id, liam.id, 2)
    database.add_player_to_match(match_id, mauro.id, 2)

    database.set_winner(match_id, 1)

    ranking = database.get_ranking()

    assert ranking[0][1] == "Birger"
    assert ranking[0][3] == 3
    assert ranking[0][4] == 1

    assert ranking[1][1] == "Tijs"
    assert ranking[1][3] == 3

    assert ranking[2][3] == 0
    assert ranking[2][5] == 1

    assert ranking[3][3] == 0
    assert ranking[3][5] == 1


def test_add_player_to_non_existing_match(database):
    """Test if an error is raised for a missing match."""

    player = database.add_player(Player("Birger", "P400"))

    with pytest.raises(MatchNotFoundError):
        database.add_player_to_match(999, player.id, 1)