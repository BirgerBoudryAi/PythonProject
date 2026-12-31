# Padel Manager

## Beschrijving
Padel Manager is een Python-applicatie waarmee een groep vrienden hun padelwedstrijden kan beheren. Spelers kunnen worden toegevoegd, dubbelwedstrijden (2 tegen 2) kunnen worden geregistreerd en er wordt automatisch een individueel klassement bijgehouden.

## Functionaliteiten
- Spelers toevoegen en bekijken.
- Dubbelwedstrijden registreren (2 tegen 2).
- Het winnende team registreren.
- Automatisch een individueel klassement berekenen.
- Het klassement exporteren naar een CSV-bestand.

## Installatie
1. Download of clone de repository.
2. Maak een virtuele omgeving aan met `python -m venv .venv`.
3. Activeer de virtuele omgeving met `.\.venv\Scripts\Activate.ps1`.
4. Installeer de nodige pakketten met `python -m pip install -r requirements.txt`.
5. Maak een kopie van `settings.example.json` en noem deze `settings.json`.

## Configuratie
De naam van het databasebestand wordt ingesteld in `settings.json`.

Voorbeeld:
`{"database_file": "padel_manager.db"}`

De SQLite-database wordt automatisch aangemaakt in de projectmap wanneer de applicatie voor de eerste keer wordt gestart.

## Applicatie starten
Voer vanuit de projectmap het volgende commando uit:

`python main.py`

## Tests uitvoeren
Om de automatische testen uit te voeren, gebruik je:

`python -m pytest`

## Gebruikte technologieën
- Python
- SQLite
- Pytest
- CSV
- Git en GitHub