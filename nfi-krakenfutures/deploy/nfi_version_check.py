#!/usr/bin/env python3
"""Taegliche NFI-Versionspruefung: meldet per Telegram, wenn es eine neue NFI-Version gibt. Installiert NICHTS.
Meldet sofort bei einem neuen Haupt-/Nebenstand (z. B. 18.1.x -> 18.2.x); bei reinen Patch-Staenden (18.1.16 -> 18.1.37)
hoechstens einmal pro Woche, damit es nicht jeden Tag klingelt.

Aufruf (cron): python3 ~/nfi_version_check.py
Test:          python3 ~/nfi_version_check.py --test     (sendet immer eine Nachricht mit dem aktuellen Stand)
Trocken:       python3 ~/nfi_version_check.py --dry      (zeigt nur, was gesendet wuerde)
(Interne Option --fake: tut so, als waere gesendet worden, nur fuer Tests.)
Token und Chat-ID werden zur Laufzeit aus user_data/config.json gelesen (nichts davon steht in dieser Datei).
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

BASE = Path(os.environ.get("NFI_LIVE_DIR", str(Path.home() / "nfi-krakenfutures-live")))
LOCAL = BASE / "user_data" / "strategies" / "NostalgiaForInfinityX8.py"
CONFIG = BASE / "user_data" / "config.json"
STATE = Path.home() / ".nfi_version_seen"
URL = os.environ.get("NFI_RAW_URL",
                     "https://raw.githubusercontent.com/iterativv/NostalgiaForInfinity/main/NostalgiaForInfinityX8.py")
VER = re.compile(r'return\s+"(v\d+\.\d+\.\d+)"')


def version_of(text):
    m = VER.search(text)
    return m.group(1) if m else None


def telegram(msg, dry):
    """True, wenn die Nachricht gesendet wurde (nur dann wird der Stand gemerkt)."""
    cfg = json.loads(CONFIG.read_text())
    tg = cfg.get("telegram", {})
    token, chat = tg.get("token"), tg.get("chat_id")
    if dry or "--fake" in sys.argv or not token or not chat:
        print("[Telegram%s] %s" % (" (trocken)" if dry or "--fake" in sys.argv else " nicht konfiguriert", msg))
        return "--fake" in sys.argv
    try:
        data = urllib.parse.urlencode({"chat_id": chat, "text": msg}).encode()
        urllib.request.urlopen("https://api.telegram.org/bot%s/sendMessage" % token, data=data, timeout=30).read()
    except Exception as e:
        print("Telegram-Senden fehlgeschlagen: %s" % type(e).__name__)
        return False
    print("Telegram gesendet.")
    return True


def main():
    dry, test = "--dry" in sys.argv, "--test" in sys.argv
    local = version_of(LOCAL.read_text()) if LOCAL.is_file() else None
    try:
        with urllib.request.urlopen(URL, timeout=60) as r:
            head = r.read(200000).decode("utf-8", "replace")
        latest = version_of(head)
    except Exception as e:
        print("Abruf fehlgeschlagen: %s" % e)
        sys.exit(1)
    if not local or not latest:
        print("Version nicht lesbar (lokal=%s, GitHub=%s)" % (local, latest))
        sys.exit(1)
    state = STATE.read_text().strip().split("|") if STATE.is_file() else []
    seen = state[0] if state else ""
    last_ts = float(state[1]) if len(state) > 1 else 0.0
    print("lokal %s | GitHub %s | zuletzt gemeldet %s" % (local, latest, seen or "-"))
    if test:
        telegram("NFI-Versionspruefung eingerichtet. Auf dem Server: %s, aktuell bei NFI: %s." % (local, latest), dry)
        return
    if latest == local or latest == seen:
        return
    minor = lambda v: tuple(v.lstrip("v").split(".")[:2])
    is_minor_change = minor(latest) != minor(local)
    due = is_minor_change or (time.time() - last_ts) > 7 * 86400
    if not due:
        return
    sent = telegram("Neue NFI-Version verfuegbar: %s (auf dem Server laeuft %s). %s Es wurde NICHTS installiert. "
                    "Bitte erst pruefen lassen, bevor du sie einspielst." % (
                        latest, local, "Neuer Nebenstand, wahrscheinlich groessere Aenderungen." if is_minor_change
                        else "Nur Patch-Aenderungen (woechentliche Meldung)."), dry)
    if sent and not dry:
        STATE.write_text("%s|%d\n" % (latest, time.time()))


main()
