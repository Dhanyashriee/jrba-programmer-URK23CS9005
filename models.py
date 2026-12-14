
import math


class InvalidStatusError(Exception):
    """Raised when a parcel status transition is invalid."""


class Parcel:
    """Base class representing a delivery parcel."""

    VALID_STATUSES = [
        "BOOKED",
        "IN_TRANSIT",
        "OUT_FOR_DELIVERY",
        "DELIVERED",
        "RETURNED"
    ]

    def __init__(self, parcel_id, sender, destination, weight_kg):
        # AI-assisted (ChatGPT), checked by me.
        if not isinstance(parcel_id, str) or not (
            len(parcel_id) == 7
            and parcel_id.startswith("VPS")
            and parcel_id[3:].isdigit()
        ):
            raise ValueError("Invalid parcel ID")

        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender cannot be empty")

        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination cannot be empty")

        if (
            isinstance(weight_kg, bool)
            or not isinstance(weight_kg, (int, float))
            or not 0 < weight_kg <= 30
        ):
            raise ValueError("Weight must be greater than 0 and at most 30 kg")

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        """Return the parcel weight rounded up to whole kilograms."""
        return max(1, math.ceil(self.weight_kg))

    def charge(self):
        """Return the delivery charge."""
        raise NotImplementedError

    def advance_status(self, new_status):
        """Move the parcel to the next valid delivery status."""
        transitions = {
            "BOOKED": "IN_TRANSIT",
            "IN_TRANSIT": "OUT_FOR_DELIVERY",
            "OUT_FOR_DELIVERY": "DELIVERED"
        }

        if transitions.get(self.status) != new_status:
            raise InvalidStatusError("Invalid status transition")

        self.status = new_status
        self.history.append(new_status)

    def mark_returned(self):
        """Mark an eligible parcel as returned."""
        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError("Parcel cannot be returned")

        self.status = "RETURNED"
        self.history.append("RETURNED")

    def to_dict(self):
        """Convert parcel details into a dictionary."""
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge()
        }

    def __repr__(self):
        return (
            f"Parcel({self.parcel_id}, {self.destination}, "
            f"{self.weight_kg} kg, {self.status})"
        )


class StandardParcel(Parcel):
    """Standard delivery parcel."""

    service = "standard"

    def charge(self):
        """Calculate standard delivery charges."""
        return 40 + 20 * self.billable_kg()


class ExpressParcel(Parcel):
    """Express delivery parcel."""

    service = "express"

    def charge(self):
        """Calculate express delivery charges."""
        return 60 + 30 * self.billable_kg()


class FragileParcel(StandardParcel):
    """Fragile parcel with an additional handling charge."""

    service = "fragile"

    def charge(self):
        """Calculate standard charge plus fragile handling."""
        return super().charge() + 25


def make_parcel(parcel_id, sender, destination, weight_kg, service):
    """Create a parcel based on its delivery service."""
    services = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel
    }

    service_name = service.strip().lower() if isinstance(service, str) else ""
    if service_name not in services:
        raise ValueError(f"Unknown service: {service}")

    return services[service_name](
        parcel_id, sender, destination, weight_kg
    )


class Hub:
    """Manage parcels stored at a delivery hub."""

    def __init__(self, name):
        self.name = name
        self.parcels = {}

    def add(self, parcel):
        """Add a parcel to the hub."""
        if parcel.parcel_id in self.parcels:
            raise ValueError(f"Duplicate parcel: {parcel.parcel_id}")

        self.parcels[parcel.parcel_id] = parcel

    def find(self, parcel_id):
        """Find a parcel using its ID."""
        return self.parcels.get(parcel_id)

    def parcels_for(self, destination):
        """Return parcels for a given destination."""
        return [
            parcel for parcel in self.parcels.values()
            if parcel.destination == destination
        ]

    def count_by_status(self):
        """Count parcels grouped by their current status."""
        counts = {}

        for parcel in self.parcels.values():
            counts[parcel.status] = counts.get(parcel.status, 0) + 1

        return counts

    def total_revenue(self):
        """Calculate revenue excluding returned parcels."""
        return sum(
            parcel.charge()
            for parcel in self.parcels.values()
            if parcel.status != "RETURNED"
        )

    def __len__(self):
        return len(self.parcels)

    def __iter__(self):
        return iter(self.parcels.values())
