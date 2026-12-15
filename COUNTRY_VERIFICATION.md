# Country-by-country seat-level verification

Research snapshot: 15 December 2026. This is a technical evidence register, not a legal opinion or a guarantee of uninterrupted access.

## Australia

**Event Cinemas, HOYTS, Reading Cinemas, Village — reference implementation verified.** The MIT-licensed `miloli-git/auscinema-seatfinder` project documents adapters for all four chains and a common `listCinemas`, `listSessions`, `getSeatMap` interface. This confirms a concrete implementation exists, but these adapters have not been tested or integrated here.

Reference: https://github.com/miloli-git/auscinema-seatfinder

## Canada

**Cineplex — seat-layout and seat-availability endpoint leads verified.** Independent projects document:
- `GET /prod/ticketing/api/v1/theatre/{theatreId}/showtime/{showtimeId}/seat-layout`
- `GET /prod/ticketing/api/v1/theatre/{theatreId}/showtime/{showtimeId}/seat-availability`

A capture project reports successful unauthenticated HTTP responses for both paths. Other Cineplex showtime-discovery APIs may require a key; do not confuse them with these ticketing seat-map paths. Seat-map pricing is not established.

References: https://github.com/yinbri/cineplex-mcp and https://github.com/yinbri/cineplex-mcp/blob/master/CAPTURE.md

A read-only client scaffold is included in `canada_cineplex.py`. It requires explicit IDs, does not discover showtimes, and returns raw payloads pending fixture validation. No live call has been run from this repository.

## USA

**AMC — restricted official API access.** Official reserved-seating APIs exist, but access to seating/ecommerce capabilities requires specific approval and contractual agreement. No collector is implemented.

**Fandango / Regal — paid-provider leads only.** No free independent collector is implemented.

## UK and Ireland

Existing UK work remains in separate repositories. Cineworld is not copied or modified here. Paid-provider documentation lists seat-map coverage for several UK operators and Cineworld/Vue in Ireland, but independent free access is not established here.

## New Zealand, Netherlands, Belgium, Luxembourg, France, Germany, Poland

Showtime discovery must not be treated as seat-level coverage. No reusable free seat-level implementation has yet been verified for these markets in this research pass.

## Data and gross limitations

Seat state and ticket transaction state are different things. Public seat maps may expose availability and sometimes displayed prices, but do not reliably reveal membership discounts, vouchers, paid amount, tax, booking fee, refunds or cancellations. Actual gross requires authorised operator transaction reporting. Until then, gross derived from seat counts and displayed prices must be labelled estimated.
