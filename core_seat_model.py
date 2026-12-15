"""Shared, conservative seat-state model. No sale inference from availability deltas."""
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Any

class SeatStatus(str, Enum):
    AVAILABLE="AVAILABLE"
    SOLD="SOLD"
    RESERVED="RESERVED"
    BLOCKED="BLOCKED"
    HOUSE="HOUSE"
    UNKNOWN="UNKNOWN"

_ALIASES={
    "AVAILABLE":SeatStatus.AVAILABLE,"AVAIL":SeatStatus.AVAILABLE,
    "OPEN":SeatStatus.AVAILABLE,"CANRESERVE":SeatStatus.AVAILABLE,
    "CAN_RESERVE":SeatStatus.AVAILABLE,"SOLD":SeatStatus.SOLD,
    "RESERVED":SeatStatus.RESERVED,"HELD":SeatStatus.RESERVED,"HOLD":SeatStatus.RESERVED,
    "BLOCKED":SeatStatus.BLOCKED,"BROKEN":SeatStatus.BLOCKED,
    "OUTOFUSE":SeatStatus.BLOCKED,"OUT_OF_USE":SeatStatus.BLOCKED,
    "HOUSE":SeatStatus.HOUSE,"HOUSESEAT":SeatStatus.HOUSE,
}
def normalise_status(value: Any) -> SeatStatus:
    """Map explicit source states only; unknown values remain UNKNOWN."""
    if value is None: return SeatStatus.UNKNOWN
    key="".join(ch for ch in str(value).upper() if ch.isalnum() or ch=="_")
    return _ALIASES.get(key,SeatStatus.UNKNOWN)

@dataclass(frozen=True)
class SeatObservation:
    seat_id:str
    row:str|None
    number:str|None
    status:SeatStatus
    source_status:str|None=None
    price:float|None=None
    currency:str|None=None
    def to_dict(self):
        data=asdict(self); data["status"]=self.status.value
        return data

@dataclass(frozen=True)
class SeatMapSnapshot:
    country:str
    operator:str
    cinema_id:str
    showtime_id:str
    observed_at:str
    seats:tuple[SeatObservation,...]
    source:str
    gross_basis:str="NOT_AVAILABLE_FROM_SEAT_MAP"
    @classmethod
    def create(cls,*,country,operator,cinema_id,showtime_id,seats,source):
        return cls(country,operator,cinema_id,showtime_id,
                   datetime.now(timezone.utc).isoformat(),tuple(seats),source)
    def to_dict(self):
        return {"country":self.country,"operator":self.operator,
          "cinema_id":self.cinema_id,"showtime_id":self.showtime_id,
          "observed_at":self.observed_at,"source":self.source,
          "gross_basis":self.gross_basis,
          "seats":[s.to_dict() for s in self.seats],
          "counts":{st.value.lower():sum(s.status==st for s in self.seats)
                    for st in SeatStatus}}
