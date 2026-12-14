import argparse
import csv
import json
import sys
from pathlib import Path

from models import Hub, make_parcel
from algorithms import build_graph, shortest_route


# AI-assisted (ChatGPT), checked by me
def load_bookings(path):
    """Load valid bookings and record rejected rows."""
    hub = Hub("Tiruchirappalli")
    rejected = []

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)

        for line_number, row in enumerate(reader, start=2):
            row = [value.strip() for value in row]

            if not row or not any(row):
                continue

            try:
                if len(row) != 5:
                    raise ValueError("Expected 5 values")

                parcel_id, sender, destination, weight, service = row

                parcel = make_parcel(
                    parcel_id,
                    sender,
                    destination,
                    float(weight),
                    service
                )

                hub.add(parcel)

            except ValueError as error:
                rejected.append({
                    "line": line_number,
                    "reason": str(error)
                })

    return hub, rejected


# AI-assisted (ChatGPT), checked by me
def summary(path):
    hub, rejected = load_bookings(path)

    counts = {
        "express": 0,
        "fragile": 0,
        "standard": 0
    }

    for parcel in hub:
        counts[parcel.service] += 1

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")

    services = ", ".join(
        f"{name}={counts[name]}" for name in sorted(counts)
    )

    print(f"By service: {services}")

# AI-assisted (ChatGPT), checked by me
def export_bookings(path, output):
    hub, rejected = load_bookings(path)

    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub]
    }

    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"Wrote {output} ({len(hub)} parcels)")

# AI-assisted (ChatGPT), checked by me
def route(start, end, roads):
    rows = []

    with open(roads, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            rows.append((
                row["from"].strip(),
                row["to"].strip(),
                int(row["km"])
            ))

    graph = build_graph(rows)
    distance, towns = shortest_route(graph, start, end)

    if distance is None:
        print(f"No route from {start} to {end}")
    else:
        print(f"{' -> '.join(towns)} ({distance} km)")


# AI-assisted (ChatGPT), checked by me
def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Vaigai Parcel Service"
    )

    commands = parser.add_subparsers(
        dest="command", required=True
    )

    summary_parser = commands.add_parser("summary")
    summary_parser.add_argument("bookings")

    export_parser = commands.add_parser("export")
    export_parser.add_argument("bookings")
    export_parser.add_argument("output")

    route_parser = commands.add_parser("route")
    route_parser.add_argument("start")
    route_parser.add_argument("end")
    route_parser.add_argument(
        "--roads", default="data/roads.csv"
    )

    args = parser.parse_args(argv)

    try:
        if args.command == "summary":
            summary(args.bookings)

        elif args.command == "export":
            export_bookings(args.bookings, args.output)

        elif args.command == "route":
            route(args.start, args.end, args.roads)

        return 0

    except FileNotFoundError as error:
        print(
            f"Error: file not found: {error.filename}",
            file=sys.stderr
        )
        return 1

    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())


