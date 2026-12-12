#!/usr/bin/env python3
"""NFI-Empfehlung umsetzen: Hebel 3x, 8 offene Trades, 80 Pairs (NFI: 3x, 6-12 Trades, 40-80 Pairs).

Im Ordner ~/nfi-krakenfutures-live ausfuehren: python3 ~/nfi_empfehlung_update.py
- Klasse NFI_KF_V23M65L3 (= NFI_KF_V23M65, Hebel hoechstens 3x) an NFI_KF_Variants.py anhaengen
- docker-compose.yml: --strategy auf NFI_KF_V23M65L3
- user_data/config.json: max_open_trades 8, sechs Coins aus pair_whitelist entfernen
- Backups: *.vorempf
Danach: docker compose up -d
"""
import json
import re
import shutil
import sys
from pathlib import Path

VAR = Path("user_data/strategies/NFI_KF_Variants.py")
COMPOSE = Path("docker-compose.yml")
CONFIG = Path("user_data/config.json")
NEW = "NFI_KF_V23M65L3"
SLOTS = 8
DROP = ["KAVA/USD:USD", "1INCH/USD:USD", "LUNA2/USD:USD", "LPT/USD:USD", "XPL/USD:USD", "JASMY/USD:USD"]

ADDON = '''

# ============================================================================
# v23M65L3 = v23M65 mit Hebel hoechstens 3x (NFI-Standard).
# ============================================================================
class NFI_KF_V23M65L3(NFI_KF_V23M65):
    _LEV_CAP = 3.0

    def leverage(self, pair, current_time, current_rate, proposed_leverage, max_leverage,
                 entry_tag, side, **kwargs):
        base = super().leverage(pair, current_time, current_rate, proposed_leverage,
                                max_leverage, entry_tag, side, **kwargs)
        return min(base, self._LEV_CAP)
'''


def fail(msg):
    print("FEHLER: " + msg)
    print("Es wurde nichts veraendert. Bitte die Ausgabe an Claude schicken.")
    sys.exit(1)


def main():
    if not VAR.is_file() or not COMPOSE.is_file() or not CONFIG.is_file():
        fail("Bitte im Ordner ~/nfi-krakenfutures-live ausfuehren (cd ~/nfi-krakenfutures-live).")
    code = VAR.read_text()
    compose = COMPOSE.read_text()
    if "class NFI_KF_V23M65(" not in code:
        fail("In NFI_KF_Variants.py fehlt NFI_KF_V23M65 - zuerst das v18.1.16-Update einspielen.")
    pat = re.compile(r"--strategy\s+NFI_KF_V23M\w*")
    if not pat.search(compose):
        fail("docker-compose.yml enthaelt kein --strategy NFI_KF_V23M...")
    try:
        cfg = json.loads(CONFIG.read_text())
    except Exception as e:
        fail("config.json nicht lesbar: %s" % e)
    wl = cfg.get("exchange", {}).get("pair_whitelist")
    if not isinstance(wl, list):
        fail("pair_whitelist in config.json nicht gefunden.")

    for path in (VAR, COMPOSE, CONFIG):
        backup = Path(str(path) + ".vorempf")
        if backup.exists():
            print("Backup existiert schon, bleibt unveraendert: " + str(backup))
        else:
            shutil.copy2(path, backup)
            print("Backup angelegt: " + str(backup))

    if "class %s(" % NEW in code:
        print(NEW + " ist schon in der Strategie-Datei - nichts angehaengt.")
    else:
        new_code = code + ADDON
        compile(new_code, str(VAR), "exec")
        VAR.write_text(new_code)
        print(NEW + "-Klasse angehaengt.")

    COMPOSE.write_text(pat.sub("--strategy " + NEW, compose))
    cfg["max_open_trades"] = SLOTS
    removed = [p for p in DROP if p in wl]
    cfg["exchange"]["pair_whitelist"] = [p for p in wl if p not in DROP]
    CONFIG.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
    print("config.json: max_open_trades=%d, Pairs %d -> %d (entfernt: %s)" % (
        SLOTS, len(wl), len(cfg["exchange"]["pair_whitelist"]), ", ".join(removed) or "keine"))
    for line in COMPOSE.read_text().splitlines():
        if "--strategy" in line:
            print("docker-compose.yml:" + line)
    print("FERTIG. Jetzt: docker compose up -d")
    print("Rueckweg: cd ~/nfi-krakenfutures-live && for f in user_data/strategies/NFI_KF_Variants.py docker-compose.yml "
          "user_data/config.json; do cp $f.vorempf $f; done && docker compose up -d")


main()
