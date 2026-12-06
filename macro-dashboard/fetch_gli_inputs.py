#!/usr/bin/env python3
"""Zusätzliche Bausteine für den Global-Liquidity-Index-Proxy (data/gli.json), Niveaus ohne Transformation.

US_DEPOSITS : Einlagen der US-Geschäftsbanken (FRED DPSACBW027SBOG, wöchentlich, Mrd. USD)
US_CREDIT   : Bankkredite der US-Geschäftsbanken (FRED TOTBKCR, wöchentlich, Mrd. USD)
EZ_LOANS    : Kredite an den Privatsektor im Euroraum (EZB BSI A20 2250, monatlich, Mio. EUR)
Die JavaScript-Seite berechnet daraus die Veränderung zum Vorjahr.
"""
import csv, io, json, subprocess, sys, time
from datetime import datetime, timezone

from fetch_liquidity import fred

ECB = ("https://data-api.ecb.europa.eu/service/data/BSI/M.U2.Y.U.A20.A.1.U2.2250.Z01.E"
       "?startPeriod=2000-01&format=csvdata")


def ecb_loans(retries=4):
    for attempt in range(retries):
        try:
            text = subprocess.run(["curl", "-sS", "--fail", "-m", "90", "-H", "Accept: text/csv", ECB],
                                  capture_output=True, text=True, check=True).stdout
            rows = [(r["TIME_PERIOD"] + "-01", float(r["OBS_VALUE"])) for r in csv.DictReader(io.StringIO(text)) if r["OBS_VALUE"]]
            if not rows:
                raise ValueError("leer")
            return rows
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(3 * (attempt + 1))


def build():
    return {
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "series": {
            "US_DEPOSITS": {"name": "US-Bankeinlagen", "points": fred("DPSACBW027SBOG")},
            "US_CREDIT": {"name": "US-Bankkredite", "points": fred("TOTBKCR")},
            "EZ_LOANS": {"name": "Euroraum: Kredite an den Privatsektor", "points": ecb_loans()},
        },
    }


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "data/gli.json"
    data = build()
    with open(out, "w") as f:
        json.dump(data, f, separators=(",", ":"))
    for k, v in data["series"].items():
        print(k, len(v["points"]), v["points"][0], v["points"][-1])
