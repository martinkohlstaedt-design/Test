#!/usr/bin/env python3
"""Automatische NFI-Updates: hoechstens einmal pro Woche, nur wenn KEINE Trade offen ist (kein Telegram).

  python3 ~/nfi_autoupdate.py --setup    einmalig: Slots auf 6, NFI-Blacklist einbauen, taeglichen Cron-Check einrichten
  python3 ~/nfi_autoupdate.py --update   (per Cron taeglich 05:17): prueft, ob ein Update faellig und moeglich ist
Pausieren: touch ~/.nfi_noupdate (Datei loeschen = wieder aktiv). Protokoll: ~/nfi_autoupdate.log

Ein Update umfasst: neueste NFI-Strategiedatei (nur wenn neuer) und neueste NFI-Kraken-Blacklist. Es laeuft nur, wenn
(1) das letzte Update mindestens 7 Tage her ist und (2) in der Datenbank kein Trade offen ist. Die neue Datei wird
vorher in einem Wegwerf-Container mit deiner Strategie geladen; nach dem Neustart wird der Heartbeat abgewartet,
sonst wird automatisch auf die alten Dateien zurueckgestellt.
"""
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

HOME = Path.home()
BASE = Path(os.environ.get("NFI_LIVE_DIR", str(HOME / "nfi-krakenfutures-live")))
CONFIG = BASE / "user_data" / "config.json"
COMPOSE = BASE / "docker-compose.yml"
STRAT_DIR = BASE / "user_data" / "strategies"
NFI_FILE = STRAT_DIR / "NostalgiaForInfinityX8.py"
DB = BASE / "user_data" / "tradesv3.sqlite"
CONTAINER = os.environ.get("NFI_CONTAINER", "nfi-krakenfutures-deploy")
LOG = HOME / "nfi_autoupdate.log"
PAUSE = HOME / ".nfi_noupdate"
LAST = HOME / ".nfi_last_update"
BL_STATE = HOME / ".nfi_blacklist_applied.json"
FAILED = HOME / ".nfi_failed_version"
RAW = os.environ.get("NFI_RAW", "https://raw.githubusercontent.com/iterativv/NostalgiaForInfinity/main")
HB_MINUTES = float(os.environ.get("NFI_HB_MINUTES", "20"))
SLOTS = 6
VER = re.compile(r'return\s+"(v\d+\.\d+\.\d+)"')


def log(msg):
    line = "%s %s" % (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line)
    with open(LOG, "a") as f:
        f.write(line + "\n")


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def fetch(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return r.read().decode("utf-8", "replace")


def load_config():
    return json.loads(CONFIG.read_text())


def save_config(cfg):
    CONFIG.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")


def backup(path, tag):
    b = Path(str(path) + "." + tag)
    if not b.exists():
        shutil.copy2(path, b)


def restart():
    r = run(["docker", "compose", "restart"], cwd=str(BASE))
    log("docker compose restart: rc=%d %s" % (r.returncode, (r.stderr or r.stdout).strip()[-200:]))
    return r.returncode == 0


def open_trades():
    """Anzahl offener Trades; None, wenn die Datenbank nicht lesbar ist (dann wird nicht aktualisiert)."""
    try:
        con = sqlite3.connect("file:%s?mode=ro" % DB, uri=True)
        n = con.execute("select count(*) from trades where is_open=1").fetchone()[0]
        con.close()
        return n
    except Exception as e:
        log("Datenbank nicht lesbar (%s)" % type(e).__name__)
        return None


# --- Blacklist -------------------------------------------------------------------------------------------------
def nfi_blacklist():
    text = re.sub(r"^\s*//.*$", "", fetch(RAW + "/configs/blacklist-kraken.json"), flags=re.M)
    return json.loads(text)["exchange"]["pair_blacklist"]


def merged_blacklist(cfg):
    """(neue Liste, NFI-Eintraege) oder None bei Fehler. Eigene Eintraege der config.json bleiben erhalten."""
    new = nfi_blacklist()
    if len(new) < 5:
        log("Blacklist: ungewoehnlich kurz (%d) -> ignoriert" % len(new))
        return None
    cur = cfg.setdefault("exchange", {}).get("pair_blacklist", [])
    old_nfi = json.loads(BL_STATE.read_text()) if BL_STATE.is_file() else []
    merged = [p for p in cur if p not in old_nfi] + [p for p in new if p not in cur or p in old_nfi]
    return list(dict.fromkeys(merged)), new


# --- Strategie -------------------------------------------------------------------------------------------------
def strategy_class():
    m = re.search(r"--strategy\s+(\w+)", COMPOSE.read_text())
    return m.group(1) if m else None


def verify_in_container(new_text, cls):
    img = run(["docker", "inspect", "-f", "{{.Config.Image}}", CONTAINER])
    if img.returncode != 0 or not img.stdout.strip():
        log("Pruefung: Image nicht ermittelbar")
        return False
    stage = Path("/tmp/nfi_stage")
    shutil.rmtree(stage, ignore_errors=True)
    shutil.copytree(STRAT_DIR, stage)
    (stage / "NostalgiaForInfinityX8.py").write_text(new_text)
    r = run(["docker", "run", "--rm", "-v", "%s:/freqtrade/user_data" % (BASE / "user_data"),
             "-v", "%s:/freqtrade/user_data/strategies:ro" % stage, "--entrypoint", "freqtrade", img.stdout.strip(),
             "list-strategies", "--config", "/freqtrade/user_data/config.json"], timeout=600)
    shutil.rmtree(stage, ignore_errors=True)
    out = r.stdout + r.stderr
    ok = any(cls in line and "OK" in line for line in out.splitlines())
    if not ok:
        log("Pruefung fehlgeschlagen: %s" % out.strip()[-300:])
    return ok


def wait_heartbeat(version):
    end = time.time() + HB_MINUTES * 60
    while time.time() < end:
        time.sleep(30 if HB_MINUTES >= 1 else 0.2)
        r = run(["docker", "logs", "--since", "%dm" % (int(HB_MINUTES) + 2), CONTAINER])
        if re.search(r"strategy_version: %s.*state='RUNNING'" % re.escape(version), r.stdout + r.stderr):
            return True
    return False


def new_strategy_text(cls, local):
    """(Text, Version) der neueren NFI-Datei, (None, None) wenn kein Update noetig oder moeglich."""
    try:
        text = fetch(RAW + "/NostalgiaForInfinityX8.py")
    except Exception as e:
        log("Strategie: Abruf fehlgeschlagen (%s)" % e)
        return None, None
    m = VER.search(text)
    if not m:
        log("Strategie: Version in der neuen Datei nicht gefunden")
        return None, None
    num = lambda v: tuple(int(x) for x in v.lstrip("v").split("."))
    if num(m.group(1)) <= num(local):
        return None, None
    if FAILED.is_file() and FAILED.read_text().strip() == m.group(1):
        log("Strategie: %s scheiterte schon einmal -> uebersprungen, bis eine neuere Version erscheint" % m.group(1))
        return None, None
    try:
        compile(text, "NostalgiaForInfinityX8.py", "exec")
    except SyntaxError as e:
        log("Strategie: neue Datei fehlerhaft (%s)" % e)
        return None, None
    if not verify_in_container(text, cls):
        return None, None
    return text, m.group(1)


# --- Woechentliches Update ---------------------------------------------------------------------------------------
def update():
    if PAUSE.exists():
        return log("pausiert (~/.nfi_noupdate vorhanden)")
    last = float(LAST.read_text()) if LAST.is_file() else 0.0
    if time.time() - last < 7 * 86400:
        return
    n = open_trades()
    if n is None:
        return
    if n > 0:
        return log("Update faellig, aber %d Trade(s) offen -> warte" % n)
    cls = strategy_class()
    local_m = VER.search(NFI_FILE.read_text())
    if not cls or not local_m:
        return log("Klasse/Version nicht lesbar -> abgebrochen")
    local = local_m.group(1)
    cfg = load_config()
    try:
        bl = merged_blacklist(cfg)
    except Exception as e:
        log("Blacklist: Abruf fehlgeschlagen (%s)" % e)
        bl = None
    text, new = new_strategy_text(cls, local)
    bl_changed = bool(bl) and bl[0] != cfg["exchange"].get("pair_blacklist", [])
    if not text and not bl_changed:
        return log("Nichts zu tun (Strategie %s aktuell, Blacklist unveraendert)" % local)
    if open_trades() != 0:
        return log("Trade eroeffnet waehrend der Pruefung -> warte auf naechsten Tag")
    old_cfg_text, old_nfi = CONFIG.read_text(), NFI_FILE.read_bytes()
    if bl_changed:
        backup(CONFIG, "vorupdate")
        cfg["exchange"]["pair_blacklist"] = bl[0]
        save_config(cfg)
        BL_STATE.write_text(json.dumps(bl[1]))
        log("Blacklist: %d Eintraege uebernommen" % len(bl[0]))
    if text:
        backup(NFI_FILE, "vorupdate")
        NFI_FILE.write_text(text)
        log("Strategie: %s -> %s eingespielt" % (local, new))
    restart()
    expect = new or local
    if wait_heartbeat(expect):
        log("Update fertig, Heartbeat von %s bestaetigt" % expect)
        LAST.write_text(str(time.time()))
        return
    log("KEIN Heartbeat von %s -> RUECKWEG auf Stand davor" % expect)
    if new:
        FAILED.write_text(new)
    CONFIG.write_text(old_cfg_text)
    NFI_FILE.write_bytes(old_nfi)
    restart()


# --- Einrichtung -----------------------------------------------------------------------------------------------
def setup():
    cfg = load_config()
    backup(CONFIG, "vorslots6")
    cfg["max_open_trades"] = SLOTS
    log("Einrichtung: max_open_trades=%d" % SLOTS)
    try:
        bl = merged_blacklist(cfg)
        if bl:
            cfg["exchange"]["pair_blacklist"] = bl[0]
            BL_STATE.write_text(json.dumps(bl[1]))
            log("Einrichtung: NFI-Blacklist eingebaut (%d Eintraege)" % len(bl[0]))
    except Exception as e:
        log("Einrichtung: Blacklist nicht abrufbar (%s), Rest wird trotzdem eingerichtet" % e)
    save_config(cfg)
    LAST.write_text(str(time.time()))
    me = str(Path(__file__).resolve())
    cur = run(["crontab", "-l"]).stdout
    keep = [l for l in cur.splitlines()
            if "nfi_autoupdate" not in l and "nfi_version_check" not in l and not l.startswith("PATH=")]
    keep += ["PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
             "17 5 * * * python3 %s --update >> %s 2>&1" % (me, LOG)]
    p = subprocess.run(["crontab", "-"], input="\n".join(keep) + "\n", text=True)
    log("Einrichtung: Cron %s" % ("gesetzt (taeglich 05:17)" if p.returncode == 0 else "FEHLGESCHLAGEN"))
    print("FERTIG. Jetzt: cd ~/nfi-krakenfutures-live && docker compose restart")


if "--setup" in sys.argv:
    setup()
elif "--update" in sys.argv:
    update()
else:
    print(__doc__)
