
"""
Created on Thu Dec 26 13:11:56 2026

@author: Birger
"""

import csv
from pathlib import Path

from padel_manager.models import Player


def show_players(database):
    """Display all registered players."""

    players = database.get_all_players()

    print("\n--- SPELERS ---")

    if not players:
        print("Er zijn nog geen spelers geregistreerd.")
        return

    for player in players:
        print(
            f"ID: {player.id} | "
            f"{player.name} | "
            f"{player.level}"
        )


def add_player(database):
    """Register a new player."""

    print("\n--- SPELER TOEVOEGEN ---")

    name = input("Naam: ").strip()
    level = input("Padelniveau (P100, P400, P1000, ...): ").strip().upper()

    try:
        player = Player(name, level)
        database.add_player(player)
        print(f"{player.name} werd succesvol toegevoegd!")

    except ValueError as error:
        print("Fout:", error)


def register_match(database):
    """Register a doubles match."""

    print("\n--- WEDSTRIJD REGISTREREN ---")

    players = database.get_all_players()

    if len(players) < 4:
        print("Je hebt minstens vier spelers nodig.")
        return

    show_players(database)

    try:
        match_date = input("\nDatum (YYYY-MM-DD): ").strip()

        selected_ids = []

        for number in range(1, 5):
            player_id = int(input(f"ID van speler {number}: "))

            if player_id in selected_ids:
                print("Je kunt een speler niet twee keer kiezen.")
                return

            if not any(p.id == player_id for p in players):
                print("Deze speler bestaat niet.")
                return

            selected_ids.append(player_id)

        print("\nTeam 1: speler 1 en speler 2")
        print("Team 2: speler 3 en speler 4")

        winning_team = int(
            input("Welk team heeft gewonnen? (1 of 2): ")
        )

        if winning_team not in (1, 2):
            print("Kies team 1 of team 2.")
            return

        match_id = database.add_match(match_date)

        for player_id in selected_ids[:2]:
            database.add_player_to_match(match_id, player_id, 1)

        for player_id in selected_ids[2:]:
            database.add_player_to_match(match_id, player_id, 2)

        database.set_winner(match_id, winning_team)

        print("\nWedstrijd succesvol geregistreerd!")

    except ValueError as error:
        print("Ongeldige invoer:", error)


def show_ranking(database):
    """Display the ranking."""

    ranking = database.get_ranking()

    print("\n--- KLASSEMENT PADEL MANAGER ---")

    if not ranking:
        print("Er zijn nog geen spelers.")
        return

    for position, player in enumerate(ranking, start=1):
        print(
            f"{position}. {player[1]} ({player[2]}) - "
            f"{player[3]} punten - "
            f"{player[4]} gewonnen - "
            f"{player[5]} verloren"
        )


def export_ranking(database):
    """Export the ranking to a CSV file."""

    ranking = database.get_ranking()

    file_path = Path(__file__).resolve().parent.parent / "klassement.csv"

    try:
        with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file, delimiter=";")

            writer.writerow([
                "Positie",
                "Naam",
                "Niveau",
                "Punten",
                "Gewonnen",
                "Verloren"
            ])

            for position, player in enumerate(ranking, start=1):
                writer.writerow([
                    position,
                    player[1],
                    player[2],
                    player[3],
                    player[4],
                    player[5]
                ])

        print(f"\nKlassement succesvol geëxporteerd naar: {file_path}")

    except OSError as error:
        print("Fout bij het exporteren:", error)


def run(database):
    """Start the main menu."""

    while True:
        print("\n==============================")
        print("       PADEL MANAGER")
        print("==============================")
        print("1. Spelers bekijken")
        print("2. Speler toevoegen")
        print("3. Wedstrijd registreren")
        print("4. Klassement bekijken")
        print("5. Klassement exporteren naar CSV")
        print("6. Afsluiten")

        choice = input("\nKies een optie: ").strip()

        if choice == "1":
            show_players(database)

        elif choice == "2":
            add_player(database)

        elif choice == "3":
            register_match(database)

        elif choice == "4":
            show_ranking(database)

        elif choice == "5":
            export_ranking(database)

        elif choice == "6":
            print("Bedankt voor het spelen!")
            break

        else:
            print("Ongeldige keuze. Probeer opnieuw.")
