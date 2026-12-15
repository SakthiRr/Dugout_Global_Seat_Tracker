"""Read-only Cineplex seat-map fetcher; requires explicit current IDs.

Only requests seat-layout and seat-availability resources. It does not perform
showtime discovery, login, reservation, seat holds, checkout or purchase.
"""
import json
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE="https://apis.cineplex.com/prod/ticketing/api/v1"

class CineplexAccessError(RuntimeError): pass

class CineplexSeatClient:
    def __init__(self,timeout=20,min_interval_seconds=3.0):
        self.timeout=timeout
        self.min_interval_seconds=max(3.0,float(min_interval_seconds))
        self._last_request=0.0
    def _get_json(self,path):
        delay=self.min_interval_seconds-(time.monotonic()-self._last_request)
        if delay>0: time.sleep(delay)
        req=Request(BASE+path,headers={
          "Accept":"application/json",
          "User-Agent":"DugoutGlobalSeatTracker/0.1 (read-only research)"
        })
        try:
            with urlopen(req,timeout=self.timeout) as response:
                self._last_request=time.monotonic()
                if response.status!=200: raise CineplexAccessError(
                    f"Unexpected HTTP status {response.status}")
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            self._last_request=time.monotonic()
            if exc.code in (401,403,429):
                raise CineplexAccessError(
                  f"Access restricted (HTTP {exc.code}); stop and review access terms.") from exc
            raise CineplexAccessError(f"Upstream HTTP {exc.code}") from exc
        except (URLError,TimeoutError,json.JSONDecodeError) as exc:
            raise CineplexAccessError(f"Upstream request failed: {exc}") from exc
    def get_seat_map(self,*,theatre_id,showtime_id):
        if not str(theatre_id).strip() or not str(showtime_id).strip():
            raise ValueError("theatre_id and showtime_id are required")
        path=f"/theatre/{theatre_id}/showtime/{showtime_id}"
        # Auditorium layout is stable; availability is live.
        layout=self._get_json(path+"/seat-layout")
        availability=self._get_json(path+"/seat-availability")
        return {"country":"CA","operator":"Cineplex",
          "theatre_id":str(theatre_id),"showtime_id":str(showtime_id),
          "source":"Cineplex ticketing API paths documented by independent projects",
          "seat_layout_raw":layout,"seat_availability_raw":availability,
          "normalisation":"PENDING_FIXTURE_VALIDATION"}
