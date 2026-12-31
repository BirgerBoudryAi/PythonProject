"""
Created on Thu Dec 25 14:15:26 2026

@author: Birger
"""

from dataclasses import dataclass


VALID_LEVELS = ["P100", "P200", "P300", "P400", "P500", "P700", "P1000"]


@dataclass
class Player:
    """A player in the Padel Manager."""

    name: str
    level: str
    id: int | None = None

    def __post_init__(self):
        """Check if the player's information is valid."""

        if not self.name.strip():
            raise ValueError("De naam mag niet leeg zijn.")

        if self.level not in VALID_LEVELS:
            raise ValueError("Ongeldig padelniveau.")
