#!/usr/bin/env python3
"""Update -> v23M65H145: NFI-Signal 65 aus UND Signal 145 nur mit halbem Einsatz.

Befund: Signal 145 bringt im Schnitt Gewinn, verursacht aber die grossen Einzelverluste (APE 04.12.: -51 USD,
JUP/SUSHI/NEAR/LDO im Backtest -22 bis -49 %). Halber Einsatz fuer 145 (v18.0.241, 4 Fenster, aufgezinst):
Drawdown h1 10,7 -> 10,7 | w3 6,5 -> 6,2 | h2 10,3 -> 4,8 | rec 7,1 -> 4,2 Prozent; Gewinn -10 / -8 / -2,5 / -12 Prozent.
Signal 65: nur 6 Einstiege in 8 Fenstern, aber die zwei groessten Verluste.

Ausfuehren im Ordner ~/nfi-krakenfutures-live:
    python3 ~/nfi_v23m65h145_update.py

- Backups: NFI_KF_Variants.py.vorh145 und docker-compose.yml.vorh145
- haengt die Klasse NFI_KF_V23M65H145 (Basis NFI_KF_V23M) an, nur falls noch nicht vorhanden
- stellt --strategy (NFI_KF_V23M oder NFI_KF_V23M65) auf NFI_KF_V23M65H145 um
config.json und Datenbank werden NICHT angefasst. Offene Trades bleiben unveraendert.
"""
import json
import re
import shutil
import sys
from pathlib import Path

STRAT = Path("user_data/strategies/NFI_KF_Variants.py")
COMPOSE = Path("docker-compose.yml")
CONFIG = Path("user_data/config.json")
NEW = "NFI_KF_V23M65H145"

ADDON = '''

# ============================================================================
# v23M65H145 = v23M ohne Einstiegssignal 65 und mit halbem Einsatz fuer Signal 145.
# ============================================================================
class NFI_KF_V23M65H145(NFI_KF_V23M):
    long_entry_signal_params = {
        **NFI_KF_V23M.long_entry_signal_params,
        "long_entry_condition_65_enable": False,
    }
    _S145 = 0.5

    def custom_stake_amount(self, pair, current_time, current_rate, proposed_stake,
                             min_stake, max_stake, leverage, entry_tag, side, **kwargs):
        stake = super().custom_stake_amount(
            pair, current_time, current_rate, proposed_stake, min_stake, max_stake,
            leverage, entry_tag, side, **kwargs)
        if entry_tag and str(entry_tag).split()[0] == "145":
            stake *= self._S145
            if min_stake is not None and stake < min_stake:
                stake = min_stake
        return stake
'''


def fail(msg):
    print("FEHLER: " + msg)
    print("Es wurde nichts veraendert. Bitte die Ausgabe an Claude schicken.")
    sys.exit(1)


def main():
    if not STRAT.is_file() or not COMPOSE.is_file():
        fail("Bitte im Ordner ~/nfi-krakenfutures-live ausfuehren (cd ~/nfi-krakenfutures-live).")
    code = STRAT.read_text()
    compose = COMPOSE.read_text()
    if "class NFI_KF_V23M(" not in code:
        fail("In NFI_KF_Variants.py fehlt NFI_KF_V23M - ist v23M eingespielt?")
    pat = re.compile(r"--strategy\s+NFI_KF_V23M\w*")
    if not pat.search(compose):
        fail("docker-compose.yml enthaelt kein --strategy NFI_KF_V23M...")
    try:
        cfg = json.loads(CONFIG.read_text())
        if "long_entry_signal_params" in cfg:
            fail("config.json enthaelt eigene long_entry_signal_params; die wuerden die Abschaltung ueberschreiben.")
    except FileNotFoundError:
        pass

    for path in (STRAT, COMPOSE):
        backup = Path(str(path) + ".vorh145")
        if backup.exists():
            print("Backup existiert schon, bleibt unveraendert: " + str(backup))
        else:
            shutil.copy2(path, backup)
            print("Backup angelegt: " + str(backup))

    if "class %s(" % NEW in code:
        print(NEW + " ist schon in der Strategie-Datei - nichts angehaengt.")
    else:
        new_code = code + ADDON
        compile(new_code, str(STRAT), "exec")
        STRAT.write_text(new_code)
        print(NEW + "-Klasse an NFI_KF_Variants.py angehaengt.")

    COMPOSE.write_text(pat.sub("--strategy " + NEW, compose))
    for line in COMPOSE.read_text().splitlines():
        if "--strategy" in line:
            print("docker-compose.yml:" + line)
    print("FERTIG. Jetzt: docker compose restart")
    print("Rueckweg: cp user_data/strategies/NFI_KF_Variants.py.vorh145 user_data/strategies/NFI_KF_Variants.py "
          "&& cp docker-compose.yml.vorh145 docker-compose.yml && docker compose restart")


main()
