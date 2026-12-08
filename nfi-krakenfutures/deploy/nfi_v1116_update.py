#!/usr/bin/env python3
"""Update NFI v18.0.241 -> v18.1.16 (Basis: Signal 65 aus, 173 an, 145 normal).

Ausfuehren im Ordner ~/nfi-krakenfutures-live:
    python3 ~/nfi_v1116_update.py

- laedt NostalgiaForInfinityX8.py von GitHub (fester Commit 4161a6f, SHA-256 geprueft = so getestet)
- Backups: NostalgiaForInfinityX8.py.vorv1116, NFI_KF_Variants.py.vorv1116, docker-compose.yml.vorv1116
- haengt die Klasse NFI_KF_V23M65 (= v23M ohne Signal 65) an NFI_KF_Variants.py an, nur falls noch nicht vorhanden
- stellt --strategy NFI_KF_V23M... auf NFI_KF_V23M65 um
config.json und Datenbank werden NICHT angefasst. Offene Trades bleiben unveraendert.
Danach: docker compose up -d   (nicht restart: die Compose-Datei aendert sich)
"""
import hashlib
import json
import os
import re
import shutil
import sys
import urllib.request
from pathlib import Path

STRAT_DIR = Path("user_data/strategies")
NFI = STRAT_DIR / "NostalgiaForInfinityX8.py"
VAR = STRAT_DIR / "NFI_KF_Variants.py"
COMPOSE = Path("docker-compose.yml")
CONFIG = Path("user_data/config.json")
COMMIT = "4161a6fdc927cbe701a28d56c8c99ab47023377f"
URL = ("https://raw.githubusercontent.com/iterativv/NostalgiaForInfinity/%s/NostalgiaForInfinityX8.py" % COMMIT)
SHA256 = "ef2ef00ba42e6f13e9530618678509e4651d9e3e792c15d5533ee0584d023a76"
VERSION = 'return "v18.1.16"'
NEW = "NFI_KF_V23M65"

ADDON = '''

# ============================================================================
# v23M65 = v23M ohne Einstiegssignal 65 (nur 6 Einstiege in 8 Fenstern, aber die zwei groessten Verluste).
# ============================================================================
class NFI_KF_V23M65(NFI_KF_V23M):
    long_entry_signal_params = {
        **NFI_KF_V23M.long_entry_signal_params,
        "long_entry_condition_65_enable": False,
    }
'''


def fail(msg):
    print("FEHLER: " + msg)
    print("Es wurde nichts veraendert. Bitte die Ausgabe an Claude schicken.")
    sys.exit(1)


def main():
    if not NFI.is_file() or not VAR.is_file() or not COMPOSE.is_file():
        fail("Bitte im Ordner ~/nfi-krakenfutures-live ausfuehren (cd ~/nfi-krakenfutures-live).")
    code = VAR.read_text()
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

    src = os.environ.get("NFI_SRC")
    if src:
        data = Path(src).read_bytes()
    else:
        print("Lade NFI v18.1.16 von GitHub ...")
        try:
            with urllib.request.urlopen(URL, timeout=120) as r:
                data = r.read()
        except Exception as e:
            fail("Download fehlgeschlagen: %s" % e)
    if hashlib.sha256(data).hexdigest() != SHA256:
        fail("SHA-256 der heruntergeladenen Datei stimmt nicht (nicht die getestete Version).")
    text = data.decode("utf-8")
    if VERSION not in text:
        fail("Versionszeile v18.1.16 fehlt in der Datei.")
    compile(text, "NostalgiaForInfinityX8.py", "exec")

    for path in (NFI, VAR, COMPOSE):
        backup = Path(str(path) + ".vorv1116")
        if backup.exists():
            print("Backup existiert schon, bleibt unveraendert: " + str(backup))
        else:
            shutil.copy2(path, backup)
            print("Backup angelegt: " + str(backup))

    NFI.write_bytes(data)
    print("NostalgiaForInfinityX8.py ist jetzt v18.1.16.")
    if "class %s(" % NEW in code:
        print(NEW + " ist schon in der Strategie-Datei - nichts angehaengt.")
    else:
        new_code = code + ADDON
        compile(new_code, str(VAR), "exec")
        VAR.write_text(new_code)
        print(NEW + "-Klasse an NFI_KF_Variants.py angehaengt.")

    COMPOSE.write_text(pat.sub("--strategy " + NEW, compose))
    for line in COMPOSE.read_text().splitlines():
        if "--strategy" in line:
            print("docker-compose.yml:" + line)
    print("FERTIG. Jetzt: docker compose up -d")
    print("Rueckweg: cd ~/nfi-krakenfutures-live && for f in user_data/strategies/NostalgiaForInfinityX8.py "
          "user_data/strategies/NFI_KF_Variants.py docker-compose.yml; do cp $f.vorv1116 $f; done && docker compose up -d")


main()
