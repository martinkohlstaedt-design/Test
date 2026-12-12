#!/usr/bin/env python3
"""NFI-Coin-Empfehlung umsetzen: 56 Coins aus NFIs eigenen Listen, Top-Signale 141-145 nur auf NFIs Top-Coin-Liste.

Im Ordner ~/nfi-krakenfutures-live ausfuehren: python3 ~/nfi_toplist_update.py
- config.json: pair_whitelist auf die 56 Coins einschraenken (nur Coins, die schon in der Liste stehen)
- Klasse NFI_KF_V23M65L3N (= NFI_KF_V23M65L3, top_coins_mode_coins = NFIs eigene Liste) anhaengen
- docker-compose.yml: --strategy NFI_KF_V23M65L3N
- Backups: *.vortop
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
NEW = "NFI_KF_V23M65L3N"
KEEP = ["AAVE", "ADA", "ALGO", "APE", "APT", "ARB", "ATOM", "AVAX", "BCH", "BNB", "BTC", "COMP", "CRV", "DASH", "DOGE",
        "DOT", "DYDX", "ETC", "ETH", "FIL", "GALA", "GRT", "HBAR", "HYPE", "ICP", "INJ", "JUP", "LDO", "LINK", "LTC",
        "NEAR", "ONDO", "OP", "PENGU", "PEPE", "POL", "QNT", "RENDER", "ROSE", "RUNE", "SAND", "SEI", "SHIB", "SNX",
        "SOL", "SUI", "SUSHI", "TIA", "TRX", "UNI", "WLD", "XLM", "XMR", "XRP", "XTZ", "ZEC"]
KEEP_PAIRS = {c + "/USD:USD" for c in KEEP}

ADDON = '''

# ============================================================================
# v23M65L3N = v23M65L3 mit NFIs eigener Top-Coin-Liste: Signale 141-145 nur dort,
# nicht auf unseren Zusatz-Coins (ENA, STRK, ...).
# ============================================================================
class NFI_KF_V23M65L3N(NFI_KF_V23M65L3):
    top_coins_mode_coins = list(NostalgiaForInfinityX8.top_coins_mode_coins)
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
    if "class NFI_KF_V23M65L3(" not in code:
        fail("In NFI_KF_Variants.py fehlt NFI_KF_V23M65L3 - zuerst das Update 'Hebel 3x / 8 Slots' einspielen.")
    if "NostalgiaForInfinityX8" not in code:
        fail("NostalgiaForInfinityX8 nicht in der Variantendatei gefunden.")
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
    new_wl = [p for p in wl if p in KEEP_PAIRS]
    if len(new_wl) < 40:
        fail("Nach dem Filtern blieben nur %d Pairs (erwartet 40 bis 60)." % len(new_wl))

    for path in (VAR, COMPOSE, CONFIG):
        backup = Path(str(path) + ".vortop")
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
    removed = sorted(p.split("/")[0] for p in wl if p not in KEEP_PAIRS)
    cfg["exchange"]["pair_whitelist"] = new_wl
    CONFIG.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
    print("config.json: Pairs %d -> %d" % (len(wl), len(new_wl)))
    print("entfernt: " + ", ".join(removed))
    for line in COMPOSE.read_text().splitlines():
        if "--strategy" in line:
            print("docker-compose.yml:" + line)
    print("FERTIG. Jetzt: docker compose up -d")
    print("Rueckweg: cd ~/nfi-krakenfutures-live && for f in user_data/strategies/NFI_KF_Variants.py docker-compose.yml "
          "user_data/config.json; do cp $f.vortop $f; done && docker compose up -d")


main()
