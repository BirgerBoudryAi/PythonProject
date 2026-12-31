# Padel Manager

## Beschrijving
Padel Manager is een Python-applicatie waarmee een groep vrienden hun padelwedstrijden kan beheren.

De applicatie laat toe om spelers toe te voegen, wedstrijden te registreren en een individueel klassement bij te houden.

## Functionaliteiten
- Spelers toevoegen en bekijken.
- Padelniveau per speler registreren.
- Dubbelwedstrijden registreren met twee teams van twee spelers.
- Wedstrijdresultaten opslaan.
- Automatisch klassement berekenen.
- Klassement exporteren naar CSV.

## Puntensysteem
- Gewonnen wedstrijd: 3 punten.
- Verloren wedstrijd: 0 punten.

Het klassement wordt gesorteerd op basis van punten, aantal overwinningen en daarna de naam van de speler.

## Gebruikte technologieën
- Python
- SQLite
- CSV
- Pytest

## Installatie
Installeer de benodigde pakketten:

```bash
python -m pip install -r requirements.txt