# jrba-programmer-URK23CS9005

## Vaigai Parcel Service (VPS)

A Python command-line tool for validating parcel bookings, calculating delivery
charges, exporting booking reports, and finding routes between towns.

## Setup

Use Python 3.12 or newer and install the test dependency:

```text
python -m pip install -r requirements.txt
```

Run commands from the project root:

```text
python vps.py summary data/bookings.csv
python vps.py export data/bookings.csv out/bookings.json
python vps.py route Tiruchirappalli Madurai
python -m pytest
```

## Commands

| Command | What it does | Exit codes |
|---|---|---|
| `python vps.py summary <bookings.csv>` | Prints valid and rejected booking counts, total charges, and counts by service. | `0` success; `1` when the file is missing. |
| `python vps.py export <bookings.csv> <output.json>` | Writes a JSON report containing valid parcels, rejected rows, and total charges. | `0` success; `1` when the input file is missing. |
| `python vps.py route <start> <end> [--roads <roads.csv>]` | Prints the shortest route, or reports when no route exists. | `0` route found or not found; `1` for a missing roads file or unknown town. |
