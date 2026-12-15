# Dugout Global Seat Tracker

Free-first, read-only cinema advance-booking research and collection project. This repository is separate from all UK tracker repositories.

## Current verified scope

| Country | Operator | Capability | Status |
|---|---|---|---|
| Australia | Event, HOYTS, Reading, Village | Live seat-map adapters exist in an independent MIT-licensed project | Reference verified; integration pending |
| Canada | Cineplex | Public read-only seat-layout and seat-availability endpoints documented by independent projects | Endpoint lead verified; local adapter scaffold implemented; live test pending |
| USA | AMC | Official reserved-seating APIs exist but require approval/contract | Restricted; no collector |
| USA | Fandango, Regal | Paid-provider seat-map coverage documented | Not a free collector |
| UK/Ireland | Existing project repositories | Existing UK work remains separate | Not imported or modified |
| NZ, NL, BE, LU, FR, DE, PL | Various | Showtime sources do not establish seat-level access | Research required |

**Important:** A technical endpoint or third-party implementation is not permission for unrestricted collection. Review operator terms and access restrictions before running collectors. This project is read-only: it does not sign in, reserve, hold, purchase, or modify seats.

## Data integrity rules

- Preserve `AVAILABLE`, `SOLD`, `RESERVED`, `BLOCKED`, `HOUSE`, and `UNKNOWN` separately.
- Never infer a sale from a seat disappearing from a later map.
- Store source, observed-at timestamp, operator, cinema, showtime and raw-source reference.
- Report seat counts as observed. Report gross as estimated unless an authorised transaction feed confirms actual paid amounts.
- Seat maps do not reveal membership discounts, vouchers, taxes, booking fees, refunds or final transaction amounts.

## Repository layout

- `core/`: shared seat model and normalisation.
- `adapters/canada/`: read-only Cineplex seat-layout/availability client; requires known theatre and showtime IDs.
- `adapters/australia/`: integration contract and verification notes for the four existing chain adapters.
- `docs/COUNTRY_VERIFICATION.md`: evidence and limitations.
- `tests/`: offline tests; no live operator calls in CI.

## Quick start

Python 3.11+; standard library only.

```bash
python -m unittest discover -s tests -v
```

Canada adapter example:

```python
from adapters.canada.cineplex import CineplexSeatClient

client = CineplexSeatClient()
raw = client.get_seat_map(theatre_id="7130", showtime_id="441689")
print(raw)
```

The example IDs are illustrative historical IDs from a public test fixture, not guaranteed to remain active. Use a currently listed showtime and keep request volume low. The client fetches the seat-layout and seat-availability legs only; it does not discover movies/showtimes or prices.

## Access policy

Use low request rates, cache stable layout data, do not bypass access controls, and stop on 401/403/429 or a terms restriction. Do not commit API keys, cookies, tokens, personal data or booking details.