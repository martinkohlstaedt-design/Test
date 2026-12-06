#!/usr/bin/env python3
"""Zusätzliche Bausteine für den Global-Liquidity-Index-Proxy (data/gli.json), Niveaus ohne Transformation.

US_DEPOSITS : Einlagen der US-Geschäftsbanken (FRED DPSACBW027SBOG, wöchentlich, Mrd. USD)
US_CREDIT   : Bankkredite der US-Geschäftsbanken (FRED TOTBKCR, wöchentlich, Mrd. USD)
EZ_LOANS    : Kredite an den Privatsektor im Euroraum (EZB BSI A20 2250, monatlich, Mio. EUR)
CB_OTHER_USD: Bilanzsummen der Bank of Canada (Valet V36610, wöchentlich, Mio. CAD) und der Schweizerischen
              Nationalbank (SNB-Cube snbbipo, Position T0, monatlich, Mio. CHF), in USD-Billionen umgerechnet
              (FRED-Monatskurse EXCAUS, EXSZUS). BoE und PBoC fehlen: keine verlässliche freie Reihe.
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


def curl_text(url, retries=4):
    for attempt in range(retries):
        try:
            return subprocess.run(["curl", "-sS", "--fail", "-m", "90", url], capture_output=True, text=True, check=True).stdout
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(3 * (attempt + 1))


def boc_assets():
    text = curl_text("https://www.bankofcanada.ca/valet/observations/V36610/csv?start_date=2000-01-01")
    body = text[text.index('"OBSERVATIONS"'):].splitlines()[1:]
    return {r[0][:7]: float(r[1]) for r in csv.reader(body) if len(r) > 1 and r[0] != "date" and r[1].strip()}   # letzter Wert je Monat, Mio. CAD


def snb_assets():
    text = curl_text("https://data.snb.ch/api/cube/snbbipo/data/csv/en?fromDate=2000-01")
    out = {}
    for r in csv.reader(io.StringIO(text.lstrip("\ufeff")), delimiter=";"):
        if len(r) == 3 and r[1] == "T0" and r[2].strip():
            out[r[0]] = float(r[2])                                                          # Mio. CHF
    return out


def other_central_banks():
    boc, snb = boc_assets(), snb_assets()
    cad = {d[:7]: v for d, v in fred("EXCAUS")}      # CAD je USD, Monatsdurchschnitt
    chf = {d[:7]: v for d, v in fred("EXSZUS")}      # CHF je USD
    months = sorted(m for m in boc if m in snb and m in cad and m in chf)
    pts = [(f"{m}-01", round(boc[m] / cad[m] / 1e6 + snb[m] / chf[m] / 1e6, 4)) for m in months]   # USD-Billionen
    if len(pts) < 200:
        raise ValueError("zu wenige Monate für BoC/SNB")
    return pts


def build():
    return {
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "series": {
            "US_DEPOSITS": {"name": "US-Bankeinlagen", "points": fred("DPSACBW027SBOG")},
            "US_CREDIT": {"name": "US-Bankkredite", "points": fred("TOTBKCR")},
            "EZ_LOANS": {"name": "Euroraum: Kredite an den Privatsektor", "points": ecb_loans()},
            "CB_OTHER_USD": {"name": "Weitere Zentralbanken (BoC, SNB; USD Bio.)", "points": other_central_banks()},
        },
    }


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "data/gli.json"
    data = build()
    with open(out, "w") as f:
        json.dump(data, f, separators=(",", ":"))
    for k, v in data["series"].items():
        print(k, len(v["points"]), v["points"][0], v["points"][-1])
