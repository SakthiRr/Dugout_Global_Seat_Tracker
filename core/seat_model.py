"""Shared, conservative seat-state model. No sale inference from availability deltas."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Any


class SeatStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    SOLD = "SOLD"
    RESERVED = "RESERVED"
    BLOCKED = "BLOCKED"
    HOUSE = "HOUSE"
    UNKNOWN = "UNKNOWN"


_ALIASES = {
    "AVAILABLE": SeatStatus.AVAILABLE,
    "AVAIL": SeatStatus.AVAILABLE,
    "OPEN": SeatStatus.AVAILABLE,
    "CANRESERVE": SeatStatus.AVAILABLE,
    "CAN_RESERVE": SeatStatus.AVAILABLE,
    "SOLD": SeatStatus.SOLD,
    "UNAVAILABLE": SeatStatus.UNKNOWN,
    "TAKEN": SeatStatus.UNKNOWN,
    "RESERVED": SeatStatus.RESERVED,
    "HELD": SeatStatus.RESERVED,
    "HOLD": SeatStatus.RESERVED,
    "BLOCKED": SeatStatus.BLOCKED,
    "BROKEN": SeatStatus.BLOCKED,
    "OUTOFUSE": SeatStatus.BLOCKED,
    "OUT_OF_USE": SeatStatus.BLOCKED,
    "HOUSE": SeatStatus.HOUSE,
    "HOUSESEAT": SeatStatus.HOUSE,
}


def normalise_status(value: Any) -> SeatStatus:
    """Map only explicit source states; unknown values remain UNKNOWN."""
    if value is None:
        return SeatStatus.UNKNOWN
    key = "".join(ch for ch in str(value).upper() if ch.isalnum() or ch == "_")
    return _ALIASES.get(key, SeatStatus.UNKNOWN)


@dataclass(frozen=True)
class SeatObservation:
    seat_id: str
    row: str | None
    number: str | None
    status: SeatStatus
    source_status: str | None = None
    price: float | None = None
    currency: str | None = None

    def to_dict(self) -> dict[str, Any]:
        result = asdict(self)
        result["status"] = self.status.value
        return result


@dataclass(frozen=True)
class SeatMapSnapshot:
    country: str
    operator: str
    cinema_id: str
    showtime_id: str
    observed_at: str
    seats: tuple[SeatObservation, ...]
    source: str
    gross_basis: str = "NOT_AVAILABLE_FROM_SEAT_MAP"

    @classmethod
    def create(cls, *, country: str, operator: str, cinema_id: str,
               showtime_id: str, seats: list[SeatObservation],
               source: str) -> "SeatMapSnapshot":
        return cls(
            country=country,
            operator=operator,
            cinema_id=cinema_id,
            showtime_id=showtime_id,
            observed_at=datetime.now(timezone.utc).isoformat(),
            seats=tuple(seats),
            source=source,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "country": self.country,
            "operator": self.operator,
            "cinema_id": self.cinema_id,
            "showtime_id": self.showtime_id,
            "observed_at": self.observed_at,
            "source": self.source,
            "gross_basis": self.gross_basis,
            "seats": [seat.to_dict() for seat in self.seats],
            "counts": {
                status.value.lower(): sum(s.status == status for s in self.seats)
                for status in SeatStatus
            },
        }
