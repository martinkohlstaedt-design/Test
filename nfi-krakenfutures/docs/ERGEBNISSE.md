# NFI Kraken Futures – Ergebnisse und Stand (22.10.2026)

Basis: NostalgiaForInfinityX8 **v18.0.61** (Commit `8a0f555` im Repo
`iterativv/NostalgiaForInfinity`), freqtrade **2026.8**, Kraken Futures, nur Long,
isolierte Marge, 5 Slots, 86 Coins, 5m. Die eigenen Varianten stehen in
`strategies/NFI_KF_Variants.py` (Klasse `NFI_KF_V13` = aktueller Stand).

## Backtest-Fenster

| Kürzel | Zeitraum | Coins | Hinweis |
|---|---|---|---|
| W1 | 24.08.2022 – 01.05.2023 | 61 (22 mit Daten) | nie zum Optimieren benutzt |
| W2 | 01.05.2023 – 01.01.2024 | 61 (26 mit Daten) | nie zum Optimieren benutzt |
| W2c | 01.01.2024 – 01.05.2024 | 61 (26 mit Daten) | Crash-Fenster 13.04.2024 |
| W4a | 01.09.2024 – 01.01.2025 | 61 (56 mit Daten) | |
| W3 | 01.10.2024 – 01.04.2025 | 86 (83 mit Daten) | Crash 03.02.2025 |
| Val | 01.04.2025 – 01.10.2025 | 83 | |
| H1 | 26.09.2025 – 15.03.2026 | 86 | Crash 10.10.2025 |
| H2 | 15.03.2026 – 06.10.2026 | 86 | |

Start 10.000 USD, 5 Slots, Gebühren der Börse (Stresstest: doppelte Gebühren).

## Versionsverlauf (Gewinn in %)

| Version | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| v6 | 17,1 | 17,2 | 12,9 | 131,9 | 434,6 | 36,6 | 290,4 | 100,3 |
| v8 | 34,8 | 36,4 | 26,2 | 246,7 | 1439,9 | 61,6 | 883,6 | 258,4 |
| v12 | 34,8 | 37,5 | 17,0 | 277,0 | 1609,9 | 61,2 | 936,7 | 267,0 |
| **v13** | 33,9 | 37,5 | 29,2 | 277,0 | 1609,9 | 60,2 | 936,7 | 264,4 |

Risiko (8 Fenster, 5.000 Monte-Carlo-Läufe über die Tradereihenfolge):

| | v8 | v12 | v13 |
|---|---|---|---|
| Monte-Carlo-Drawdown 95 %-Fall | 24,9 % | 18,5 % | 17,1 % |
| größter Einzelverlust | −15,1 % | −10,6 % | −10,6 % |
| Positionen mit > 80 % Margenverlust | 5 | 2 | 2 |
| Drawdown inkl. offener Positionen (Crash) | bis 55 % | bis 51 % | bis 51 % |

## Was die Versionen ändern

- **v6** Top-Coins-Modus ohne Meme-Coins, Grind-Modus für alle, 4x Hebel, Positionsdeckel.
- **v7+/v8** Positionsgröße je NFI-Signal (141–144 ×1,5, 145 ×0,75, Normal/Scalp/Rapid ×1,5).
- **v9** 3x statt 4x Hebel bei gleicher Positionsgröße für Käufe im akuten Crash
  (BTC in 60 min mehr als 3 % gefallen). NFI-Schwellen und ROI werden pro Trade mit
  Hebel/4 skaliert (Klasse `NFI_KF_V8_VolLev`).
- **v10** zusätzlich 3x für Signal 145 und Quick-Modus (Rebuy bleibt 4x, mit 3x
  war Rebuy bei doppelten Gebühren instabil).
- **v11/v12** Derisk Stufe 1 (v11) und Stufe 2 (v12) entfallen bei starken Signalen;
  Stufe 3 bleibt.
- **v13** Exit, wenn ein Trade nach 72 h als Gesamt-Trade wieder mindestens +0,5 % im
  Plus ist.

## Verworfene Ideen (nicht wiederholen)

FreqAI-Filter und -Notbremse, Shorts, Trailing nach ROI-Exit, Exposure-Deckel
(75 %/100 %), Kauf-Drossel (1–2 Trades/h), RebuyHalf, CapGate, DeriskHold
(mehr Gewinn, aber Drawdown inkl. offener Positionen 60 %), Quick ×1,5, GrindSlots 3,
MaxPos 30 %, 3x/3,5x Hebel für alle, volatilitätsabhängiger Hebel, Notbremse bei
−60/−70 % Margenverlust, Crash-Schwelle 2 %/2,5 %/4 % bzw. Fenster 120 min,
Meme-Coins im Top-Modus mit 3x, keine Nachkäufe bei > 50 % Margenverlust,
Top-Skala ×1,4 und ×1,6, 6 Slots, Stale-Exit 48 h/96 h/+1 %.

## Ehrliche Einschränkungen

- Alle Varianten v9–v13 wurden auf denselben Fenstern ausgewählt. Nur W1 und W2
  waren nie beteiligt, dort ist v13 ≈ v8. Belastbar ist vor allem der
  **Liquidationsschutz**, der Mehrgewinn von v12/v13 gegenüber v8 ist nicht
  unabhängig bestätigt.
- Der W2c-Vorteil von v13 hängt an einem einzigen Trade (DOT 145, 12.01.2024).
- Ohne Derisk-Stufen 1/2 bei starken Signalen kommen einzelne Positionen näher an die
  Liquidation (ZEC 141: 86 % Margenverlust).
- Ein kleines Live-Konto (ca. 400 USD) verhält sich anders als der Backtest mit
  10.000 USD (Mindestordergrößen, Füllquote, Kapital für die 3x-Marge).
- Bestehende Trades behalten ihren alten Hebel; der Schutz gilt nur für neue Trades.

## Live-Stand

- Server: `NFI_KF_V12` läuft live mit kleinem Kapital. v13 wird mit
  `deploy/nfi_v13_update.py` eingespielt.
- Beobachtungsfall: SAND 145 (eröffnet 19.10. unter v8, 4x), Derisk Stufe 1 am 22.10.
  ausgelöst, Verlauf normal. Füllquote Limit-Entries: 3 von 4 Signalen (75 %).

## Neuaufbau der Testumgebung (22./23.10.2026)

Die Cloud-Umgebung wurde zurueckgesetzt; alle Daten, Skripte und Ergebnisse gingen verloren.
Neu aufgebaut mit denselben 86 Coins fuer **alle** Fenster (die frueheren Listen mit
61/83 Coins sind nicht mehr vorhanden). Folge: W1, W2, W2c und W4a liegen jetzt hoeher als
in der Tabelle oben; W3, Val, H1 und H2 sind mit den frueheren Werten vergleichbar.

Referenz neu (Gewinn % / Drawdown %), `tools/run8.sh` + `tools/compare.py`:

| Version | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| v8 | 65,2/0 | 57,9/4,4 | 26,1/17,2 | 213,0/13,8 | 1437,8/13,9 | 61,6/6,5 | 883,5/15,1 | 253,3/5,1 |
| v13 | 64,1/0 | 59,2/4,3 | 52,3/12,0 | 243,7/6,2 | 1607,7/6,3 | 60,2/6,7 | 938,1/10,8 | 259,2/5,2 |

**Fallstrick:** Wird BTC nur teilweise geladen (z. B. durch einen Test-Download vorab,
ohne `--timerange`), ergaenzt `download-data` nur nach vorn. Dann fehlt BTC-Historie, die
Crash-Erkennung (`_wild`) greift im Backtest nie, und Crash-Kaeufe laufen mit 4x statt 3x
(Gewinn ca. 5 % zu hoch, Schutz fehlt). Kontrolle: Kaeufe vom 10.10.2025 ab 21:00 UTC
muessen `leverage 3.0` haben. Im Live-Bot ist BTC in der Whitelist und wird von Kraken
live geladen; ob der 3x-Hebel greift, steht in der Datenbank-Spalte `leverage`.

## Signal-Auswertung v13 (471 Trades, 7 Fenster ohne W4a, 23.10.2026)

`tools/signals.py`. Top-Coins-Signale 141-145 = 73 % der Trades und 81 % des Gewinns.
142: 23 % der Trades, 33 % des Gewinns (97 % Gewinner); 141: 21 % / 25 %; 145: 20 % der Trades,
9 % des Gewinns, 11 von 22 Verlierern (88 % Gewinner, Gewinn/Verlust 3,0); 143/144 selten, aber
sehr gut (Gewinn/Verlust ca. 70). Rebuy (61-68): 10 % der Trades, 1 % des Gewinns, enthaelt
JASMY -97 %, LPT -64 %, ICP -48 %. Grind (120): 38/38 Gewinner, ca. 20 h Dauer, wenig Ertrag.
Normal (1-13): nur 19 Trades, 100 % Gewinner. Signale mit < 10 Trades sind nicht aussagekraeftig.

### Test: Signale nicht mehr handeln (Erst-Entries blockiert, Nachkaeufe bleiben)

| Gewinn %/DD % | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| v13 | 64,1/0 | 59,2/4,3 | 52,3/12,0 | 243,7/6,2 | 1607,7/6,3 | 60,2/6,7 | 938,1/10,8 | 259,2/5,2 |
| ohne 145 | 66,7/0 | 59,1/0 | 59,2/10,8 | 203,7/6,5 | 1579,4/6,6 | 43,2/6,4 | 755,9/10,6 | 224,5/6,1 |
| ohne Rebuy | 61,5/0 | 65,0/4,3 | 50,5/12,0 | 223,4/6,2 | 1468,8/6,3 | 67,1/0,3 | 916,6/10,8 | 241,1/11,2 |
| ohne beides | 64,1/0 | 64,9/0 | 57,3/10,8 | 185,5/6,5 | 1459,6/6,6 | 49,2/0 | 741,9/10,6 | 232,9/0 |

Risiko (7 Fenster, `tools/risk.py`):

| | Trades | < -50 % | < -80 % | schlechtester | MC-DD med / 95 % | Summe Beitrag |
|---|---|---|---|---|---|---|
| v8 | 478 | 5 | 1 | -97 % | 20,0 / 29,6 | 832 |
| v13 | 471 | 2 | 1 | -97 % | 13,4 / 19,6 | 868 |
| ohne 145 | 398 | 2 | 1 | -97 % | 10,9 / 17,4 | 833 |
| ohne Rebuy | 427 | 0 | 0 | -49 % | 13,4 / 20,0 | 854 |
| ohne beides | 352 | 0 | 0 | -49 % | 10,9 / 15,7 | 832 |

Ergebnis: Signal 145 weglassen kostet 13-28 % Gewinn in mehreren Fenstern, entschaerft den
Tail nicht (JASMY bleibt) -> verworfen. Rebuy weglassen entfernt alle Trades mit > 50 %
Margenverlust bei ca. -1,6 % Gesamtbeitrag, aber gemischte Fenster (W3 -9 %, W4a -8 %, H2 -7 %
bei DD 11,2 statt 5,2 %; Val +11 %, W2 +10 %) und keine Verbesserung der Monte-Carlo-Werte.

## Coin-Blacklist (verworfen) und Drawdown-Tests (23.10.2026)

**Blacklist JASMY, JUP, LDO, OP, ENS, LPT, ICP** (`NFI_KF_V17_NoWeak7`): im Backtest in jedem Fenster
gleich oder besser (W3 1607 -> 2111 %, W4a 244 -> 309 %), aber die 7 Coins wurden aus denselben 26
Trades ausgewaehlt. Geteilter Test (Auswahl in der einen Haelfte der Fenster, Pruefung in der anderen):
Beitrag der im Training schlechten Coins im Test -2,8 bzw. +6,8 Punkte -> kein stabiles Signal, nicht einspielen.

**Drawdown inkl. offener Positionen** (`tools/mtm.py`, 5m-Tiefstkurse; Mark-to-Market) und Gewinn %:

| | max MtM-DD | W2c | W3 | H1 | Gewinn W3 | Gewinn H1 |
|---|---|---|---|---|---|---|
| v8 | 55,5 | 55,5 | 55,3 | 52,0 | 1437,8 | 883,4 |
| v13 | 51,3 | 47,8 | 51,3 | 50,9 | 1607,7 | 938,1 |
| CrashHalf (halbe Positionen im Crash) | 53,0 | 45,4 | 53,0 | 28,8 | 1549,7 | 610,5 |
| CrashStop (kein Kauf im Crash) | 47,0 | 42,4 | 47,0 | 29,9 | 1386,8 | 341,0 |
| Slow5Half (+ BTC -5 % in 24 h) | 45,4 | 45,4 | 39,0 | 28,0 | 1154,5 | 360,5 |

Ergebnis: Der Drawdown sinkt nur um 4-6 Punkte, kostet aber 14-64 % Gewinn (H1 938 -> 341-610 %).
Die Crash-Einstiege sind gerade die profitabelsten Trades -> verworfen.

**Fallstrick mtm.py:** pandas 3 erzeugt `date_range` mit Einheit `us`; `asi8 // 10**6` liefert dann
Sekunden statt Millisekunden, die offenen Positionen fehlen und der Drawdown sieht aus wie der
realisierte (12 %). Mit `as_unit("ms")` reproduziert das Skript die frueheren Werte (v8 55 %, v13 51 %).

## Positionsgroesse nach Kontostand (v19, verworfen, 23.10.2026)

Neue Erst-Entries nur mit halber Marge, wenn das Konto inkl. offener Positionen mehr als 8 % bzw. 15 %
unter seinem Hoechststand liegt (`_EquityDDStakeMixin`, `NFI_KF_V19_EqDD08` / `EqDD15`).

| Gewinn %/MtM-DD % | W2c | W4a | W3 | H1 | max MtM-DD | Mittel MtM-DD |
|---|---|---|---|---|---|---|
| v13 | 52,3/47,8 | 243,7/41,7 | 1607,7/51,3 | 938,1/50,9 | 51,3 | 31,1 |
| EqDD15 | 52,3/47,8 | 243,7/41,7 | 1522,7/51,0 | 852,9/39,5 | 51,0 | 29,7 |
| EqDD08 | 41,8/47,8 | 219,4/40,7 | 1413,9/46,3 | 735,6/39,5 | 47,8 | 28,6 |

Der Drawdown entsteht durch die beim Crash schon offenen Positionen; kleinere Folgekaeufe kommen zu
spaet und kosten 5-24 % Gewinn in den Crash-Fenstern. Verworfen.

## Stand der Optimierung (23.10.2026, Autopilot beendet)

Gewinn-/Risikohebel auf Basis v13 sind ausgereizt: Hebel, Slots, Positionsgroessen, Crash-Regeln,
Signal- und Coin-Filter, Kontostand-abhaengige Groesse (siehe oben) bringen entweder weniger Gewinn
bei kaum weniger Drawdown oder nur In-Sample-Gewinn. Der Drawdown inkl. offener Positionen (~50 %
an Crash-Tagen) ist strukturell (5 gleichzeitig offene Positionen). Ungetestet blieben nur Eingriffe
in bestehende Positionen (Teilverkauf bei Crash), die der verworfenen Notbremse/DeriskHold aehneln.
Empfehlung: v13 live beobachten (Spalte `leverage` der neuen Crash-/145-/Quick-Trades = 3.0).

## Crash-Trim (v20, verworfen, 24.10.2026)

Bei akutem BTC-Crash (> 3 % in 60 min) wird jede offene Position mit > 10 % Margenverlust einmalig um
30 % (`NFI_KF_V20_Trim30`) bzw. 50 % (`Trim50`) verkleinert. Nur Crash-Fenster getestet (Gewinn %/MtM-DD %):

| | W2c | W4a | W3 | H1 |
|---|---|---|---|---|
| v13 | 52,3/47,8 | 243,7/41,7 | 1607,7/51,3 | 938,1/50,9 |
| Trim30 | 38,1/55,9 | 209,4/41,9 | 1144,2/53,0 | 910,9/51,6 |
| Trim50 | 48,1/42,0 | 209,0/41,9 | 978,6/52,2 | 763,7/44,8 |

Weniger Gewinn bei gleichem oder hoeherem Drawdown (Verluste werden realisiert, die Erholung fehlt,
der normale Drawdown steigt auf 14-22 %). Verworfen; restliche Fenster nicht mehr gelaufen.
Damit sind alle Ideen zur Drawdown-Senkung ausgereizt.

## Kleinkonto-Test: v13 mit 400 statt 10.000 USD (24.10.2026)

`EXTRA="--dry-run-wallet 400" tools/run8.sh s400 NFI_KF_V13`, Gewinn %/Drawdown %/Trades:

| | H2 | H1 | Val |
|---|---|---|---|
| 10.000 USD | 259,2/5,2/77 | 938,1/10,8/105 | 60,2/6,7/50 |
| 400 USD | 305,4/5,4/76 | 968,1/10,7/104 | 62,7/6,4/50 |

Keine Signale scheitern an Mindestordergroessen oder Marge (fast gleiche Tradezahl, keine
Warnungen im Log). Der leicht hoehere Gewinn kommt aus Rundungen kleiner Ordergroessen, kein Vorteil.
Nicht abgedeckt: Fuellquote der Limit-Orders und Slippage (live bisher 3 von 4 Signalen gefuellt).

## Robustheit v13 gegen v8 (24.10.2026, aus den Referenzlaeufen, ohne neue Backtests)

Gewinn v13 besser als v8 in 6 von 8 Fenstern (W2, W2c, W4a, W3, H1, H2), schlechter in W1 (-1,1) und Val
(-1,4); Drawdown inkl. offener Positionen niedriger oder gleich in allen 8 Fenstern. In den nie zum Tuning
benutzten Fenstern W1/W2 ist v13 neutral (-1,1 / +1,3 Punkte): Der belastbare Vorteil ist der
Liquidationsschutz in den Crash-Fenstern, nicht der Mehrgewinn. Weitere geteilte Tests sind ohne neue,
unabhaengige Kursdaten nicht moeglich (alle Fenster wurden schon zum Auswaehlen benutzt). Mit
Autopilot-Ende: Empfehlung weiterhin v13 live beobachten.

## Signal 145: Verlauf der einzelnen Trades (v13, `tools/trades145.py`, 24.10.2026)

95 Trades (7 Fenster, alle 3x). 84 Gewinner (Median +6,4 %, 4,8 h), 11 Verlierer (Median -23 %, 132 h, im Mittel
4,3 Nachkaeufe und 5,1 Teilverkaeufe). Tiefster Stand auf Marge: bis -10 % 60 Trades, alle im Plus; -10 bis -25 %
19 Trades, alle im Plus (Median 13,5 h); -25 bis -50 % 15 Trades, nur 5 im Plus. Faustregel: Wer in den ersten
Stunden nicht unter ca. -25 % faellt, endet immer im Plus; wer darunter faellt, braucht Tage und endet meist im
Minus. 7 von 11 Verlierern sind Grind-Faelle mit 3-9 Nachkaeufen (ENS, JUP x2, SUSHI, LDO, NEAR, BCH), ein
Trade (JASMY) scheitert in 3 h am Stop-Loss, FET/HYPE/ZEC enden fast bei null. Grafiken: `docs/img/out145_*.png`.

## Signal 145 mit 2x statt 3x Hebel (v21, verworfen, 24.10.2026)

`NFI_KF_V21_145Lev2`: Erst-Entries mit Signal 145 mit 2x (gleiches Notional). Gewinn %/Drawdown %:

| | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| v13 | 64,1/0 | 59,2/4,3 | 52,3/12,0 | 243,7/6,2 | 1607,7/6,3 | 60,2/6,7 | 938,1/10,8 | 259,2/5,2 |
| 145 mit 2x | 64,1/0 | 59,1/4,4 | 49,3/12,0 | 235,8/6,3 | 1430,7/8,4 | 60,1/6,8 | 933,3/10,9 | 258,3/5,3 |

Drawdown inkl. offener Positionen: max 50,9 statt 51,3 %, Mittel 30,4 statt 31,1 %. Risiko (7 Fenster):
Trades < -50 %: 2 (v13: 2), < -80 %: 1 (1, JASMY Rebuy), MC-DD 95 % 19,9 (19,6), Summe Beitrag 854 (868).
Fazit: kein Risikovorteil (die Fast-Liquidationen kommen nicht aus 145), W3 -11 %, W2c -6 %. Verworfen.
`tools/risk.py` hat die Umgebungsvariable `BEFORE` (obere Grenze des Dateinamens), damit spaetere Laeufe
derselben Strategie (z. B. 400-USD-Test) die Referenz nicht ueberschreiben.

## Rebuy mit 2x statt 4x Hebel (v22, verworfen, 24.10.2026)

`NFI_KF_V22_RebuyLev2`: Erst-Entries im Rebuy-Modus (61-68) mit 2x (gleiches Notional). Normale Gebuehren,
Gewinn %/Drawdown %: W4a 246,0/6,2 (v13 243,7), W3 1634,6/6,3 (1607,7), Val 60,8/6,8 (60,2), H1 929,7/10,8
(938,1), H2 255,8/11,2 (259,2/5,2); W1, W2, W2c identisch. Risiko (7 Fenster): Trades < -50 %: 1 (2),
< -80 %: 0 (1), schlechtester -62 % (-97 %), MC-DD 95 % 20,5 (19,6), max MtM-DD 51,3 (51,3).
H2-Drawdown 11,2 % entsteht durch Platzvergabe (SUSHI-145 -1618 USD statt ICP-Rebuy -967 USD), nicht systematisch.

**Gebuehren-Stresstest (doppelte Gebuehren, `--fee 0.001`)**, Gewinn %/Drawdown %:

| | H2 | H1 |
|---|---|---|
| v13 | 244,1/5,3 | 913,9/10,9 |
| Rebuy 2x | 158,7/24,0 | 906,1/10,9 |

Wie schon bei Rebuy 3x kippt H2 bei doppelten Gebuehren (-85 Punkte Gewinn, Drawdown 24 %). Der Tail-Vorteil
(schlechtester Trade -62 % statt -97 %) ist klein, die Instabilitaet gross -> verworfen.

## Signal 120 (Grind-Modus): Verlauf der Trades (v13, `SIGNAL=120 tools/trades145.py`, 24.10.2026)

38 Trades (5 Fenster), alle im Plus (Median +8,1 %, 19,7 h, max. 72 h), nur 0,2 Nachkaeufe, aber im Median 2,1
Teilverkaeufe. Tiefster Stand: Median -4,7 %; 6 Trades unter -25 % (ZEC 16.10.25 -58 %, BTC 13.04.24 -40 %,
AVAX -38 %), alle erholten sich innerhalb von 34 h und endeten mit +2 bis +9 %. Beitrag zum Gesamtgewinn klein
(ca. 4.800 USD ueber alle Fenster), dafuer Kennzahl "kein einziger Verlierer". Grafiken: `docs/img/out120_*.png`.

## Grind-Modus (Signal 120) mit 3-fachem Einsatz (v23, schwacher Kandidat, 24.10.2026)

Ursache des kleinen Einsatzes: NFI startet im Grind-Modus mit Faktor 0,2 auf den Grundeinsatz (20 % Konto bei 5 Slots)
= 4 % Marge (Top-Signale 29,7 %, Rebuy 5 %). `NFI_KF_V23_Grind3`: Faktor 3 -> ca. 12 % Marge. Gewinn %/Drawdown %:

| | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| v13 | 64,1/0 | 59,2/4,3 | 52,3/12,0 | 243,7/6,2 | 1607,7/6,3 | 60,2/6,7 | 938,1/10,8 | 259,2/5,2 |
| Grind x3 | 64,1/0 | 59,2/4,3 | 57,2/12,0 | 257,5/6,2 | 1741,6/6,3 | 68,0/6,7 | 1015,0/10,8 | 237,7/11,2 |

Risiko: max MtM-DD 51,2 % (51,3), Trades < -50 %: 2 (2), < -80 %: 1 (1), MC-DD 95 % 20,3 (19,6), Summe Beitrag 882 (868).
H2-Rueckgang durch Platzvergabe: Am 04.06.2026 belegten groessere Grind-Positionen (AVAX, ARB) Slots, danach wurde ein
SUSHI-145-Trade eroeffnet (-1599 USD). Gebuehren-Stresstest (doppelte Gebuehren), Gewinn %/DD %:
H2 223,6/11,1 (v13 244,1/5,3), H1 990,5/10,9 (913,9/10,9) -> kein Kippen wie bei Rebuy 2x/3x.
Fazit: kleiner Vorteil (+5-8 % Gewinn in 5 von 8 Fenstern, -8 % in H2), Risiko unveraendert; nur ein Wert (x3) getestet, nicht gesucht.
Praktisch fuer ein 400-USD-Konto: Marge 12 % (ca. 48 USD) statt 4 % (ca. 16 USD) liegt eher ueber der Mindestordergroesse.

## Drawdown: Positionsgroesse global und LossGate (v24, 25.10.2026)

`NFI_KF_V24_Scale75/50` (alle Erst-Entries x0,75 bzw. x0,5), `NFI_KF_V24_LossGate2` (keine neuen Erst-Entries, solange
>= 2 offene Positionen mehr als 15 % Margenverlust haben). Gewinn %/MtM-DD %:

| | W2c | W4a | W3 | H1 | H2 | max MtM-DD | Mittel MtM-DD |
|---|---|---|---|---|---|---|---|
| v13 | 52,3/47,8 | 243,7/41,7 | 1607,7/51,3 | 938,1/50,9 | 259,2/19,4 | 51,3 | 31,1 |
| Scale75 | 45,1/40,2 | 181,5/34,7 | 1009,9/47,1 | 510,3/41,4 | 163,2/14,7 | 47,1 | 25,8 |
| Scale50 | 31,3/27,5 | 102,6/24,3 | 441,1/38,2 | 258,1/28,0 | 93,2/9,9 | 38,2 | 18,4 |
| LossGate2 | 46,6/47,8 | 195,7/42,0 | 1206,2/46,2 | 888,1/50,9 | 220,2/19,4 | 50,9 | 30,5 |

Gewinn/Drawdown (H1): v13 18,4; Scale75 12,3; Scale50 9,2 -> Verkleinern senkt den Gewinn (Zinseszins) staerker als den
Drawdown. LossGate2 laesst den Drawdown fast unveraendert (50,9) und kostet 5-25 % Gewinn. Beide verworfen als
Verbesserung; Scale ist nur ein Regler fuer wen weniger Risiko wichtiger ist als Gewinn.

## Signal 141: Verlauf der Trades (v13, `SIGNAL=141 tools/trades145.py`, 25.10.2026)

98 Trades (7 Fenster), 96 Gewinner (Median +5,3 %, 3,2 h), 2 Verlierer: ZEC 01.12.25 (-20,9 %, 84 h, 7 Nachkaeufe,
-9143 USD) und LDO 03.02.25 (-10,9 %, -2084 USD). Tiefster Stand: 60 Trades bis -10 %, 27 bis -25 %, 8 bis -50 %
(alle im Plus), 3 darunter (DOGE 12.04.24 -56 % endet +0,4 %, ZEC -72 %, LDO -65 %). Summe Gewinn 74.468 USD, groesster
Einzelverlust frisst ca. 12 % davon. Beste Trades: AXS +25 %, XMR +19 %, ONDO +25 % (ROI-Deckel ca. 25 %).
Grafiken: `docs/img/out141_*.png`.

## Zeitstopp: Trades nach X Stunden schliessen? (v13, `tools/timestop.py`, 29.10.2026)

Simulation auf den 471 Trades (7 Fenster): Wert der Position nach X h (5m-Schlusskurs, Gebuehren 0,05 % je Seite,
ohne Funding) statt des echten Ausstiegs; + = besser als heute. Summe in % vom Kontostand bei Eroeffnung
(heutiger Gesamtbeitrag 868):

| Frist | betroffene Trades | alle schliessen | nur die im Minus schliessen |
|---|---|---|---|
| 12 h | 104 | -142,6 | -128,7 |
| 24 h | 57 | -79,4 | -74,7 |
| 48 h | 27 | -30,7 | -31,6 |
| 72 h | 18 | -18,8 | -18,8 |
| 120 h | 11 | -10,0 | -10,0 |

Bei 24 h verbessern sich die 16 Verlierer (> 24 h) um 15 Punkte (-91,0 -> -75,8), aber die 41 Gewinner > 24 h verlieren
94 Punkte (+42,4 -> -52,0): Sie sind nach 24 h noch tief im Minus und erholen sich (DOGE 141 -55 % -> +2,4 %, EGLD,
INJ, WLD, FET). Es gibt keine Frist, die netto etwas bringt, auch 5 Tage nicht (alle 6 Trades > 7 Tage enden zwar
im Verlust, aber ein Stopp nach 5 Tagen waere trotzdem schlechter als halten). Verworfen.

## Zusatzsignale einschalten (v25, alle verworfen, 29.10.2026)

Idee: Slots sind meist frei (Trades median 3 h), Signale sind der Engpass. NFI-Signale, die standardmaessig aus sind:
Gewinn %/Drawdown %/Trades (v13: H2 259,2/5,2/77, W3 1607,7/6,3/125):

| | H2 | W3 |
|---|---|---|
| Signale 7-11 (`NFI_KF_V25_Exp7to11`) | -80,8/96,6/589 | nicht gelaufen |
| Signal 105 Rapid (`_Rapid105`) | 141,3/64,9/313 | -93,0/99,0/427 |
| Signal 121 BTC (`_Btc121`) | 38,1/24,4/340 | abgebrochen |

Alle loesen 4-7x mehr Trades aus, die im Median laenger laufen und oefter verlieren; die Marge ist ausgelastet,
die Top-Signale finden keinen freien Slot mehr. Die Signale sind zu Recht aus. Verworfen.

## Update-Paket v23 (Grind x3) vorbereitet (29.10.2026)

`deploy/nfi_v23_update.py`: haengt `NFI_KF_V23_Grind3` an die Strategie-Datei an, stellt `--strategy` in der
`docker-compose.yml` von `NFI_KF_V13` auf `NFI_KF_V23_Grind3`, legt Backups `*.vorv23` an, fasst `config.json` und
Datenbank nicht an. Lokal gegen einen simulierten Serverstand getestet (zweimal ausgefuehrt, Klasse nur einmal,
`_scale_for("120") = 3.0`, 141-145/Rebuy unveraendert). Noch nicht auf dem Server eingespielt.

## Anatomie der Drawdown-Tiefpunkte (`tools/troughs.py`, 29.10.2026)

An allen vier Tiefpunkten (13.04.24, 20.12.24, 03.02.25, 10.10.25; BTC 8-11 % unter 24h-Hoch) wurden alle Slots
innerhalb von 20-30 min im fallenden Markt gefuellt (je 20-48 % Marge), Konto unrealisiert -41 bis -51 %. Die
meisten dieser Positionen enden im Plus (HYPE 10.10.25 +50 %). Der Drawdown ist also "alles gleichzeitig am Anfang
des Falls gekauft", nicht schlechte Trades.

## Crash-Staffel (v26, verworfen)

Erlaubte Zahl frischer Positionen (letzte 2 h) waechst mit BTC-Abstand zum 24h-Hoch (ab 3 %, je Stufe +1).
Gewinn %, Crash-Fenster:

| | W2c | W4a | W3 | H1 | max MtM-DD |
|---|---|---|---|---|---|
| v13 | 52,3 | 243,7 | 1607,7 | 938,1 | 51,3 |
| Stufe 1,5 % | 54,0 | 202,6 | 1161,3 | 864,8 | 50,9 |
| Stufe 2 % | 52,1 | 195,5 | 1135,0 | 579,4 | 50,9 |
| Stufe 3 % | 35,0 | - | - | 701,3 | - |

Beim 10.10.25 faellt BTC in 1 h fast 11 %, die Staffel erlaubt sofort 4 Positionen; blockiert werden vor allem
spaetere Kaeufe in der Erholung (die profitabelsten). Drawdown kaum besser, W3 -28 bis -30 %. Verworfen.

## Crash-Limit tiefer (v27, nicht belastbar -> verworfen, 29.10.2026)

Im akuten Crash Erst-Entries als Limit 1,5/3/5 % unter dem vorgeschlagenen Kurs (`NFI_KF_V27_CrashDip15/30/50`).
5m-Backtest Crash-Fenster, Gewinn %/MtM-DD %: v13 W2c 52,3/47,8, W3 1607,7/51,3, H1 938,1/50,9; Dip15 75,6/42,4,
1676,8/41,7, 406,2/30,0; Dip30 68,8/41,9, 1772,7/41,7, 469,2/30,1; Dip50 60,2/41,9, 1444,8/42,2, 566,0/30,2.

**Artefakt:** Die tieferen Limits werden im 5m-Backtest in derselben Kerze gefuellt und sofort zum Eroeffnungskurs
der Kerze wieder verkauft (Dauer 0, z. B. HYPE 10.10.25 +4,3 % statt +50 % bei v13) - real unmoeglich.

**Gegenprobe mit 1m-Detail** (`tools/runcrash.sh`, nur 10.-13.10.2025, 1m-Kerzen aller 86 Coins in `data_d1`):

| 10.-13.10.25, Start 10.000 USD | nur 5m | mit 1m-Detail |
|---|---|---|
| v13 | 293,6 % | 440,9 % |
| Dip 1,5 % | 129,7 % | 331,1 % |
| Dip 3 % | 157,3 % | 334,5 % |

Mit realistischer Simulation kostet das tiefere Limit am Crash-Tag rund ein Viertel des Gewinns. Der MtM-Drawdown
(22 statt 51 %) ist bei 1m-Detail nicht sauber messbar (mtm.py nutzt 5m-Tiefs, Positionen laufen nur 1-4 min).
Verworfen. Nebenbefund: Crash-Fenster reagieren stark auf die Simulationsgenauigkeit (v13 294 vs 441 % am
selben Tag); die Crash-Gewinne im 5m-Backtest sind entsprechend unsicher.

## Grind x3 an den vier Crash-Tagen mit 1m-Detail (30.10.2026)

`tools/runcrash.sh`, je 3-4 Tage ab leerem Konto (10.000 USD), 1m-Kerzen aller 86 Coins (`data_d1`..`data_d4`).
Gewinn %/Drawdown %:

| Crash | v13 1m-Detail | Grind x3 1m-Detail | v13 nur 5m | Grind x3 nur 5m |
|---|---|---|---|---|
| 12.-16.04.2024 | -16,5/34,7 | -16,7/34,7 | -44,7/53,4 | -45,6/53,4 |
| 19.-22.12.2024 | -1,1/17,8 | -3,5/19,8 | 8,7/7,9 | 6,2/10,0 |
| 02.-05.02.2025 | 64,7/0,5 | 67,2/0,5 | 63,8/10,0 | 60,1/10,1 |
| 10.-13.10.2025 | 440,9/1,6 | 443,9/1,6 | 293,6/2,3 | 295,8/2,3 |

Grind x3 ist an Crash-Tagen praktisch neutral (-2,4 bis +3,1 Punkte), das Crash-Risiko steigt nicht. Der
Vorteil aus dem 5m-Backtest (+5-8 % in 5 von 8 Fenstern) entsteht in normalen Phasen und ist mit 1m-Detail
nicht nachgerechnet (dafuer fehlen 1m-Daten fuer ganze Fenster). Nebenbefund: Der 5m-Backtest liegt an
Crash-Tagen in beide Richtungen deutlich daneben (13.04.24: -45 % statt -17 %; 10.10.25: 294 % statt 441 %).

## Trades am Anfang im Minus (v13, `tools/underwater.py`, 30.10.2026)

471 Trades: 36 % nach der ersten 5m-Kerze im Minus, 28 % nach 1 h. Der Kurs faellt nach dem Einstieg median noch
1,8 % (25 %: > 4,4 %, 10 %: > 7,5 %). Trotzdem erstmals im Plus: sofort 354 Trades (97 % Gewinner), < 1 h 81 (95 %),
1-6 h 25 (88 %), 6-24 h 5 (60 %), > 24 h 6 (50 %, Ergebnis median -5,9 %). Rebuy startet am haeufigsten im Minus (49 %).

## Einstieg bestaetigen (v28, verworfen)

Signal eine bzw. zwei Kerzen aufschieben, nur kaufen wenn danach hoeher geschlossen (`NFI_KF_V28_Confirm1/2`).
Gewinn %/Drawdown %:

| | W3 | Val | H1 | H2 |
|---|---|---|---|---|
| v13 | 1607,7/6,3 | 60,2/6,7 | 938,1/10,8 | 259,2/5,2 |
| 1 Kerze | 275,4/52,4 | 47,4/7,5 | 80,7/24,0 | 125,8/13,2 |
| 2 Kerzen | 124,4/70,5 | 25,4/7,1 | 51,0/41,2 | 26,0/34,6 |

Die NFI-Signale treffen den Dip; wer wartet, verpasst die sofortigen Gewinner und kauft die anderen teurer.
Gewinn bricht ein, Drawdown steigt massiv. Verworfen.

## Live-Stand 30.10.2026

`NFI_KF_V23_Grind3` laeuft live seit 30.10.2026 16:15 UTC (Log: "Using resolved strategy NFI_KF_V23_Grind3").
Eingespielt mit `deploy/nfi_v23_update.py`, Backups `*.vorv23` auf dem Server. Offene Trades beim Wechsel:
WLD 145 (3x), XMR 64 (4x). SAND (v8, 4x) wurde am 29./30.10. an der Boerse liquidiert und aus der Bot-Datenbank
geloescht (freqtrade erkennt Liquidationen live nicht; Verlust nur im Kontostand, nicht in /profit).
Live-Trades 1-11 passen zum Backtest: 8 von 8 abgeschlossenen im Plus, Hebel je Signal wie vorgesehen.

## Live-Pruefung aller Trades und Logs (30.10.2026)

Trades 1-11 und 28 Orders: Hebel je Signal korrekt, Positionsgroessen wie vorgesehen (Top 30 %, 145 20 %, Grind 4 %,
Rebuy 5 % Marge), fast nur Maker-Gebuehren (0,02 %), Fuellung in Sekunden, Grind/Derisk-Ablaeufe wie vorgesehen.
Hinweise: 5 Slots x 30 % Marge > 100 % Konto (4. Top-Position bekommt nur den Rest, z. B. BNB 68 statt 124 USD);
`liquidation_price` ist bei Kraken Futures immer None (Bot kennt keine Liquidationspreise).

**Fehler im Log:** `TypeError ... NoneType * float` in NFIs `check_exit_timeout` (und gleich gebaut
`check_entry_timeout`): Kraken Futures liefert `order.price = None`, NFI rechnet `order.price * 0.97`. Folge: NFIs
Regel "Order abbrechen, wenn Kurs > 3 % weggelaufen" greift nie; der normale 10-min-Timeout funktioniert.
Fix `deploy/nfi_v23f_update.py` (Klasse `NFI_KF_V23F` = v23 + `_OrderTimeoutFixMixin`, nimmt `ft_price`),
lokal mit simuliertem Serverstand und Kraken-artigen Orders getestet. Ausserdem: Kraken-API 503/502 am 30.10.
08:04 und 09:54 (voruebergehend, freqtrade wiederholt selbst).

**Live seit 30.10.2026 16:25 UTC: `NFI_KF_V23F`** (v23 Grind x3 + Timeout-Fix), Log ohne Fehler beim Start.
Backups auf dem Server: `*.vorv23` (Stand v13) und `*.vorv23f` (Stand v23).

## Recherche NFI-GitHub/Foren (30.10.2026)

- Live-NFI v18.0.61, aktuell v18.0.181 (367 X8-Commits, v. a. neue Signal-Schutzfilter, near-liquidation de-risk PR #1464).
  Test v23 mit neuer NFI (`sd_new`, `SPATH=sd_new tools/run8.sh`): W1 59,9 (64,1), W2 59,2 (59,2), W2c 69,1 (57,2),
  W4a 249,5 (257,5), W3 1814,3 (1741,6), Val 60,5 (68,0), H1 1003,7 (1015,0), H2 236,7/7,3 (237,7/11,2). Kein klarer
  Vorteil, kein Umstieg.
- Issue #1035: NFI-Schwellen sind auf 3x ausgelegt. Issue #1038: Liquidation ist der letzte Stop. Issue #1036:
  Derisk und Grind koennen sich gegenseitig aufheben.
- **Liquidationspreis:** Der Backtest setzt ihn (freqtrade rechnet aus Krakens Margin-Stufen, 4x ca. -22 bis -24 %
  Kurs, 3x ca. -31 bis -33 %), live liefert Kraken None. NFIs Logik nahe der Liquidation wirkt also nur im Backtest.
  Fix `deploy/nfi_v23l_update.py` (`NFI_KF_V23L` = v23F + `_LiqAwareMixin`: berechnet den Preis live wie der
  Backtest, Telegram-Warnung bei < 10 % Abstand, je Trade hoechstens alle 6 h). Lokal getestet.

## 3x Hebel fuer alle (v29, verworfen)

| Gewinn %/DD % | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| v23 | 64,1/0 | 59,2/4,3 | 57,2/12,0 | 257,5/6,2 | 1741,6/6,3 | 68,0/6,7 | 1015,0/10,8 | 237,7/11,2 |
| 3x gleicher Positionswert (`Lev3Eq`) | 65,8/0 | 56,6/4,3 | 46,2/12,0 | 218,2/7,3 | 1309,0/6,4 | 57,1/7,0 | 943,0/11,7 | 280,7/10,3 |
| 3x wie NFI (`Lev3Nat`) | 41,5/0 | 47,0/3,5 | 62,8/8,9 | 192,3/0 | 1069,8/6,4 | 46,0/7,8 | 569,4/10,8 | 177,3/6,1 |

Risiko: max/Mittel MtM-DD v23 51,2/32,1 (Lauf 24.10.), Lev3Eq 50,9/30,4, Lev3Nat 45,0/26,3. Trades < -50/-80 %, Liquidationen:
v23 2/1/0, Lev3Eq 1/1/1, Lev3Nat 3/2/1. MC-DD 95 %: 20,3 / 20,4 / 17,6.
Lev3Eq: mehr Marge je Trade, weniger Kapital fuer weitere Signale, Risiko gleich. Lev3Nat: wirkt wie kleinere Positionen
(aehnlich Scale75), dazu spaeteres Derisk -> mehr tiefe Verluste. Der gemischte Hebel von v23 bleibt besser.

Neue NFI v18.0.181 mit v23, Risiko: max/Mittel MtM-DD 51,3/32,5 (alte NFI 51,2/32,1), Trades < -50/-80 % 2/1,
Liquidationen 0, MC-DD 95 % 19,8 (20,3), Summe Beitrag 886 (882) -> praktisch gleich, kein Umstieg.
Hinweis: mtm.py/risk.py nehmen je Fenster den letzten passenden Lauf ab dem Praefix; bei mehreren Laeufen derselben
Strategie (alte/neue NFI) `BEFORE` setzen bzw. Praefix eng waehlen.

**Live seit 30.10.2026 18:06 UTC: `NFI_KF_V23L`** (v23F + selbst berechneter Liquidationspreis + Telegram-Warnung).
Backups auf dem Server: `*.vorv23` (v13), `*.vorv23f` (v23), `*.vorv23l` (v23F).

## Opt-in-Funktionen der neuen NFI v18.0.181 (v31, alle verworfen, 30.10.2026)

Getestet mit v23 auf der neuen NFI (`sd_new`, Klassen in `strategies/NFI_KF_Variants_newNFI.py`). Gewinn %/DD %,
nur Fenster mit Unterschied (sonst identisch zur Basis):

| | W2c | W3 | H1 | H2 |
|---|---|---|---|---|
| v23 neue NFI (Basis) | 69,1/12,0 | 1814,3/6,3 | 1003,7/10,8 | 236,7/7,3 |
| CapGate (keine Nachkaeufe bei 4h-Kapitulation) | 66,2/13,4 | 1939,8/8,6 | 1015,9/9,8 | = |
| GrindPre (Nachkaeufe vor Derisk) | = | 1824,5/6,5 | = | 246,5/10,2 |
| InclBad (Bad-Trade-Exit fuer Restpositionen) | = | = | = | = |
| DeriskHold (kein Derisk bei intaktem Tagestrend) | 65,0/12,0 | 2053,1/5,9 | 891,7/18,8 | 239,4/7,8 |

Keine Option ist klar besser: CapGate und GrindPre greifen selten und gemischt, InclBad nie, DeriskHold wie
die eigene fruehere DeriskHold-Idee (H1-Drawdown 18,8 statt 10,8 %). Nichts davon in die alte NFI uebernommen.
Live bleibt alte NFI (v18.0.61).

Hinweis Testumgebung: freqtrade ignoriert `datadir` in der Config; fuer Spot liegt `user_data/data/kraken` als Link auf
`data_spot` (Futures-Kerzen als Spot-Ersatz, `user_data/config_spot.json`, `CFG=... tools/run8.sh`).

## NFI auf Spot (Kraken, alte NFI v18.0.61 unveraendert, 30.10.2026)

83 der 86 Coins als Spot-Paare (/USD), 5 Slots, 10.000 USD, ohne Hebel. Kraken-Futures-Kerzen als Spot-Ersatz
(Kraken-Spot-API liefert nur 720 Kerzen, Binance aus dieser Umgebung gesperrt). Gewinn %/Drawdown %:

| | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| Futures v23 (live) | 64,1/0 | 59,2/4,3 | 57,2/12,0 | 257,5/6,2 | 1741,6/6,3 | 68,0/6,7 | 1015,0/10,8 | 237,7/11,2 |
| Spot, Kraken-Gebuehr 0,25 % | 6,2/0 | 6,4/2,5 | -9,3/14,2 | 23,2/4,6 | 34,6/20,0 | 7,3/3,6 | 4,1/28,5 | 16,1/5,0 |
| Spot, Gebuehr 0,1 % | 7,3/0 | 7,1/2,4 | 3,0/5,5 | 25,6/4,0 | 83,8/7,1 | 7,8/2,2 | 27,1/13,9 | 18,4/4,5 |

Spot bringt einen Bruchteil des Futures-Gewinns (kein Hebel, Trades laufen 2-7 Tage), bei Kraken-Spot-Gebuehren in
Crash-Fenstern sogar Verlust bzw. 28,5 % Drawdown. Fuer dieses Konto kein Wechsel. Config-Vorlage ohne Schluessel:
`backtest-template-spot.json`.

## Deckel fuer langsame Signale / ohne Rebuy auf v23 (v32, verworfen, 31.10.2026)

Langsame Signale = 145, Rebuy 61-68, Quick 41-53 (live WLD 145, XMR 64, SAND 145). Gewinn %/DD %:

| | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| v23 | 64,1/0 | 59,2/4,3 | 57,2/12,0 | 257,5/6,2 | 1741,6/6,3 | 68,0/6,7 | 1015,0/10,8 | 237,7/11,2 |
| WeakCap1 (max 1 gleichzeitig) | 68,0/0 | 59,2/4,3 | 60,4/10,8 | 234,4/6,2 | 1719,9/6,3 | 56,9/6,4 | 896,0/10,8 | 304,2/5,9 |
| WeakCap2 (max 2) | 64,1/0 | 59,2/4,3 | 57,2/12,0 | 249,4/6,2 | 1659,0/6,4 | 68,0/6,7 | 979,2/10,8 | 275,0/5,1 |
| ohne Rebuy | 61,5/0 | 65,0/4,3 | 55,3/12,0 | 236,8/6,2 | 1606,0/6,3 | 75,1/0,3 | 989,8/10,8 | 265,6/10,3 |

Risiko (7 Fenster): Trades < -50 % v23 2, WeakCap1 3, WeakCap2 2, ohne Rebuy 0 (schlechtester -49 % statt -97 %);
MC-DD 95 % 20,3 / 19,0 / 19,1 / 19,3; Summe Beitrag 882 / 890 / 887 / 885; max MtM-DD ueberall ca. 51 %.
Gebuehren-Stress (0,1 %) ohne Rebuy: H2 182,3/18,9 (v23 223,6/11,1), H1 955,8/10,9 (990,5/10,9), W3 1554,4/6,3.
Ohne Rebuy kippt in H2 bei doppelten Gebuehren (Drawdown 18,9 %) wie schon frueher -> nicht robust. Verworfen.

## Fremde Freqtrade-Strategien (Freqle-Top-Liste), 1x Hebel, Kraken Futures (31.10.2026)

Quellen: E0V1E (TheoBrigitte/freqtrade, strategies/e0v1e), NotAnotherSMAOffsetStrategyHO (davidzr/freqtrade-strategies,
letzter Commit 11/2023), NASOSv4_SMA und BinClucMadSMA (remiotore/ccxt-freqtrade). Nicht im Repo (fremder Code);
fuer freqtrade 2026.8 angepasst: veraltete Namen (sell->exit, buy->enter_long, populate_buy/sell_trend,
order_time_in_force buy/sell -> entry/exit), np.NAN -> np.nan, bool-Spalten in BinClucMadSMA als 0 statt False.
Logik unveraendert. Config `backtest-template-ext.json` (price_side "other", wegen Market-Orders).

| Gewinn %/DD % | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| v23 (live, 3-4x) | 64,1/0 | 59,2/4,3 | 57,2/12,0 | 257,5/6,2 | 1741,6/6,3 | 68,0/6,7 | 1015,0/10,8 | 237,7/11,2 |
| NotAnotherSMAOffsetHO | 105,2/11,7 | 157,3/6,0 | 54,0/9,6 | 89,1/7,1 | 59,4/15,6 | 54,5/4,8 | 1094,9/7,1 | 110,7/6,9 |
| NASOSv4_SMA | 259,5/24,6 | 370,9/10,5 | 93,2/18,8 | 239,8/13,6 | 217,4/34,4 | 179,7/21,0 | 293,2/18,5 | 314,2/22,3 |
| E0V1E | 48,4/13,1 | 93,3/1,9 | 34,9/5,9 | 131,5/1,5 | 178,6/3,5 | 25,2/2,4 | 168,0/7,8 | 62,2/3,2 |
| BinClucMadSMA | 16,6/18,9 | 37,7/20,0 | 47,5/11,8 | 66,4/18,5 | 16,1/41,6 | 12,3/27,1 | 51,5/22,3 | 178,1/12,4 |

Risiko (max/Mittel MtM-DD, MC-DD 95 %, Summe Beitrag, schlechtester Trade): v23 51,2/32,1, 20,3, 882, -97 %;
NotAnotherSMA 29,2/17,2, 16,5, 674, -48 %; NASOS 46,8/26,4, 28,6, 902, -46 %; E0V1E 34,8/15,9, 10,9, 415, -37 %;
BinCluc 44,9/28,3, 31,0, 281, -37 %.

Gebuehren-Stress (0,1 %): NotAnotherSMA 89,9/141,4/50,0/80,0/45,3/52,2/908,4/95,7 (DD kaum hoeher), NASOS
202,8/315,0/81,6/185,0/160,2/140,5/188,9/192,2 -> beide stabil.

1m-Detail an Crash-Tagen (Gewinn %, 10.000 USD, mit 1m / nur 5m): NotAnotherSMA 13.04.24 -6,5/-8,3, 20.12.24 7,7/7,5,
03.02.25 -5,7/-2,3, 10.10.25 259,2/367,8; NASOS -7,9/1,1, 2,9/2,3, 12,7/10,2, 97,0/66,5 (v23: -16,7/-45,6, -3,5/6,2,
67,2/60,1, 443,9/295,8). H1 ist bei allen stark vom 10.10.2025 gepraegt.

Aufteilung des Kapitals v23 + NotAnotherSMA (zwei Konten, `tools/portfolio.py`), Gewinn %/MtM-DD %:

| v23-Anteil | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 | max DD | Mittel DD |
|---|---|---|---|---|---|---|---|---|---|---|
| 100 % | 64,1/9,6 | 59,2/14,2 | 57,2/49,1 | 257,5/41,6 | 1741,6/51,2 | 68,0/14,1 | 1015,0/50,9 | 237,7/26,5 | 51,2 | 32,1 |
| 70 % | 76,5/6,5 | 88,6/9,0 | 56,2/40,2 | 207,0/34,3 | 1236,9/48,2 | 63,9/10,5 | 1038,9/40,9 | 199,6/18,9 | 48,2 | 26,1 |
| 50 % | 84,7/10,8 | 108,2/7,5 | 55,6/34,3 | 173,3/28,0 | 900,5/45,1 | 61,3/7,9 | 1054,9/34,8 | 174,2/14,9 | 45,1 | 22,9 |
| 30 % | 92,9/15,0 | 127,9/7,5 | 54,9/28,7 | 139,6/20,0 | 564,0/40,4 | 58,6/5,8 | 1070,9/29,0 | 148,8/11,0 | 40,4 | 19,7 |
| 0 % | 105,2/23,4 | 157,3/10,5 | 54,0/23,0 | 89,1/11,2 | 59,4/29,2 | 54,5/5,9 | 1094,9/23,8 | 110,7/10,8 | 29,2 | 17,2 |

Bewertung: NotAnotherSMAOffsetHO ist der erste Kandidat, der in ungesehenen Fenstern (Val/H1/H2, nach Commit 11/2023)
mit v23 mithaelt bei etwa halbem Drawdown. Empfehlung: erst Dry-Run (Papierhandel) parallel zum Live-Bot.

## NotAnotherSMAOffset optimieren (31.10.2026)

Varianten (in der lokalen Kopie angehaengt): 2x Hebel mit auf Kursbewegung umgerechneten ROI/Stop/Trailing, Stop -20 %,
ohne Trailing-Stop, 8 statt 5 Slots. Gewinn %/DD % (Auswahl auf W1-W3, Pruefung auf Val/H1/H2):

| | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| Basis 1x | 105,2/11,7 | 157,3/6,0 | 54,0/9,6 | 89,1/7,1 | 59,4/15,6 | 54,5/4,8 | 1094,9/7,1 | 110,7/6,9 |
| 2x | 460,2/21,2 | 623,9/11,9 | 145,4/19,0 | 259,9/14,0 | 137,9/33,8 | 156,8/9,5 | 22754,0/12,9 | 402,4/13,6 |
| Stop -20 % | 97,1/16,1 | 159,7/4,1 | 50,0/12,1 | 87,5/7,9 | 122,2/8,4 | 54,0/5,1 | 970,2/11,1 | 106,3/6,3 |
| ohne Trailing | 138,8/14,1 | 169,2/7,9 | 68,2/7,7 | 99,0/7,1 | 55,5/22,3 | 55,1/7,0 | 508,0/7,2 | 137,2/7,4 |
| 8 Slots | 80,5/9,2 | 109,7/3,8 | 35,8/8,3 | 62,0/4,4 | 43,9/10,2 | 39,3/3,0 | 599,6/3,7 | 66,8/4,3 |

Risiko (max/Mittel MtM-DD, Trades < -50 %, schlechtester, MC-DD 95 %, Summe Beitrag): Basis 29,2/17,2, 0, -48 %, 16,5,
674; 2x 58,9/35,0, 7, -96 %, 30,7, 1589; Stop -20 % 36,1/18,3, 0, -29 %, 15,6, 696; ohne Trailing 39,4/20,0, 0, -48 %,
17,6, 612; 8 Slots 27,7/15,7, 0, -48 %, 10,5, 501.
Bewertung: 2x verdoppelt das Risiko (max MtM-DD 59 %, ein Trade -96 %), H1 durch den 10.10.2025 aufgeblaeht -> nein.
Stop -20 % und ohne Trailing sind Abwaegungen ohne klaren Sieger; ohne Trailing ist in 6 von 8 Fenstern besser und
haengt weniger am Trailing-Artefakt, verliert aber H1 (10.10.25). 8 Slots = nur kleinere Positionen.
Empfehlung: Basis 1x unveraendert in den Dry-Run; ohne Trailing als Vergleich beobachten.

NASMAO mit 1,5x (ROI/Stop/Trailing auf gleiche Kursbewegung, Stop -52,5 % Marge = -35 % Kurs, Liquidation erst
ca. -64 %): W1 242,2/16,6, W2 338,1/9,0, W2c 95,9/14,3, W4a 160,8/10,6, W3 94,2/25,4, Val 98,6/7,1, H1 6322,9/10,2
(10.10.25 aufgeblaeht), H2 234,9/10,2. Max/Mittel MtM-DD 45,0/25,6, Trades < -50 % 5 (Stop-Ausloesungen, keine
< -80 %), schlechtester -72 %, MC-DD 95 % 23,7, Summe Beitrag 1148 (v23: 51,2/32,1, 2, -97 %, 20,3, 882).
Kandidat fuer den Dry-Run neben 1x.

NASMAO 1,5x weiter optimiert (Gewinn %/DD %):

| | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| 1,5x Basis | 242,2/16,6 | 338,1/9,0 | 95,9/14,3 | 160,8/10,6 | 94,2/25,4 | 98,6/7,1 | 6322,9/10,2 | 234,9/10,2 |
| Stop -20 % Kurs | 222,5/23,8 | 339,6/7,3 | 87,9/17,6 | 157,3/11,8 | 282,4/12,8 | 97,5/7,6 | 5062,3/16,1 | 222,8/9,6 |
| ohne Trailing | 262,1/20,8 | 336,6/11,8 | 115,8/11,5 | 177,9/10,5 | 89,5/32,3 | 92,3/10,4 | 1241,3/10,7 | 257,9/11,0 |
| Crash-Stopp BTC | 282,0/4,0 | 268,1/9,0 | 105,8/9,5 | 135,7/10,6 | 80,8/27,8 | 94,8/7,1 | 910,2/9,6 | 222,1/10,2 |
| Schutzregeln (Prot) | 237,3/11,5 | 345,4/9,0 | 100,4/9,2 | 158,7/10,6 | 85,4/27,6 | 106,6/7,1 | 366,5/25,9 | 215,9/10,2 |

Risiko (max/Mittel MtM-DD, Trades < -50 %, schlechtester, MC-DD 95 %, Summe Beitrag): Basis 45,0/25,6, 5, -72 %,
23,7, 1148; Stop -20 % 51,9/27,3, 0, -44 %, 21,9, 1201; ohne Trailing 57,6/29,4, 6, -72 %, 25,6, 913; Crash-Stopp
47,6/25,8, 5, -72 %, 24,5, 839; Prot 34,3/20,4, 5, -72 %, 24,2, 765.
Prot (Pause 12 h nach 3 Stops in 24 h, Pause bei > 15 % Konto-Drawdown in 24 h, 2 Kerzen Cooldown) senkt den
Drawdown deutlich und ist in W1-W4a/Val/H2 fast gleich; es verpasst vor allem den Rebound am 10.10.2025 (H1).

## Getrennte Coin-Listen NFI + NASMAO (31.10.2026)

Grund: Kraken Futures fuehrt je Coin nur eine Position pro Konto; zwei Bots im selben Coin stoeren sich. Regel-Aufteilung
(`docs/split_lists.json`): Liste A = 48 Coins der NFI-Top-Liste -> NFI, Liste B = 38 uebrige -> NASMAO.
Einzeln, Gewinn %/DD %: NFI(A) 47,4/0, 51,1/4,3, 63,6/9,6, 218,8/6,7, 1638,7/6,3, 59,9/0,3, 632,6/10,8, 232,1/5,1;
NASMAO 1x(B) 45,7/10,4, 118,2/6,0, 35,9/10,8, 73,2/3,5, 56,3/11,4, 37,6/4,8, 240,1/20,7, 99,6/4,6;
NASMAO 1,5x(B) 86,6/15,1, 221,4/9,0, 67,0/16,0, 131,1/5,1, 100,1/16,5, 67,9/7,1, 626,9/10,7, 198,1/6,8;
NASMAO 1,5x+Schutz(B) H1 100,3/44,5 (Schutzregeln auf Liste B nicht robust -> verworfen).

Kombination 50/50 (Gewinn % je Fenster W1..H2, max/Mittel MtM-DD):
- NFI(86) allein (heute): 64,1 / 59,2 / 57,2 / 257,5 / 1741,6 / 68,0 / 1015,0 / 237,7; 51,2 / 32,1
- NFI(A)+NASMAO 1x(B): 46,5 / 84,6 / 49,7 / 146,0 / 847,5 / 48,7 / 436,3 / 165,8; 43,9 / 20,9
- NFI(A)+NASMAO 1,5x(B): 67,0 / 136,3 / 65,3 / 175,0 / 869,4 / 63,9 / 629,8 / 215,1; 46,6 / 23,8
- zum Vergleich gleiche Coins (braucht Unterkonto) NFI(86)+NASMAO 1x(86): 84,7 / 108,2 / 55,6 / 173,3 / 900,5 / 61,3 /
  1054,9 / 174,2; 45,1 / 22,9
Fazit: Getrennte Listen funktionieren technisch, kosten aber mehr Gewinn als die Variante mit gemeinsamen Coins
(NASMAO ist auf den grossen Coins staerker). Bevorzugt: Unterkonto. NFI nur auf Liste A senkt allein schon den
Drawdown (48,9/27,0 statt 51,2/32,1), kostet aber H1 (633 statt 1015 %).

## NASMAO auf Kraken Spot (1x, 83 Coins, Futures-Kerzen als Spot-Ersatz, 31.10.2026)

Kraken Spot und Futures sind getrennte Konten -> kein Positionskonflikt mit dem NFI-Futures-Bot. Gewinn %/DD %:

| | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|
| NASMAO Futures 1x (0,05 %) | 105,2/11,7 | 157,3/6,0 | 54,0/9,6 | 89,1/7,1 | 59,4/15,6 | 54,5/4,8 | 1094,9/7,1 | 110,7/6,9 |
| Spot 0,40 % (Taker, Market-Orders) | 10,1/13,7 | 56,3/6,5 | 20,5/7,3 | 23,3/9,5 | -11,9/30,8 | 27,2/8,5 | 419,1/10,3 | 45,6/7,4 |
| Spot 0,25 % (Maker, nur mit Limit-Orders) | 29,9/12,7 | 81,9/6,3 | 30,0/6,6 | 39,2/8,5 | 6,6/25,5 | 38,0/8,2 | 525,5/8,4 | 66,8/6,9 |
| NFI Spot 0,25 % | 6,2/0 | 6,4/2,5 | -9,3/14,2 | 23,2/4,6 | 34,6/20,0 | 7,3/3,6 | 4,1/28,5 | 16,1/5,0 |

Spot-Gebuehren kosten 50-80 % des Futures-Gewinns; ohne Limit-Orders wird W3 negativ. Fuer die Kombination ist
NASMAO auf Futures (Unterkonto oder getrennte Coin-Listen) deutlich staerker. Config-Vorlage: `backtest-template-spot-ext.json`.

## NASMAO fuer Kraken Spot optimieren - Runde 1 (31.10.2026 nachts)

Spot, Limit-Orders (Maker 0,25 %), 83 Coins, Auswahl nur nach Trainingsfenstern W1-W3 (Summe Gewinn %), Pruefung Val/H1/H2.

| | W1 | W2 | W2c | W4a | W3 | Training-Summe | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|---|
| Basis | 29,9/12,7 | 81,9/6,3 | 30,0/6,6 | 39,2/8,5 | 6,6/25,5 | 187,6 | 38,0/8,2 | 525,5/8,4 | 66,8/6,9 |
| ROI deckt Gebuehren (+1 % statt 0 %) | 38,0/13,4 | 87,1/6,3 | 29,7/6,9 | 40,6/8,2 | 6,1/26,0 | 201,5 | 37,2/8,2 | 573,6/8,0 | 71,1/6,9 |
| Stop -20 % | 17,1/17,1 | 79,1/5,5 | 27,3/7,9 | 38,0/9,3 | 34,5/15,0 | 196,1 | 37,5/8,6 | 519,9/11,2 | 68,6/4,0 |
| tiefere Einstiege | 47,5/7,1 | 79,5/3,5 | 23,5/4,9 | 43,1/3,5 | 30,6/12,5 | 224,2 | 20,6/7,0 | 385,3/23,2 | 52,0/3,8 |
| ohne Trailing | 46,4/15,5 | 96,0/6,7 | 42,2/5,8 | 46,2/8,4 | 9,5/26,5 | 240,2 | 40,2/7,8 | 271,8/21,4 | 82,4/7,5 |
| Gewinnziele x1,5 (+ROI-Gebuehr) | 48,5/15,7 | 97,3/6,3 | 32,8/6,2 | 44,6/8,0 | 9,3/25,4 | 232,5 | 35,2/8,0 | 545,1/7,9 | 86,1/7,4 |

Training: ohne Trailing (240) vor Gewinnziele x1,5 (233) und tiefere Einstiege (224). Pruefung: Gewinnziele x1,5 haelt
(H1 545, H2 86), ohne Trailing und tiefere Einstiege verlieren H1 (Drawdown 21-23 %). Runde 1b: Coin-Sets fuer beide
Spitzenreiter; Runde 2: Kombinationen NASS_C1-C3.

### Runde 1b: Coin-Sets (Kraken Spot, Maker 0,25 %)

Sets nach festen Regeln (`docs/spot_coinsets.json`): A = NFI-Top-Liste (48), B = Rest (35), L = 20 Large Caps,
N = ohne Meme-Coins (77). Gewinn %/DD %, Trainingssumme W1-W3:

| Gewinnziele x1,5 | W1 | W2 | W2c | W4a | W3 | Summe | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|---|
| alle 83 | 48,5/15,7 | 97,3/6,3 | 32,8/6,2 | 44,6/8,0 | 9,3/25,4 | 232,5 | 35,2/8,0 | 545,1/7,9 | 86,1/7,4 |
| A NFI-Top | 48,1/9,4 | 56,8/3,0 | 6,0/6,3 | 25,4/5,8 | 8,8/13,3 | 145,1 | 23,9/0,9 | 216,7/16,5 | 8,2/7,4 |
| B Rest | 10,7/11,4 | 69,9/6,3 | 23,3/8,1 | 38,1/3,2 | 10,2/21,0 | 152,2 | 24,4/8,0 | 174,5/22,0 | 91,1/4,2 |
| L Large20 | 53,5/6,6 | 42,2/0,6 | -4,2/7,9 | 17,5/2,9 | 35,2/3,5 | 144,2 | 6,1/0,0 | 64,4/1,9 | 2,1/2,5 |
| N ohne Memes | 40,5/15,7 | 88,7/6,3 | 18,4/5,7 | 44,7/8,0 | 13,4/23,8 | 205,7 | 39,5/3,7 | 557,7/7,8 | 91,2/7,4 |

Ohne Trailing zeigt dasselbe Muster (alle 83: 240,2; N: 207,4; A: 156,4; B: 146,0; L: 131,5). Ergebnis: alle Coins
gewinnen im Training; weniger Coins = weniger gute Gelegenheiten. Large Caps sehr ruhig (max DD 7,9 %), aber wenig
Gewinn. Ohne Memes in der Pruefung minimal besser, im Training schlechter -> alle 83 Coins behalten.

### Runde 2 und 3 (Kraken Spot, Maker 0,25 %), 01.11.2026

| | W1 | W2 | W2c | W4a | W3 | Training | Val | H1 | H2 |
|---|---|---|---|---|---|---|---|---|---|
| x1,5 + ohne Trailing (C1) | 58,8/16,0 | 104,8/6,7 | 42,9/6,1 | 51,8/8,3 | 11,7/27,6 | 270,1 | 41,4/7,8 | 252,8/24,4 | 95,4/7,4 |
| x1,5 + tiefere Einstiege (C2) | 57,6/7,7 | 77,8/3,5 | 25,2/6,4 | 44,5/3,5 | 28,9/14,1 | 234,1 | 25,1/7,0 | 466,1/23,2 | 77,4/2,2 |
| x1,5 + beides (C3) | 67,2/10,4 | 93,4/3,5 | 39,9/4,9 | 48,2/3,7 | 28,7/16,9 | 277,4 | 27,6/7,0 | 188,4/23,9 | 71,4/7,0 |
| x1,5, 3 Slots | 83,4/19,8 | 126,2/10,5 | 51,9/7,9 | 50,4/12,2 | -8,5/42,1 | 303,2 | 48,9/13,2 | 1483,4/11,3 | 162,3/12,2 |
| x1,5, 8 Slots | 36,3/11,5 | 69,0/4,0 | 22,3/7,3 | 36,1/4,9 | 9,8/18,9 | 173,6 | 27,9/5,1 | 283,0/5,0 | 52,6/4,6 |

Kombinationen gewinnen das Training, fallen in Val/H1/H2 zurueck (Ueberanpassung). 3 Slots = groessere Positionen
(W3 -8,5 %, DD 42 %). Sieger: `NASS_Roi15` (Gewinnziele x1,5, letzte ROI-Stufe +1 %, Trailing-Offset 4,5 %), alle 83
Coins, 5 Slots, Limit-Orders.
Risiko (7 Fenster): Basis max/Mittel MtM-DD 38,8/19,8, MC-DD 95 % 19,6, Summe 429; NASS_Roi15 37,5/19,8, 19,2, 446;
C1 39,7/20,6, 20,4, 408. Kein Trade unter -48 %.
Gebuehren-Stress 0,40 % (falls Limit-Orders teils als Taker gefuellt): NASS_Roi15 23,0/16,9, 70,7/6,9, 22,1/7,2,
28,2/9,3, -11,5/31,5, 23,5/8,2, 397,0/8,2, 61,5/7,5 (W3 negativ, sonst im Plus, besser als Basis mit 0,40 %).

Kombination NFI-Futures (v23, 86 Coins) + NASMAO-Spot (NASS_Roi15), zwei getrennte Kraken-Konten (kein Konflikt),
Gewinn % W1..H2, max/Mittel MtM-DD:
- 100 % NFI: 64,1 / 59,2 / 57,2 / 257,5 / 1741,6 / 68,0 / 1015,0 / 237,7; 51,2 / 32,1
- 70/30: 59,4 / 70,6 / 49,9 / 193,6 / 1221,9 / 58,1 / 874,0 / 192,2; 49,3 / 27,1
- 50/50: 56,3 / 78,2 / 45,0 / 151,0 / 875,5 / 51,6 / 780,0 / 161,9; 47,3 / 24,3
- 0 % NFI (nur Spot): 48,5 / 97,3 / 32,8 / 44,6 / 9,3 / 35,2 / 545,1 / 86,1; 37,5 / 19,8
Vergleich 50/50 mit NASMAO auf Futures: gleiche Coins (Unterkonto) 45,1/22,9 bei H1 1054,9; getrennte Coin-Listen
NASMAO 1,5x 46,6/23,8 bei H1 629,8.
Fazit: Spot-Kombination senkt den Drawdown aehnlich wie die Futures-Varianten (Mittel 24 statt 32 %), bringt aber
weniger Gewinn; Vorteil: getrenntes Konto, keine Liquidation, keine Positionskonflikte, einfach umzusetzen.

## NASS_Roi15 auf echten OKX-Spotdaten (USDT, 78 Coins) – 01.11.2026
Daten: OKX 5m USDT (7 Coins ab 2022, Rest ab 18.03.2025), daher nur Val/H1/H2.
Gewinn % / Max-DD % (Trades):
| Gebuehr | Val | H1 | H2 |
|---|---|---|---|
| OKX 0,10 % | 24,3 / 6,1 (98) | 234,2 / 45,7 (286) | 11,3 / 10,1 (174) |
| OKX 0,25 % | 17,6 / 6,6 (98) | 176,6 / 48,0 (283) | 1,1 / 13,4 (173) |
| Kraken-Daten 0,10 % | 49,7 / 7,8 (152) | 786,6 / 7,6 (437) | 116,5 / 7,3 (258) |
| Kraken-Daten 0,25 % | 35,2 / 5,1 (165) | 545,1 (s.o.) | 86,1 |

Ursache H1-Drawdown: Crash 10.10.2025, auf OKX-Spot Dochte von -35 bis -72 % (PENGU -72, APE -65, ADA -53,
1INCH -43, ALGO -35, CVX -35; Stop-Loss ueberspringt die Kerze). In den Kraken-Futures-Kerzen gab es diese
Dochte nicht, die Strategie hatte dort am 10.10. nur kleine Gewinne/Verluste.
Wichtig: die "Kraken-Spot"-Tests liefen auf Kraken-FUTURES-Kerzen (Symlink). Echte Kraken-Spot-Kerzen koennen
am 10.10. aehnliche Dochte wie OKX haben -> Spot-Ergebnisse vermutlich zu optimistisch.
Auch ohne Crash (H2) deutlich schwaecher: weniger Signale (174 statt 258 Trades) -> Strategie reagiert stark
auf boersenspezifische Kursdaten. Fazit: 0,1 % Gebuehr gleicht das nicht aus; vor Spot-Live erst Test mit
echten Kraken-Spot-Daten (Trades-Download) noetig.

## Crash 10.10.2025 mit echten Kraken-Spot-Daten (Trades-Download 09.–12.10., 83 Coins)
Tiefster Kurs 10.10. 20:00–11.10. 02:00 gegen Eroeffnung: Kraken-Spot ≈ OKX, Futures viel milder,
z. B. DYDX -97/-57/-88, SUI -95/-38/-83, PENGU -79/-50/-80, APE -76/-54/-72 (Spot/Futures/OKX %).
-> Die bisherigen "Kraken-Spot"-Tests (Futures-Kerzen) haben den Crash deutlich unterschaetzt.
Hybrid-Daten (Futures-Kerzen, 09.–12.10. echte Spot-Kerzen, tools/hybrid.py), NASS_Roi15 H1:
0,10 %: 487,9 % / DD 7,6 % (vorher 786,6 / 7,6); 0,25 %: 406,0 % / DD 7,9 % (vorher 545,1).
Aber: Crash-Verluste 1INCH -35, APE -65, CFX -35, ADA -10 (= ca. -22 % des Kontos) werden im Backtest
durch 10 Kaeufe im Docht mit +43 % ROI ausgeglichen (+10.549 USD) – Fuellung am Kerzentief, unrealistisch.
Realistisch ist im H1-Fenster ein Drawdown von ca. 25–30 % zu erwarten (OKX: 46 %).

## NASMAO intensiv auf OKX-Spot (USDT, 0,10 %), Runden 1–3 – 01.11.2026
Gewinn % / Max-DD % (Val | H1 | H2):
- NASS_Roi15 (Basis): 24,3/6,1 | 234,2/45,7 | 11,3/10,1
- NASS_Base 24,0/4,9 | 162,0/46,9 | 15,8/8,5; NASS_SL20 23,7/5,2 | 186,5/44,0 | 14,6/8,5; Deep/C2/C3/NoTrail/C1 schwaecher
- Engere Stops allein wirkungslos (SL12 H1 DD 43,9): NASMAO-"Slippage-Schutz" (confirm_trade_exit, 3 Wiederholungen,
  -2 % gegen letzte Kerze) blockiert Stop-Verkaeufe im Crash -> Verkauf erst 2 Kerzen spaeter bei -65 %.
- BTC-Bremse (-3 %/60 min u. a.): H1 -22 bis -31 % (verhindert die Docht-Kaeufe, die im Backtest den Crash ausgleichen).
- StopFix (Stops nicht blockieren): H1 -48,8/70,1 – nach jedem Stop wird im fallenden Markt sofort nachgekauft (Kaskade).
- StopFix + Kaufpause nach 2 Stops/24 h fuer 12 h (StoplossGuard, --enable-protections):
  - Stop -35 %: 24,3/6,1 | -7,1/35,3 | 12,6/8,6
  - Stop -20 % (NASO_StopFix20Prot): 24,0/6,3 | 13,1/23,8 | 16,1/7,2
  - Stop -12 % (NASO_StopFix12Prot): 22,4/5,7 | 18,2/14,9 | 6,6/8,0
- H1 ohne Crash (12.10.25–15.03.26): Roi15 35,7/6,7; StopFix20Prot 40,2/6,7; StopFix12Prot 31,2/8,2.
Fazit: Die hohen H1-Gewinne (234 %) stammen fast nur aus Docht-Kaeufen im Crash (Backtest-Artefakt).
Realistisch auf OKX: ca. 3–5 % pro Monat bei 6–10 % DD im Normalbetrieb; Crash-Risiko mit StopFix20Prot
ca. 24 % statt 46 %. Favorit: NASO_StopFix20Prot. Naechster Schritt: alle 8 Fenster, sobald volle OKX-Historie geladen ist.

## NASMAO auf OKX-Spot, alle 8 Fenster (volle OKX-Historie ab 06/2022, 0,10 %, --enable-protections)
Gewinn % / Max-DD % (W1 | W2 | W2c | W4a | W3 | Val | H1 | H2):
- NASS_Roi15:         43,0/11,8 | 225,0/5,4 | 25,9/15,0 | 19,8/8,0 | 10,5/17,0 | 24,3/6,1 | 234,2/45,7 | 11,3/10,1
- NASO_StopFixProt:   43,1/11,9 | 223,2/5,4 | 25,9/15,0 | 18,8/8,0 |  7,9/17,0 | 24,3/6,1 |  -7,1/35,3 | 12,6/8,6
- NASO_StopFix20Prot: 22,5/20,1 | 214,9/5,3 |  0,6/22,3 | 10,1/13,3 | -17,6/29,2 | 24,0/6,3 | 13,1/23,8 | 16,1/7,2
- NASO_StopFix12Prot: 35,6/15,1 | 220,6/4,8 | -6,9/26,8 |  3,4/17,6 | -14,7/25,9 | 22,4/5,7 | 18,2/14,9 |  6,6/8,0
Vergleich Roi15 auf Kraken-Futures-Kerzen (0,10 %): 74,5 | 130,2 | 47,6 | 62,4 | 30,3 | 49,7 | 786,6 | 116,5.
Fazit: Engere Stops (-20/-12 %) helfen nur im Crash 10.10., schaden aber in normalen Dip-Phasen (W2c, W3, W4a) ->
Empfehlung von oben (StopFix20Prot) zurueckgezogen. Robustester Kompromiss: NASO_StopFixProt (Stop -35 % wird nicht
blockiert + Kaufpause nach 2 Stops) – sonst gleich wie Roi15, H1-Crash-DD 35 statt 46 %. Ohne Crash-Artefakt
ca. 2–4 % pro Monat, DD normal 6–17 %, im Crash 25–45 %. OKX-Ergebnisse fast ueberall deutlich unter Kraken-Futures-Kerzen.

## NASMAO auf OKX-Spot – Runden 4/5 (alle 8 Fenster, 0,10 %, Basis NASO_StopFixProt = SFP)
Signal-Analyse (Summe Trade-%): ewo1 in allen Fenstern positiv; ewo2 (RSI<25, tief ueberverkauft) sehr schwankend
(W2 +422, H1 -125 = Crash); ewolow klein.
Summe Gewinn % (8 Fenster) / max DD % / H1 (Crash) Gewinn/DD:
- SFP (Basis): 349 / 35,3 / -7/35
- SFP_NoEwo2 (ohne ewo2): 264 / 16,7 / 68/17
- SFP_Only1 (nur ewo1): 159 / 9,0 / 21/3
- SFP_Ewo2Half: 234 / 18,1; SFP_Ewo2Deep: 428 / 35,3; SFP_Roi20: 399 / 35,3; SFP_Block: 379 / 35,3; SFP_T48 = Basis
- max_open_trades 3/4/7/10 (Basis): Crash-DD bleibt 33–36 %
- SFP_Ewo2Max1 (max. 1 offener ewo2): 289 / 16,5 / 20/14; SFP_Ewo2Max2: 336 / 16,4 / 21/15
- SFP_NoEwo2Block: 276 / 16,7; SFP_NoEwo2Roi20 245 / 13,0; SFP_Ewo2DeepHalf 288 / 18,1; SFP_Ewo2Guard 260 / 35,3
- 3 Slots: SFP_Ewo2Max1 496 / 23,2; SFP_NoEwo2 1347 / 20,3 (H1 1009 % = Docht-Kaeufe, Artefakt)
Crash-Fenster 08.–13.10.2025, 5m vs. 1m-Detail (Gewinn/DD):
Roi15 +135/45,7 vs -6/53,6; SFP -35/35 vs -35/35; Ewo2Max1 -14/14 vs -14/14; Ewo2Max2 -14/15 vs -21/21;
NoEwo2 +30/15 vs +161/1 (Docht-Kaeufe, unzuverlaessig); Only1 -1/1 beide.
Fazit: Crash-Risiko kommt vom Signal ewo2. Empfehlung NASO-Spot OKX: SFP_Ewo2Max1 (Crash -14 % in 5m und 1m
stabil, normaler DD <=16,5 %). Vorsichtig: SFP_Only1 (DD 9 %, halber Gewinn). Ertrag zuletzt schwach
(Val/H2 ca. 1–2,5 % pro Monat), fruehere Fenster deutlich besser.

## Dry-Run-Paket NASMAO_OKX (01.11.2026)
- Strategie NASMAO_OKX = SFP_Ewo2Max1 (Backtest-Kontrolle identisch: Val 13,0/6,1, H2 5,2/11,2), zusaetzlich
  order_time_in_force GTC (OKX unterstuetzt in freqtrade kein IOC).
- Boerse MyOKX (EEA), Spot, 78 USDT-Paare (alle dort handelbar), dry_run_wallet 400 USDT, keine Schluessel.
- Installer nasmao_okx_dryrun_setup.py -> ~/nasmao-okx-dryrun, Container nasmao-okx-dryrun, eigene DB.
  (Installer enthaelt Fremdcode, daher nicht im Repo.)
- Bewertung nach 4–8 Wochen: >= 1–2 %/Monat, DD < 15 %, keine Fehler im Log.

## NASMAO auf Kraken Futures optimiert (Runden K1–K3, 01.11.2026)
Mixins: StopFix (Stop-Loss nicht vom Slippage-Schutz blockiert), Prot (Kaufpause 12 h nach 2 Stops), E2M2 (max. 2 offene
ewo2-Trades), Hebel 1x/1,5x/2x/3x (ROI/Trailing auf gleiche Kursbewegung). 3x nach W2c/W4a abgebrochen
(Stop -25 % Kurs nahe Liquidation: W2c DD 30–55 %).
Gewinn % / DD % geschlossene Trades (W1 | W2 | W2c | W4a | W3 | Val | H2; H1 durch Docht-Kaeufe 10.10.25 aufgeblaeht):
- 1x Basis 105/12 | 157/6 | 54/10 | 89/7 | 59/16 | 55/5 | 111/7
- 1x StopFix 106/11 | 155/7 | 54/10 | 89/7 | 89/8 | 55/5 | 113/7
- 1x E2M2 (StopFix, ohne Pause) 133/7 | 92/7 | 72/6 | 75/7 | 77/10 | 40/5 | 100/7
- 1,5x Basis 242/17 | 338/9 | 96/14 | 161/11 | 94/25 | 99/7 | 235/10
- 1,5x E2M2 316/11 | 180/11 | 135/8 | 137/11 | 154/16 | 70/7 | 204/10
- 2x Basis 460/21 | 624/12 | 145/19 | 260/14 | 138/34 | 157/10 | 402/14
- 2x StopFix 472/21 | 607/14 | 145/19 | 260/14 | 304/22 | 157/10 | 404/14
- 2x E2M2 665/6 | 293/14 | 213/11 | 204/14 | 249/25 | 114/10 | 340/14
- Mit Kaufpause (Prot) H1-DD 28 % (1x), 41 % (1,5x), 54 % (2x) -> auf Kraken schaedlich, verworfen.
Crash-Tage mit 1m-Detail, DD % (10.10.25 | 13.04.24 | 20.12.24 | 03.02.25): 1x Basis 12/8/1/11, 1x E2M2 13/6/1/14,
1,5x Basis 19/12/2/16, 1,5x E2M2 19/8/2/20, 2x Basis 29/16/2/22, 2x E2M2 3/11/2/29; mit Pause 1,5x 41/12/2/28.
03.02.25 mit 1m deutlich schlechter als 5m (1,5x E2M2 -14 statt +15 %).
MtM-DD max/Mittel (alle 8 Fenster, Maximum jeweils W3): 1x E2M2 29,3/12,6; 1,5x E2M2 44,8/19,2; 2x E2M2 58,6/27,0;
2x Basis 58,9/35,0; NFI v23 51,2/32,1.
NFI v23 + NASMAO 50/50 (zwei Konten/Unterkonto), max/Mittel MtM-DD: + 1x E2M2 45,5/20,8; + 1,5x E2M2 47,8/22,9;
+ 2x E2M2 51,3/25,4.
Fazit: Empfehlung NASMAO Kraken Futures = 1,5x E2M2 (KF15_E2M2): Gewinn ohne H1 ca. 1.200 % (NFI ca. 2.490 %, davon
W3 1.742), DD max 44,8 (NFI 51,2), Mittel 19,2 (NFI 32,1). 1x E2M2 als vorsichtige Variante (29,3/12,6).
2x erreicht NFI-Risiko (58,6). Naechster Schritt: Dry-Run KF15_E2M2.

## NASMAO Kraken Futures Runde K4 (Feinschliff 1,5x E2M2)
Gewinn % / DD % (W1 | W2 | W2c | W4a | W3 | Val | H2), MtM-DD max:
- Basis KF15_E2M2: 316/11 | 180/11 | 135/8 | 137/11 | 154/16 | 70/7 | 204/10; MtM max 44,8 (W3)
- Stop -30/-25/-20 % Kurs: W3 DD 31/28/39 % -> schlechter
- halber Einsatz bei Konto -15 %: praktisch identisch (W3 148/16)
- Gewinnziele x1,25: 298/11 | 182/11 | 121/8 | 143/11 | 166/16 | 73/7 | 218/10; MtM identisch zur Basis
- max. 3 ewo2: 339/8 | 236/11 | 135/9 | 149/11 | 160/16 | 83/7 | 209/10; MtM hoeher (W1 21,4, W2c 22,1, H1 28,6)
- 4 Slots: 473/5 | 250/13 | 175/10 | 175/13 | 186/23 | 94/9 | 297/13 (DD hoeher); 6 Slots: weniger Gewinn
- Coin-Sperrliste: Trainings-Verlierer in Val/H2 positiv -> verworfen
Fazit: keine robuste Verbesserung; KF15_E2M2 bleibt Favorit (W3-Crash Feb. 2025 = strukturelles Maximum 44,8 %).
Hinweis: 4 parallele Backtests auf H1/W3 -> Speichermangel (Killed); max. 2 parallel.

## Dry-Run-Paket NASMAO_KF15 (Kraken Futures, 01.11.2026)
- Strategie NASMAO_KF15 = KF15_E2M2 (Backtest-Kontrolle identisch: Val 70,2/7,1, H2 203,5/10,2), GTC statt IOC.
- Kraken Futures, isoliert, 1,5x, 86 Coins (alle aktiv), dry_run_wallet 400 USD, keine Schluessel.
- Installer nasmao_kf15_dryrun_setup.py -> ~/nasmao-kf15-dryrun, Container nasmao-kf15-dryrun (Fremdcode, nicht im Repo).
- Trade-Haeufigkeit Backtest: NASMAO ca. 28–60 Trades/Monat (Median-Dauer 1–2 h, ca. 72–80 % Gewinner),
  NFI v23 ca. 2–25 Trades/Monat (Median 2–5 h, max. bis 12 Tage, ca. 91–100 % Gewinner).
- 01.11.2026 18:12 UTC: Dry-Run NASMAO_KF15 auf dem Server gestartet (Rechte-Fix: chown -R 1000:1000 user_data, da
  Container als ftuser laeuft; Installer entsprechend ergaenzt). Speicher: NFI 1018 MiB, NASMAO 312 MiB, frei 1,9 GiB, kein Swap.
- 01.11.2026: Telegram fuer NASMAO-Dry-Run (eigener Bot, Chat-ID vom Live-Bot; Token nur auf dem Server eingegeben).
  Swap 2 GB eingerichtet (/swapfile, fstab, vm.swappiness=10) als Schutz gegen Speicherengpaesse (4-GB-Server).

## v23M: Liquidationspreis live zuverlaessig (01.11.2026)
Befund: unter v23L blieb liquidation_price live leer (WLD, XMR), obwohl WLD seit dem Update zweimal nachgekauft hat und
die Berechnung im Live-Container mit den echten Trade-Daten funktioniert (WLD 0,2742, XMR 465,20 ohne Puffer).
v23M: setzt den Wert zusaetzlich in bot_loop_start (vor Trade.commit) mit freqtrades liquidation_buffer (5 %),
protokolliert Wert und Fehler (Logger NFI_KF_V23M). Lokal im Dry-Run mit erzwungenem WLD- und XMR-Trade getestet:
Wert gesetzt und gespeichert, identisch mit freqtrades eigenem Dry-Run-Wert (XMR 458,61). Deploy: deploy/nfi_v23m_update.py.
- 01.11.2026 18:50 UTC: v23M live eingespielt. 18:54 Log "V23M: Liquidationspreis WLD = 0.280845, XMR = 472.632";
  DB danach gespeichert (WLD 0,2808 = 31 % unter Einstieg 0,407 bei 3x; XMR 472,63 = 23 % unter 613,76 bei 4x).
  NFIs Liquidations-Rettungslogik (grind/derisk nahe Liquidation) und die Telegram-Warnung (< 10 % Abstand) greifen jetzt live.

## NASMAO Kraken Futures Runden K5–K7: BTC-Trendfilter (02.11.2026)
Ideen auf Basis 1,5x E2M2: Kauf-Bremse pro 5m-Kerze (max. 1/2 neue Trades), BTC-Trendfilter (BTC 1h unter EMA200 ->
weniger/kein Einsatz), gespiegelte Short-Signale. Summe Gewinn ohne H1 / max. MtM-DD / Mittel MtM-DD / schlechtester
Crash-Tag 1m-DD (13.04.24, 20.12.24, 03.02.25, 10.10.25):
- 1,5x E2M2 (aktueller Dry-Run): 1196 / 44,8 / 19,2 / 20,1
- 1,5x Kauf-Bremse 2: 1159 / 45,3; Bremse 1: 1089 / 47,0 -> verworfen
- Long+Short: W1 DD 41,8 %, Short allein im Training negativ (W2c -11, W4a -29, W3 -27) -> verworfen
- 1,5x BTC-Trend halber Einsatz: 792 / 27,5 / 14,3 / 10,2
- 1,5x BTC-Trend Viertel-Einsatz: 628 / 19,1 / 12,3 / 5,2
- 1,5x BTC-Trend kein Einsatz: 486 / 16,3 / 11,8
- 1,5x BTC-Trend langsam (EMA800 1h): 923 / 29,4 / 16,9
- 2x BTC-Trend halber Einsatz: 1248 / 38,4 / 20,0 / 13,6
- 2x BTC-Trend Viertel-Einsatz: 943 / 28,1 / 17,1 / 6,9
- zum Vergleich 1x E2M2: 589 / 29,3 / 12,6 / 13,6; NFI v23: 2486 / 51,2 / 32,1
Gewinn %/DD % je Fenster 2x Viertel (KF2_Btc25): W1 170/4, W2 189/7, W2c 149/7, W4a 112/15, W3 97/19, Val 65/10, H1 944/2, H2 161/9.
Fazit: BTC-EMA200-Filter (Standardwert, nicht optimiert) senkt v. a. den W3-Crash (Feb. 2025). Empfehlung: Dry-Run auf
KF2_Btc25 umstellen (ca. 80 % des Gewinns bei 28 statt 45 % max. DD, Crash-Tage halbiert); offensiver: KF2_BtcTrend.
Crash-Checks mit startup_candle_count 2600 (EMA200 1h eingeschwungen).

## NASMAO Kraken Futures Runden K8/K9: Markt-Breite (02.11.2026)
Basis KF2_Btc25. Summe Gewinn ohne H1 / max. MtM-DD / Mittel MtM-DD / schlechtester Crash-Tag 1m-DD:
- KF2_Btc25 (BTC-Trend 1/4): 943 / 28,1 / 17,1 / 6,9
- + Coin-eigener Trend 1/2: 775 / DD 17,3 (geschl.) -> verworfen
- + Volatilitaets-Bremse: 755 -> verworfen
- + Equity-Filter (letzte 10 Trades < 0 -> 1/2): 868 / 21,5
- + Stopp bei tiefem BTC-Abwaertstrend: 760 / 22,4
- Markt-Breite statt BTC (> 50 % der 86 Coins unter EMA200 1h -> 1/4): 979 / 21,5 / 15,9 / 6,9
  (W1 150/4, W2 146/7, W2c 144/7, W4a 140/14, W3 149/14, Val 71/8, H1 823/5, H2 180/9)
- Markt-Breite + Equity-Filter: 884 / 21,5 / 6,9
- Markt-Breite 1/2 Einsatz: 1272 / 34,2 / 19,2 / 13,6
  (W1 264/4, W2 188/8, W2c 165/6, W4a 160/14, W3 185/14, Val 84/8, H1 3341/5, H2 226/7)
Vergleich: aktueller Dry-Run 1,5x E2M2 1196 / 44,8 / 19,2 / 20,1; NFI v23 2486 / 51,2 / 32,1.
Fazit: Markt-Breite-Filter ist der bisher beste Risikoschutz. KF2_X_Breadth (1/4) halbiert den max. DD ggue. Dry-Run bei
-18 % Gewinn; KF2_X_Br50 (1/2) schlaegt den Dry-Run in allen Kennzahlen (mehr Gewinn, DD 34 statt 45, Crash 13,6 statt 20,1).
Live-Hinweis: braucht 1h-Kerzen aller 86 Coins mit EMA200 -> startup_candle_count >= 800 im Live-Paket.

## Dry-Run-Update NASMAO_KF2B (02.11.2026)
- NASMAO_KF2B = KF2_X_Breadth (2x, E2M2, StopFix, Markt-Breite > 50 % unter EMA200 1h -> 1/4 Einsatz),
  startup_candle_count 800; Backtest-Kontrolle: Val 71,1/7,7 (Original 70,9), H2 179,9/8,8 (identisch), W1 148,2/3,9.
- Live-Sicherung: weniger als 10 ausgewertete Coins -> wie Abwaertstrend (1/4). Lokaler Dry-Run: 97 % der Coins unter
  EMA200 -> Einsatz x0,25 (SOL 19,73 statt 78,9 USD). Log-Zeile "Markt-Breite ... -> Einsatz x..." je Einstieg.
- Installer nasmao_kf2b_update.py (Fremdcode, nicht im Repo): neue DB tradesv3.dryrun.kf2b.sqlite, Config/Telegram unveraendert.

## NASMAO Kraken Futures Runden K10–K13 (03.11.2026), Basis KF2_X_Breadth (Dry-Run NASMAO_KF2B)
Summe Gewinn ohne H1 / max. MtM-DD (Basis: 979 / 21,5; Mittel 15,9):
- K10 gestufter Einsatz 875 / 21,5; Fruehwarnung EMA50 950 / 21,5; Gewinne im Abwaertsmarkt frueh sichern 983 / 21,5;
  im Abwaertsmarkt nur ewo1 747; ATR-Spitzen 408 -> keine Verbesserung.
- Analyse der Tiefpunkte: 05.03.24, 22.08.26 = viele Kaeufe in derselben Kerze; 24.11.24 = Kaeufe in Altcoins nach Pump
  (MANA/XLM/XTZ/GALA 42–137 % ueber 3-Tage-Tief); 03.02.25 = ewolow-Kaskade.
- Backtest-Eigenheit: andere Coins werden im Backtest bis zu 1 Kerze verzoegert gelesen (kein Lookahead). Fuer die
  Markt-Breite (1h) bedeutungslos; ein Signal-Cluster-Zaehler sieht dadurch aber nur einen Teil -> K11 (dp-basiert) ungueltig.
  Korrektur K12: Signal-Anzahl je Kerze vorab berechnet (tools/sigcount.py, Signal-Kerze T-1, kein Lookahead).
- K12 Signal-Cluster: ab 4 Signalen max. 1 Kauf/Kerze 917 / 21,6 (H2-DD 21,5 -> 11,9, Mittel 14,6); ab 6 -> 1/2 881 / 20,9;
  ab 10 -> 1/4 858 / 21,2. Wirkt gezielt, aendert das Maximum (W3/W4a) nicht.
- K13 Pump-Filter (Kurs > 130/150 % des 3-Tage-Tiefs): 779 / 23,8 (1,5), 610 / 20,2 (1,3), 1/2 Einsatz 749 / 20,5,
  mit Cluster 544 / 20,7 -> kostet viel Gewinn (NASMAO verdient an gepumpten Coins), Maximum bleibt ~20 %.
Fazit: Strukturelle Grenze erreicht: max. MtM-DD ~20 % (Crash 03.02.25, Alt-Dump 24.11.24); weitere Filter tauschen
Gewinn gegen geringe DD-Verbesserung. NASMAO_KF2B bleibt Favorit fuer den Dry-Run.

## NASMAO Kraken Futures Runde K14: Shorts nur im Abwaertsmarkt (03.11.2026)
Long wie KF2B (2x, Markt-Breite 1/4) + gespiegelte NASMAO-Shorts nur bei Markt-Breite > 50 % bzw. > 70 % der Coins unter
EMA200 (1h). mtm.py ergaenzt: Shorts werden zum 5m-Hoch bewertet. Summe Gewinn ohne H1 / max. MtM-DD / Mittel:
- KF2B nur Long: 979 / 21,5 / 15,9
- Long + Short ab 50 %, voller Einsatz: 1824 / 50,3 / ~26 (W3 45,0, H1 50,3)
- Long + Short ab 70 %: 1592 / 50,3
- Long + Short ab 50 %, halber Short-Einsatz: 1315 / 30,4 / 19,9
- nur Short ab 50 %: W1 82/31, W2 86/13, W2c -7/30, W4a -20/28, W3 -30/40, Val 39/15, H1 1228/47, H2 194/8
Short-Anteil LSB50 je Fenster (Gewinn %): W1 +123, W2 +109, W2c +2, W4a -53, W3 -73, Val +49, H1 +2640, H2 +291.
Fazit: Shorts bringen in manchen Phasen viel (2022, 2026), verlieren aber gerade im Crash-Fenster W3 und in W4a.
Gewinn/Risiko nicht besser als nur Long (979/21,5 = 45,5 vs. 1315/30,4 = 43,2) -> keine Shorts.

## NASMAO Kraken Futures Runde K15 (04.11.2026), Basis KF2B (979 / 21,5 / 15,9; Gewinn je % max. DD 45,5)
- Limit-Kauf 0,5 % unter Signalkurs: 301 / 24,2; 1,0 %: 345 / 22,0 -> deutlich weniger Fuellungen, gefuellt werden vor allem
  weiter fallende Kurse -> verworfen.
- 1,3-facher Einsatz bei Markt-Breite < 30 %: 1247 / 27,4 / 18,9 (Verhaeltnis 45,5 = unveraendert) -> reiner Risiko-Regler.
- ewolow mit halbem Einsatz: 901 / 21,5 / 15,5 (Verhaeltnis 41,9) -> verworfen.
Fazit: Plateau beim Verhaeltnis Gewinn/Risiko (~45); weitere Aenderungen verschieben nur Gewinn gegen Risiko.

## Live-Analyse NFI V23M (Stand 06.11.2026)
17 geschlossene Trades seit 13.10., alle im Plus, +60,13 USD (ca. +15 % auf ~400 USD in 24 Tagen).
Nach Tag: 141/142/143 (Schnell-Trades, meist 5–25 min) 10 Trades +44,85 USD; 101 (rapid) 2 Trades +11,67; 120 (Mini-Einsatz
2–3 USD, ROI) 2 Trades +3,06; 64 (Rebuy) 2 Trades +0,23 (XMR 101 h gebunden, Ausstieg stale_be +0,14); 2 (normal) +0,32.
Offen: WLD (Tag 145, 3x) seit 29.10., 8 Kaeufe/6 Verkaeufe (Grind/Derisk), realisiert bisher -7,63 USD, Resteinsatz
25,79 USD; Liquidation 0,2697, Kurs 06.11. 0,3447 (Abstand ca. 22 %). Liquidationspreise werden seit v23M fuer neue Trades
gespeichert. Trade 13 (TRUMP) ohne exit_reason in der DB (Gewinn +4,02 %), Ursache unklar.

## Markt-Breite-Filter fuer NFI (06.11.2026, abgebrochen nach W3/H1 – verworfen)
NFI v23 + neue Trades mit 1/4 bzw. 1/2 Einsatz, wenn > 50 % der Coins unter EMA200 (1h); Grinds/Rettung unveraendert.
Gewinn % / MtM-DD %: W3 v23 1742/51,2, 1/2 768/37,0, 1/4 332/20,1; H1 v23 1015/50,9, 1/2 273/28,0, 1/4 122/14,2.
Gewinn je % Risiko W3 34,0 / 20,8 / 16,5; H1 19,9 / 9,8 / 8,6 -> NFI verdient gerade in Abwaertsphasen (Kauf in fallende
Maerkte + Grinding), der Filter kostet mehr Gewinn als Risiko. Nicht uebernehmen.
Hinweis: NFI-Backtest braucht ca. 7 GB RAM -> nur 1 Lauf gleichzeitig.

## Portfolio NFI v23 + NASMAO_KF2B (KF2_X_Breadth), getrennte Konten (06.11.2026)
| NFI-Anteil | W1 | W2 | W2c | W4a | W3 | Val | H1 | H2 | max DD | Mittel DD |
|---|---|---|---|---|---|---|---|---|---|---|
| 100 % | 64/10 | 59/14 | 57/49 | 258/42 | 1742/51 | 68/14 | 1015/51 | 238/27 | 51,2 | 32,1 |
| 70 % | 90/6 | 85/9 | 83/32 | 222/32 | 1264/46 | 69/11 | 957/37 | 220/18 | 45,8 | 23,8 |
| 50 % | 107/7 | 103/8 | 101/23 | 199/25 | 945/41 | 69/9 | 919/29 | 209/13 | 40,7 | 19,3 |
| 30 % | 124/9 | 120/10 | 118/19 | 175/17 | 627/33 | 70/9 | 881/21 | 197/14 | 33,3 | 16,5 |
| 0 % | 150/12 | 146/14 | 144/20 | 140/20 | 149/21 | 71/9 | 823/10 | 180/22 | 21,5 | 15,9 |
Summe ohne H1: 2486 / 2033 / 1732 / 1431 / 979. Gewinn je % Mittel-DD: 77 / 85 / 90 / 87 / 62 -> 50/50 am besten.

## Positionsdeckel fuer NFI (06.11.2026, verworfen)
Marge je Trade inkl. Nachkaeufe max. 35 % bzw. 50 % des Kontos (_PosCapMixin, NFI_PC35/NFI_PC50).
- 50 %: in W2c, W4a, W3, H1 identisch mit v23 (greift nie) -> abgebrochen.
- 35 %: W1 62/0, W2 59/4, W2c 55/12, W4a 257/6, W3 1737/6, Val 68/7, H1 954/11, H2 237/11; MtM-DD max 51,2, Mittel 31,8
  (v23 51,2 / 32,1); Tiefpunkte unveraendert (W2c 49,1, W4a 41,6, W3 51,2), H1 47,9 statt 50,9.
Fazit: NFIs Drawdown entsteht nicht durch einzelne uebergrosse Trades, sondern durch mehrere gleichzeitig volle Slots im
Crash -> Deckel ohne Wirkung. Bleibt: Risikostreuung ueber Portfolio NFI + NASMAO.

## Weitere Ideen beide Bots (06.11.2026)
Portfolio mit Umschichten (portfolio.py, REBAL=30D/7D), NFI v23 + NASMAO_KF2B, NFI-Anteil 50 %:
ohne Umschichten 1732 / max 40,7 / Mittel 19,3; monatlich 1449 / 33,4 / 19,0; woechentlich 1430 / 33,3 / 18,9
(Summe ohne H1 / MtM-DD) -> senkt das Maximum, kostet Gewinn (W3 660 statt 945 %); wirkt wie kleinerer NFI-Anteil.
NASMAO auf Zusatzmaerkten (tokenisierte Aktien, Gold/Silber/Oel, Indizes; Daten meist erst ab Feb. 2026):
H2 17 Trades -0,1 % (53 % Gewinner), Juni–Nov. 21 Trades +8,8 % (fast nur 2 MOONSHOTX-Trades); NVIDIA/Apple/Gold/
Silber/Oel/Meta ohne einen Trade -> verworfen.
NASMAO_KF2B mit 5 zusaetzlichen Kryptos (ZRO, FARTCOIN, MUBARAK, WIF, W = 91 Coins), W2c–H2:
Gewinn ohne H1 731 statt 683 (+7 %), MtM-DD W2c 25,5 (19,9), W3 23,1 (20,7), H2 24,1 (21,5) -> Risiko steigt
staerker als Gewinn, verworfen.

## Anderer Ansatz: Funding-Ertrag und Trendfolge (06.11.2026)
Funding-Ertrag (Spot long + Futures short, marktneutral), Kraken-Funding-Daten 15.10.2025–23.10.2026:
BTC +3,4 % p. a., Median aller Coins -1,6 % p. a.; hohe Werte nur bei illiquiden Coins/Sondermaerkten mit stark
schwankendem Vorzeichen (CVX 74 % p. a., nur 33 % der Stunden positiv) -> nach Gebuehren (~0,6 %) unattraktiv.
Trendfolge (eigene Strategie strategies/TrendDC.py: Donchian-Ausbruch 55/20, EMA50/200-Filter, 4h, 20 liquide Coins, 1x):
Gewinn % / DD % (W1 | W2 | W2c | W4a | W3 | Val | H1 | H2):
- Long+Short: -31/31 | 85/14 | 13/14 | 72/13 | 44/35 | -8/24 | -6/19 | 38/20 (Summe 206)
- nur Long:   -20/21 | 121/5 | 24/10 | 129/3 | 54/19 | 13/14 | -14/15 | 21/20 (Summe 328)
- schnell 20/10: -50/50 | 43/19 | 23/22 | 72/18 | 57/23 | -10/28 | 8/17 | 1/31
- ohne Trendfilter: -3/25 | 30/17 | 10/19 | 113/15 | 56/19 | -16/20 | -17/25 | 23/12
Portfolio mit NASMAO_KF2B (MtM, verfuegbare Fenster): 50/50 max DD 16–19 statt 21,5, aber Gewinn etwa halbiert
-> Trendfolge allein zu schwach (Gewinn je Risiko deutlich unter NASMAO), keine Verbesserung. portfolio.py bewertet
Shorts jetzt zum Hoch.

## Market Making und Grid-Bot (06.11.2026)
Market Making: Kraken Futures Einstiegsstufe 0,02 % Maker / 0,05 % Taker; Null/Rueckverguetung nur bei sehr hohem
Volumen; Spanne BTC/ETH weit unter 0,04 % Rundweg; Hummingbot unterstuetzt Kraken nur Spot; ohne Orderbuch-Daten nicht
seriös testbar -> nicht verfolgt.
Grid-Bot (tools/gridsim.py, long-only, 1x, 0,02 % Gebuehr, 5m, Mittel BTC/ETH/SOL/XRP, DD = schlechtester Coin):
Gewinn % / max. DD % (W1 | W2 | W2c | W4a | W3 | Val | H1 | H2):
- 20 Stufen 1 %, halten:   24/67 | 51/39 | 19/29 | 40/20 | 20/50 | 37/21 | -42/61 | 25/29 (Summe 173)
- 20 Stufen 1 %, Neustart: 10/56 | 25/34 | 15/24 | 29/20 | 10/50 | 3/25 | -22/40 | 16/19
- 15 Stufen 2 %, halten:   22/64 | 39/35 | 13/27 | 29/17 | 16/48 | 31/15 | -35/57 | 22/26
- 15 Stufen 2 %, Neustart: 27/49 | 27/29 | 15/20 | 23/19 | 12/28 | 25/17 | -24/44 | 11/19
Fazit: Grid = Long-Bestand im Abwaertstrend, Drawdown 20–67 %, Gewinn deutlich unter NASMAO -> verworfen.

## Recherche Bot-Alternativen (08.11.2026)
Kraken-Partnerliste Derivate: Bots 3Commas, Bitsgap, Cornix (nur Spot), Finestel, HaasOnline, PinoAPI; Terminals ATAS,
Insilico, Renesis, Tealstreet; Frameworks NautilusTrader, Siebly. Kommerzielle Bots bieten v. a. Grid/DCA/Signal-Bots
(Grid oben getestet: verworfen; DCA entspricht im Kern NFIs Nachkauf-Logik), keine eigene Strategielogik pruefbar.
Open Source: Passivbot (Grid/DCA, nur Futures, kein Kraken-Connector), Jesse (Research/Backtest), OctoBot (GUI),
Superalgos (visuell), Hummingbot (Market Making, Kraken nur Spot), NautilusTrader (Rust/Python, von Kraken gelistet).
FreqAI (ML in freqtrade): keine belastbaren Live-Ergebnisse gefunden. Kein Kandidat mit belegtem Vorteil gegenueber
NFI + NASMAO auf Kraken Futures.

## Neue NFI v18.0.241 (Commit 915353f, 11.11.2026) mit v23-Anpassungen
Seit v18.0.181 v. a. neue Schutzfilter fuer Kaufsignale (1–6, 41/42, 46/47, 62–64, 101, 104, 161/162, 562), grind_1
weiter unten (-18..-22 %), System v4: mehr Nachkauf vor Derisk.
8 Fenster, Gewinn % / MtM-DD % (alt v18.0.61 -> neu): W1 64,1/9,6 -> 59,9/12,3; W2 59,2/14,2 -> 59,2/14,2;
W2c 57,2/49,1 -> 70,3/49,0; W4a 257,5/41,6 -> 245,2/41,7; W3 1741,6/51,2 -> 1805,3/51,4; Val 68,0/14,1 -> 61,3/14,1;
H1 1015,0/50,9 -> 1003,7/50,9; H2 237,7/26,5 -> 236,0/26,5. Summe ohne H1 2486 -> 2537, max/Mittel 51,2/32,1 -> 51,4/32,5.
Juengste 5 Wochen (06.10.–11.11.2026, Markt -27,6 %, Daten nachgeladen): alt 16,7 % / max. Konto unter Wasser 25,9 %,
neu 31,4 % / 16,7 % (28 bzw. 26 Trades). Vorsicht: neue Filter evtl. auf genau diese Wochen zugeschnitten.
Lokaler Dry-Run NFI_KF_V23M mit v18.0.241 (erzwungener XMR-Trade): laeuft, Liquidationspreis gesetzt, keine Fehler.

## Eigene Anpassungen auf neuer NFI v18.0.241, Baustein fuer Baustein (12.11.2026)
Gewinn % / DD % (W1 | W2 | W2c | W4a | W3 | Val | H1 | H2), Summe ohne H1, MtM max/Mittel, juengste 5 Wochen:
- Basis (LongOnly/Hold90/4x/GrindLimit15/ROI/ThinCap): 27/0 | 24/4 | 19/9 | 105/8 | 390/15 | 29/7 | 245/8 | 77/10; 670; –; 10,3 %
- V10 (+ Groessen/Hebel je Signal): 61/0 | 55/4 | 32/17 | 195/14 | 1356/14 | 59/6 | 826/15 | 241/5; 2000; 52,2/30,9; 31,8 %/15,0
- V12 (+ kein Derisk bei starken Signalen): 61/0 | 59/4 | 52/11 | 232/6 | 1671/7 | 59/6 | 931/11 | 250/5; 2384; 51,6/31,2; 29,2 %/16,7
- V13 (+ Ausstieg zum Einstand): 60/0 | 59/4 | 67/11 | 232/6 | 1671/7 | 58/6 | 931/11 | 248/5; 2394; 51,6/31,2; 29,0 %/16,7
- V23 (+ Signal 120 x3, Live-Stand): 60/12 | 59/14 | 70/11 | 245/6 | 1805/6 | 61/6 | 1004/11 | 236/10; 2537; 51,4/32,5; 31,4 %/16,7
Fazit: Jeder Baustein hilft auch auf der neuen NFI; V23 bleibt beste Stufe (+6 % ggue. V13 bei kaum mehr Risiko).
Update = nur NFI-Datei tauschen, V23M unveraendert.
NASMAO_KF2B Backtest 06.10.–11.11.: 45 Trades +5,8 %; seit Dry-Run-Start 5 erwartet (MNT/ENA 05.11., DYDX/XPL 08.11., ZEC 10.11.).

## Frischer Blick (12.11.2026): Liquidations-Naehe, BTC-Absicherung, Live-Abgleich
Liquidations-Naehe (552 Trades, neue NFI + V23, 8 Fenster + 5 Wochen; Schaetzung aus Tiefstkurs/Hebel):
< 10 % Abstand 7 Trades (1,3 %; 6 davon 4x), < 15 % 16 (2,9 %); 2 unter der Schwelle (JASMY, einmal -97 %).
WLD 145 vom 29.10.: alte NFI bildet den Live-Trade nach (Tief 0,2833, -36 % am 11.11.), neue NFI v18.0.241 eroeffnet
ihn nicht. SAND (live v8, 4x, liquidiert): mit V23 (3x) Ausstieg 21.10. bei +2,6 %.
Liquidations-Waechter 8 % (Zwischenstand W3/H1): 1641/18,7 und 894/20,8 statt 1805/6,5 und 1004/10,8; 3 Ausloesungen
(OP -63 statt -24 %, ZEC -63 statt -21 %, JASMY -61 statt -97 %); 15 % in W3 1306/31,1 -> verworfen.
BTC-Absicherung (tools/hedgesim.py, Nachrechnung, Schlusskurse): ohne 2537 / max DD 40,0 / Mittel 26,7;
h=0,3 2239/38,0/25,5; h=0,5 2040/39,2/25,4; h=1,0 1543/43,3/26,4; nur ab 2x Exposure 1729/46,2 -> verworfen
(Altcoin-Rueckgaenge sind groesser als BTC, Erholungsgewinne gehen verloren).
Live-Abgleich seit 30.10. (alte NFI, 5m-Backtest vs. live): QNT 64 und STRK 142 fast gleich; TRUMP 101 live 2 Trades
+4,0/+5,0 %, Backtest 1 Trade +24,9 %; ENA live +3,1 % (17 min), Backtest +1,2 % (65 min); XPL 141 live +3,0 % nach
6 min (und nochmal +3,0 %), Backtest bis 11.11. offen bei -38,4 %; XPL 143 vom 01.11. fehlt im Backtest.
-> Live steigt bei kurzen Kursspitzen innerhalb der 5m-Kerze aus, der 5m-Backtest sieht das nicht. Pruefung mit 1m-Detail laeuft.

## Liquidations-Waechter (12.11.2026, verworfen)
Neue NFI + V23, Trade schliessen bei weniger als 4/8/15 % Abstand zum Liquidationspreis (`_LiqGuardMixin`).
Gewinn % / DD % (W1 | W2 | W2c | W4a | W3 | Val | H1 | H2):
- ohne:  60/0 | 59/4 | 70/11 | 245/6 | 1805/7 | 61/6 | 1004/11 | 236/11 (Summe ohne H1 2537)
- 4 %:   60/0 | (laeuft) | 70/11 | 245/6 | 1805/7 | 61/6 | 845/24 | 236/11
- 8 %:   60/0 | 59/4 | 45/19 | 217/19 | 1641/19 | 62/6 | 894/21 | 236/11 (Summe ohne H1 2320)
- 15 %:  W3 1306/31 (abgebrochen)
Ausloesungen 8 %: JUP 16.03.24 -62 % (ohne -8 %), OP 19.12.24 -63 % (ohne -24 %), ZEC 01.12.25 -63 % (ohne -21 %),
JASMY 08.01.26 -61 % (ohne -97 %). 4 %: ZEC -71 % (ohne -21 %), JASMY -74 % (ohne -97 %).
Fazit: 3 von 4 Fast-Liquidationen erholen sich im Backtest; nahe der Liquidation sind bei 3–4x ohnehin 60–75 % der Marge
weg. Waechter kostet mehr als er spart -> nicht live. Telegram-Warnung (< 10 %) bleibt fuer manuelle Entscheidung.

## 1m-Detail bildet die Live-Trades nach (12.11.2026)
Letzte 5 Wochen (06.10.–11.11.2026) mit `--timeframe-detail 1m` (1m-Kerzen ab 01.10. nachgeladen):
| | 5m | 5m + 1m-Detail |
|---|---|---|
| alte NFI + V23 (live) | 16,7 % / unter Wasser 25,9 % (28 Trades) | 41,5 % / 10,0 % (32 Trades) |
| neue NFI v18.0.241 + V23 | 31,4 % / 16,7 % (26) | 53,7 % / 0,0 % (30) |
Abgleich mit den Live-Trades seit 29.10. (alte NFI, 1m-Detail): BNB, LDO, ENA (29.10.), XMR (stale_be 03.11. 07:07,
live 07:06), TRUMP 2x (17:45–17:57 und 18:00–18:06, live 17:47–17:56 und 18:03–18:07), QNT (Ende 06:04, live 06:03),
XPL 2x, ENA, STRK und WLD 145 (16 Orders, offen) stimmen in Coin, Signal, Hebel und Zeit bis auf Minuten ueberein;
Gewinn je Trade im Backtest ca. 1–2 Prozentpunkte hoeher. Abweichungen: NEAR (Backtest 1 min, live 16 h mit Nachkauf),
XPL 143 vom 01.11. fehlt im Backtest, PEPE 65 vom 29.10. nur im Backtest.
Neue NFI: gleiche Trades ohne NEAR 141 und ohne WLD 145.
Fazit: 1m-Detail ist die richtige "wie live"-Pruefung; 5m-Backtests unterschaetzen die Schnell-Trades.
H2 mit 1m-Detail (alt/neu V23, neu V13, neu V10) laeuft (tools/val1m.sh).

## Live-Update NFI v18.0.241 eingespielt (13.11.2026)
Ablauf: Backup `NostalgiaForInfinityX8.py.vor241` (v18.0.61), Datei von GitHub (Commit 915353f, Datei-SHA256
7d7bc97a6b77695bda7a8dbce00ac22f2f9faad6534d211ab14201db97262f85, 3.296.544 Bytes) geladen, Pruefsumme verifiziert, nach
`user_data/strategies/` kopiert (Besitzer 1000:1000), `docker compose restart` um 19:26 UTC. Strategie weiter `NFI_KF_V23M`.
Erster Heartbeat der neuen Version 19:31:27 (`strategy_version: v18.0.241`, RUNNING), erster Analysedurchlauf ca. 5 Minuten,
keine Fehler im Log, NFI-Container 772 MiB. Zum Zeitpunkt des Updates keine offenen Orders (WLD vorher manuell geschlossen).
Rueckweg: `cp -p user_data/strategies/NostalgiaForInfinityX8.py.vor241 user_data/strategies/NostalgiaForInfinityX8.py && docker compose restart`.
Hinweis: `docker compose up -d` startet bei reiner Dateiaenderung nicht neu, `restart` verwenden.

## NASMAO_KF2B Dry-Run vs. Backtest (13.11.2026, Dry-Run seit 02.11., Konto 400 USD simuliert)
5 geschlossene Trades, Gewinn -6,73 USD = -1,68 %, max. DD 1,7 %, nichts offen. Alle Signal ewo2, alle Ausstiege per exit_signal.
| Coin | Dry-Run (Ende, Ergebnis) | Backtest (Kauf, Ergebnis) |
|---|---|---|
| MNT | 05.11. 19:21, -7,39 % (voller Einsatz ca. 79 USD) | 05.11. 12:35, -6,0 % (voller Einsatz) |
| ENA | 05.11. 18:31, -3,25 % (1/4 Einsatz) | 05.11. 15:25, -1,6 % (1/4) |
| DYDX | 08.11. 23:21, +3,90 % (1/4) | 08.11. 22:00, +6,3 % (1/4) |
| XPL | 08.11. 23:21, +3,31 % (1/4) | 08.11. 22:00, +6,3 % (1/4) |
| ZEC | 10.11. 19:51, -10,03 % (1/4) | 10.11. 15:45, -9,6 % (1/4) |
Gleiche 5 Coins, gleiche Tage, gleiche Einsatzstufen (Markt-Breite-Filter greift live wie im Backtest). Backtest-Gewinn im Zeitraum
ca. -1,2 %, Dry-Run -1,7 %. Der 5m-Backtest kennt das Live-Verhalten von NASMAO_KF2B damit gut.
Server-Neustart 13.11. 19:35 UTC (Ubuntu-Updates) problemlos; "asyncio Task was destroyed" im Log = normales Herunterfahren (SIGINT).

## OKX-Grid-Bot (Spot-Grid) auf OKX-Daten simuliert (15.11.2026)
tools/gridsim.py mit GRID_SRC=okx GRID_FEE=0,001; BTC/ETH/SOL/XRP (Mittel), long-only, ohne Hebel, 5m. Gewinn % / max. DD (schlechtester Coin):
(W1 | W2 | W2c | W4a | W3 | Val | H1 | H2)
- 20 Stufen 1 %, halten:  20/66 | 37/45 | 12/30 | 29/21 | 8/51 | 28/21 | -42/62 | 19/29
- 20 Stufen 1 %, Stop:    12/46 | 4/45 | 1/26 | 17/23 | -8/57 | -7/28 | -37/61 | 6/21
- 15 Stufen 2 %, halten:  20/64 | 34/41 | 11/28 | 24/17 | 9/48 | 27/15 | -37/59 | 18/26
- 15 Stufen 2 %, Stop:    9/47 | 12/37 | 13/19 | 18/20 | 4/30 | 21/18 | -36/57 | 6/21
Praktisch identisch zur Kraken-Futures-Simulation: Grid = Long-Bestand im Abwaertstrend, Drawdown 20–66 %, H1 (Okt. 2025–Maerz 2026) -36 bis -42 %.

## KAVA-Absturz 14.11.2026: NASMAO-Dry-Run verliert, Backtest nicht (16.11.2026)
KAVA fiel am Samstag 14.11. ab 10:00 UTC von 0,068 auf 0,0262 (-62 % in Stunden, Volumen 37 Mio USD statt ~0,1 Mio).
Dry-Run NASMAO_KF2B: 13 KAVA-Trades + 2 ASTER, Summe -43,9 USD (-11 % von 400): #6 ewo2 Einstieg 0,0597, Stopp bei 0,0383 (-71,8 % Marge,
-14,0 USD); danach 12 ewolow-Trades auf KAVA bei ca. 0,03, 11 davon per exit_signal mit -5 bis -18 % Marge verloren (zusammen -28 USD),
jeder Trade nur 6–140 Minuten. Einsatz je Trade ca. 18 USD (1/4-Stufe, 2x).
Backtest derselben Strategie mit den echten Kraken-Kerzen (12.–16.11.): 25 Trades +7,3 % (5m), 29 Trades +9,9 % (1m-Detail).
Ursache der Abweichung: Backtest-Gewinne kommen aus Trailing-Ausstiegen nach 1–5 Minuten (+5–11 %) direkt an den Docht-Tiefs;
live wird erst nach der Signal-Kerze gefuellt (Kauf z. B. 0,03251 statt 0,03193) und der Coin faellt weiter -> exit_signal im Verlust.
Anteil Trades <= 10 Minuten im Backtest KF2_X_Breadth (ohne H1): 19 % der Trades, aber 60 % des Gewinns (W3 sogar 88 %).
Min-Haltedauer 10 min im Backtest aendert fast nichts (Val 73,6 % statt 70,9 %): 5m-Backtest bildet die Kerzen-Wicks auch ohne Same-Candle-Ausstieg ab.
Regeln gegen die ECHTEN Trades (Summe -43,87 USD): 24h-Abstand < -40/-50 % sperrt 11 Trades -> -23,85 USD; Coin nach Stopp 24 h sperren -> -15,93;
1h-Spanne > 15 % -> -17,49; > 10 % -> -5,46 (sperrt 12 von 15). Backtest-Kosten 8 Fenster (Summe ohne -/ mit): Basis 1802,
Drop50 1766 (-2 %), Drop40 1389 (-23 %), Drop30 1031 (-43 %); max. DD unveraendert 14,0.
Runde K22 (8 Fenster, Summe %, max. DD): Basis 1802 / 14,0; Drop50 1766 (-2 %); PL1 (Coin nach Stop 24 h gesperrt) 1748 (-3 %); PL2 (LowProfitPairs) 1695 (-6 %);
Drop50 + PL1 1722 (-4,4 %), DD 14,0; Drop45 + PL1 1482 (-18 %, verworfen). Drawdown bleibt in allen Varianten gleich, weil der Backtest den KAVA-Verlauf nicht abbildet;
der Nutzen zeigt sich nur an den echten Trades (Drop50 ca. -24 USD, PL1 ca. -16 USD, kombiniert deutlich mehr). Der erste Verlust bleibt.
Entscheidung: Dry-Run-Update NASMAO_KF2B + Drop50 + StoplossGuard (nur pro Coin, 24 h). Backtest der gebauten Strategie: W1 119,0 % / 3,9 %, Val 66,5 % / 7,7 % (passt zu D50_PL1).
NASMAO bleibt im Dry-Run; echtes Geld erst nach mehreren Wochen ohne solche Verluste und dann nur klein.

## Grind-Staerke x2 / x3 (live) / x4 auf NFI v18.0.241, 8 Fenster (17.11.2026)
Gewinn % / max. DD % (5m-Backtest, Kraken Futures, 86 Paare):
- w1: 59,9/0,0 in allen drei | w2: 59,2/4,3 in allen drei
- w2c: G2 68,6/10,9 | G3 70,3/10,9 | G4 72,6/10,9
- w4a: G2 238,0/6,2 | G3 245,2/6,2 | G4 253,4/6,2
- w3:  G2 1726/6,5 | G3 1805/6,5 | G4 1856/6,5
- val: G2 59,7/6,4 | G3 61,3/6,4 | G4 62,9/6,4
- h1:  G2 962/10,8 | G3 1004/10,8 | G4 1040/10,8
- h2:  G2 226,8/10,6 | G3 236,0/10,5 | G4 245,2/10,4
Summe: G2 3400 | G3 3541 | G4 3650 (+3,1 % gegen G3); max. DD in allen drei 10,9 %.
Bewertung: G4 bringt ca. +3 % Gewinn bei unveraendertem Backtest-Drawdown. Der Backtest bildet echte Crash-Ausfuehrung (Slippage, Liquidationsnaehe, siehe WLD)
nur begrenzt ab; groessere Nachkauf-Positionen erhoehen genau dieses Risiko. Empfehlung: Live bei x3 belassen.

## Spannen-Sperre fuer NASMAO (K23, 17.11.2026) - verworfen
Zusaetzlich zu Drop50 + Coin-Sperre: kein Kauf, wenn die 1h-Hoch/Tief-Spanne > X % (Gewinn % / max. DD):
(w1 | w2 | w2c | w4a | w3 | val | h1 | h2)
- Basis D50_PL1: 120/3,9 | 144/7,2 | 144/7,0 | 140/14,0 | 142/12,7 | 66/7,7 | 790/4,7 | 176/8,8
- 15 %: 63/5,3 | 123/7,2 | 110/5,5 | 95/14,0 | - | - | - | -
- 20 %: 92/3,9 | 134/7,2 | 110/7,0 | 135/14,0 | 109/13,8 | 52/7,7 | 198/10,4 | 112/8,8
- 30 %: 121/3,9 | 141/7,2 | 118/7,0 | 140/14,0 | 137/12,7 | 56/7,7 | - | -
Die Sperre kostet schon ab 30 % in mehreren Fenstern deutlich Gewinn, bei 20 % faellt H1 von 790 auf 198 %. Der Drawdown wird nicht besser.
Die Signale von NASMAO entstehen gerade bei hoher Schwankung (Dochte); die Sperre nimmt die guten mit. Entscheidung: nicht einbauen, Schutz bleibt Drop50 + Coin-Sperre.

## NFI: keine Einstiege zu duennen Zeiten (N1, 18.11.2026) - verworfen
Variante NFI_WE1 (Samstag + Sonntag UTC keine neuen Einstiege, Nachkaeufe laufen weiter) gegen V23 (x3) auf NFI v18.0.241:
- W3: 1155 % / DD 6,5 statt 1805 / 6,5 (-36 %)
- H1: 805 % / DD 10,8 statt 1004 / 10,8 (-20 %)
Der Drawdown aendert sich nicht, der Gewinn sinkt deutlich: NFI verdient am Wochenende genauso wie unter der Woche, und die Verlustphasen
liegen nicht am Wochenende. WE2 (Fr 20 Uhr bis So 20 Uhr) und NT1 (00-06 Uhr) nicht mehr gerechnet, da sie dieselbe Wirkung haben muessten
(Gewinn faellt mit der gesperrten Zeit, Drawdown bleibt). Entscheidung: nicht einbauen.

## NFI: Signal 65 abschalten (N2, v23M65, 18.11.2026)
Auswertung der V23-Backtests ueber 8 Fenster (552 Trades, `ENTER TAG STATS`): fast alle Signale gewinnen (>90 % Gewinn-Trades). Signal 65 hat nur 6 Einstiege,
aber die zwei groessten Verluste (H1: Stop -97 %, 10 Tage offen; H2: -48 %); Summe -29,5 Prozentpunkte. Die einzigen anderen Verlust-Ausstiege:
stop_loss in W3 (Signal 145, -46,8 %), exit_bad_trade_broken_12pct (142, H1, -49 %), abandon_8d (145, W2, -16 %).
NFI_N65 (long_entry_condition_65_enable = False) gegen V23 (x3), Gewinn % / max. DD %:
- w1: 59,2/0,0 (vorher 59,9/0,0) | w2: 59,2/4,3 (gleich) | w2c: 70,3/10,9 (gleich) | w4a: 245,2/6,2 (gleich)
- w3: 1794,6/6,51 (1805,3/6,48) | val: 61,3/6,4 (gleich) | h1: 1034,9/10,75 (1003,7/10,75) | h2: 267,3/10,34 (236,0/10,5)
Summe 3592 statt 3541 (+1,4 %); max. DD unveraendert. Nutzen liegt im Schwanzrisiko (H1/H2 je +31 Punkte, H2-DD leicht niedriger); Stichprobe klein (6 Trades),
Kosten praktisch null (w3 -11, w1 -0,6). Paket: deploy/nfi_v23m65_update.py (haengt NFI_KF_V23M65 an, stellt Compose von V23M auf V23M65, Backups .vorv23m65).
Getestet: Installer auf Kopie (idempotent), Klasse laedt und laeuft im Backtest ohne Signal 65.

## NFI mit mehr Coins (N3, 19.11.2026) - verworfen
Kraken Futures listet jetzt 207 Perps (unsere Liste: 86). 67 weitere Krypto-Perps geladen (nur 21 vollstaendig getestet: ACE ... EIGEN, 1d/4h/1h ab 10/2023, 5m/15m ab 04/2025).
Befund: Die gewinnstarken NFI-Signale 141-145 gelten nur fuer die feste Liste `top_coins_mode_coins` (54 Coins). Weitere Coins in der Whitelist
handeln darum nicht: H1 mit 86+21 Coins ist auf den Cent identisch mit 86 Coins (103 Trades, 1034,88 %, DD 10,75).
Test mit den 20 neuen Coins in der Top-Liste (NFI_X2TC): H1 106 Trades, 1150 % (statt 1035), DD 10,75; nur 3 Trades kommen von neuen Coins (ARC 2, ALICE 1),
der Rest ist Umverteilung der Slots. Fuenf liquidere (BONK, BOME, BRETT, EIGEN, CRO): kein einziger Trade, identisch zu 86 Coins.
Bewertung: zu wenige Signale auf den neuen Coins, die zudem duenn gehandelt sind (Backtest ohne Orderbuch/Slippage). Der +11 % in H1 stammt aus 3 Trades -> nicht belastbar.
Entscheidung: Coin-Liste bleibt bei 86. KAVA ist auf Kraken Futures nicht mehr gelistet (wird beim Start entfernt, unkritisch).

## NFI: Signal 145 aus und Slot-Zahl (N4, 19.11.2026) - beides verworfen
Basis N65 (Signal 65 aus, 5 Slots): Summe 3592 %, max. DD 10,9 %. Gewinn % / max. DD %:
- Signal 145 zusaetzlich aus (NFI_N145): w3 1656/6,59 (1795/6,51), h1 833/10,63 (1035/10,75) -> klar schlechter, abgebrochen.
- 4 Slots (max_open_trades 4): w1 71,7/0,0 | w2 67,6/5,4 | w2c 67,6/13,4 | w4a 264,1/7,4 | w3 2155/8,2 | val 68,9/8,1 | h1 1486/13,8 | h2 291,3/10,4;
  Summe 4472 (+24 %), max. DD 13,8 (+26 %); Gewinn je max. DD 324 gegen 329 -> kein Effizienzgewinn, nur mehr Risiko je Trade.
- 7 Slots: w3 1249/4,7 (1795/6,5): weniger Gewinn, weniger DD, Verhaeltnis 266 gegen 276 (h1/h2 nicht mehr gerechnet).
Fazit: Die Slotzahl skaliert Gewinn und Risiko etwa gleich; gerade fuer das kleine Konto (grosse Einsaetze pro Trade) kein Gewinn. Bei 5 Slots bleiben.

## NFI-Ueberpruefung 02.12.2026: Live gegen Backtest (v18.0.241 + V23, 10.11.-03.12.)
Testumgebung am 02.12. neu aufgebaut (Daten frisch ab 08/2024 bzw. 08/2026 geladen). NFI upstream ist inzwischen v18.0.361 (189 Commits seit v18.0.241, fast alle
"add protection" je Signal, darunter Signal 143 und Signal 65).
Live-Bot (NFI_KF_V23M, v18.0.241, 86 Coins, 5 Slots) laeuft gesund (Herzschlag, keine Fehler), 21 Trades seit Start, nichts offen, geschlossene Summe +101,75 USD;
seit 13.11. drei Trades, alle im Plus. Signal 65 war zum Zeitpunkt noch nicht abgeschaltet (Compose: --strategy NFI_KF_V23M).
Backtest 10.11.-03.12. (NFI_KF_V23_Grind3 auf v18.0.241, frische Daten): genau dieselben drei Trades wie live, auf die Minute gleich im Einstieg und im Hebel:
- ICP 142, 21.11. 03:35, 4x: Backtest +2,4 % (Ausstieg 08:00), live +4,9 % (Ausstieg 03:37, Spitze innerhalb der 5m-Kerze)
- UNI 141, 20.11. 15:25, 3x: Backtest +18,7 % (roi 13:35), live +17,7 %
- XMR 144, 27.11. 16:25, 4x: Backtest +1,3 %, live +0,5 %
Die am 18.11. gezeigten 14.11.-Trades (XMR 142, UNI 104, TAO, PENGU) tauchen mit den frischen Daten NICHT mehr auf; sie stammten aus der alten, nachgeladenen Testumgebung
(unvollstaendige Historie, siehe Fallstrick oben) und sind ein Testartefakt, keine Luecke im Live-Bot. Fazit: Backtest bildet den Live-Bot ueber 3 Wochen trade-genau ab;
einzige Abweichung sind Ausstiege, die live innerhalb der 5m-Kerze (Spitzen) frueher greifen.

## NFI v18.0.361 gegen v18.0.241, 6 Fenster (02./03.12.2026) - Live-Version bleibt
Upstream hat seit v18.0.241 (11.11.) 189 Commits (fast alle "add protection" je Signal, neu u. a. Scalp-Signal 173). Test: NFI_N65 (Signal 65 aus, V23-Anpassungen) auf beiden Versionen,
neue Testumgebung (Daten ab 08/2024), 86 Coins, 5 Slots. Die v241-Werte stimmen auf die Nachkommastelle mit der alten Umgebung ueberein (h2 267,32/10,34; w3 1794,58/6,51; w4a 245,17/6,19).
Gewinn % aufgezinst / max. DD % (Trades):
| Fenster | v18.0.241 | v18.0.361 |
|---|---|---|
| 01.08.-03.12.2026 | 75,2 / 19,79 (51) | 90,8 / 14,96 (91) |
| h1 (09/2025-03/2026) | 1017,5 / 10,75 (101) | 707,9 / 8,13 (106) |
| h2 (03-10/2026) | 267,3 / 10,34 (74) | 227,7 / 13,86 (108) |
| w3 (10/2024-04/2025) | 1794,6 / 6,51 (148) | 1311,8 / 4,90 (163) |
| val (04-10/2025) | 61,1 / 6,41 (43) | 59,6 / 6,53 (66) |
| w4a (09/2024-01/2025) | 245,2 / 6,19 (70) | 210,9 / 4,62 (81) |
Gewinn je Trade ohne Aufzinsung (Summe der Trade-Margen-%): v361 hoeher in allen drei gemessenen Fenstern (Aug-Dez 346->434, h1 1079->1138, h2 616->714); schlechtester Trade nie schlechter.
Aufgezinst ist v361 in 4 von 6 Fenstern schwaecher, hat aber in 4 von 6 weniger DD; Gewinn je DD insgesamt etwa gleich. Neues Signal 173: 17 Trades in w3, Mittel 4,1 %, 18 h.
Hypothese "173 verdraengt starke Signale" geprueft (NFI_N65_X173, Signal 65+173 aus, v361): w3 1097 / 4,99 (147 Trades), also noch schwaecher als v361 mit 173 (1312 / 4,90) -> Hypothese nicht bestaetigt;
der Unterschied stammt aus den neuen Signal-Schutzfiltern, nicht aus 173. h1/h2/Aug-Dez fuer X173 nicht mehr gerechnet.
Live-Abgleich (v18.0.241 + V23M, 86 Coins, 5 Slots): Backtest 10.11.-03.12. liefert dieselben 3 Trades wie live (ICP 142, UNI 141, XMR 144, Einstieg auf die Minute gleich); die am 18.11. gezeigten
14.11.-Trades waren ein Artefakt der alten Test-Daten. Live-Bot gesund, 21 Trades, nichts offen, +101,75 USD geschlossen.
Entscheidung: NFI bleibt auf v18.0.241; nur Signal 65 abschalten (deploy/nfi_v23m65_update.py), v361 nicht einspielen. Nachpruefung bei der naechsten NFI-Version.

## Versionen kombinieren: v18.0.241 + v18.0.361 (03.12.2026)
Ursache der Unterschiede (Festeinsatz-Vergleich, w3): gleiche Trades, aber v361 setzt die Top-Coin-Signale (141-145) mit 75 % des Einsatzes (upstream: `system_v4_stake_multiplier`
1.0 -> 0.75; einzige abweichende Einsatzkonstante). Festeinsatz 800 USD/Trade w3: v241 149 Trades +14630 USD, DD 407 USD (2,27 %); v361 163 Trades +11674 USD, DD 305 USD (1,85 %).
Kombinationen (aufgezinst, Gewinn % / max. DD %), alle mit Signal 65 aus:
| Fenster | v241 (live) | v361 (Einsatz 0,75) | S1 = v361, Einsatz 1,0 | S1X = v361, Einsatz 1,0, Signal 173 aus |
|---|---|---|---|---|
| Aug-Dez 2026 | 75,2 / 19,79 | 90,8 / 14,96 | 172,7 / 8,04 | 101,4 / 5,91 |
| h1 | 1017,5 / 10,75 | 707,9 / 8,13 | 1295,2 / 10,75 | 1203,1 / 10,75 |
| h2 | 267,3 / 10,34 | 227,7 / 13,86 | 328,3 / 17,34 | 256,9 / 9,92 |
| w3 | 1794,6 / 6,51 | 1311,8 / 4,90 | 2147,7 / 6,36 | 1640,8 / 6,51 |
| val | 61,1 / 6,41 | 59,6 / 6,53 | **4,3 / 43,33** | 56,6 / 6,40 |
| w4a | 245,2 / 6,19 | 210,9 / 4,62 | 289,6 / 6,18 | 219,9 / 6,19 |
S1 (mit Signal 173) hat in val einen Tail-Ausreisser: Scalp-Signal 173 kaufte WLD am 24.05.2025 mit 4x und 4146 USD Einsatz, 20 Tage offen, Stop-Loss -65,9 % = -5076 USD -> nicht verwendbar.
S1X gegen v241 (Gewinnverhaeltnis): val 0,93 | w3 0,91 | h1 1,18 | h2 0,96 | Aug-Dez 1,35 | w4a 0,90; Drawdown gleich oder niedriger (Aug-Dez 5,9 statt 19,8). Schlechteste Trades S1X:
JASMY 145 Stop -46,8 % (w3, auch in v241), FET 142 -49,0 % (h1, auch in v241), kein neuer Tail. Fazit: Ohne 173 kein klarer Vorteil (Mittel ~1,04, mehrheitlich leicht unter v241), Vorteil nur im juengsten Zeitraum.
Empfehlung: bei v18.0.241 bleiben und Signal 65 abschalten (deploy/nfi_v23m65_update.py). Option v361-S1X (Klasse NFI_KF_V23M65S1X in den Varianten) nur bei Bedarf; neu pruefen bei der naechsten NFI-Version.

## Top-Coin-Liste fuer unsere 86 Coins (Pruefung 03.12.2026) - war schon umgesetzt
NFI erlaubt die starken Signale 141-145 nur fuer 54 feste Coins. Unsere Varianten (NFI_KF_V13 ff., Basis `_V4_BASE`, `_KF_TOP_EXTRA_LIQUID`, `_KF_TOP_EXTRA_THIN`, Tranche-Listen) haben die Top-Coin-Liste
schon frueher auf fast alle unsere Coins erweitert (Memes PEPE/SHIB/PENGU/TRUMP/PUMP dabei, aber ohne 3x-Hebel-Sonderfall). Test NFI_N65_TC31 (31 weitere Coins): h1 identisch zur Basis (101 Trades, 1017,51 / 10,75)
-> keine Wirkung, weil bereits enthalten. Idee verworfen, kein Handlungsbedarf. (Die Erweiterung um neue Kraken-Coins ausserhalb der 86 hatte am 19.11. nur 3 Trades gebracht.)

## Letzte Live-Trades gegen neue NFI-Version (04.12.2026)
Live (v18.0.241 + V23M, seit 13.11.): UNI 141 (20.11.), ICP 142 (21.11.), XMR 144 (27.11.), Fuenfer-Cluster 145 am 03.12. 12:11 (ARB, CRV, LDO, SUI, TIA), ALGO 141 (03.12.), APE 145 (04.12. 08:26, offen, derisk_level_2 -11,6 %), ALGO 144 (04.12. 19:03, offen).
Backtest 28.10.-04.12. (frische Kerzen), Version gegen Live: alle vier Varianten (v241 live-Setup, v241 ohne Signal 65, v361 ohne 65, v361 ohne 65+173 mit Einsatz 1,0) machen ALLE diese Trades
mit identischer Einstiegsminute und Hebel; auch APE und ALGO 144 waeren mit der neuesten Version passiert. Unterschiede nur vor dem 13.11. (aelteres Live-Setup) und durch die neue Version:
v361 faengt zusaetzlich vier kleine Scalp-Trades (173: PEPE 01.11. +2,5 %, QNT 02.11. +1,2 %, INJ 06.11. +0,5 %, PEPE 11.11. +3,4 %); danach keine weiteren 173-Trades.
Summe 28.10.-04.12. (Gewinn % / DD %, Trades): v241 live-Setup 21,9 / 19,76 (22); v241 ohne 65 20,7 / 19,75 (21); v361 ohne 65 12,4 / 14,91 (23); v361-S1X 12,4 / 19,75 (19).
Auffaellig: Der Cluster vom 03.12. endete live nach ca. 6 Minuten mit +3 bis +5 % (exit_long_tc_u_1, Kursspitze), im 5m-Backtest erst spaeter mit +17 bis +19 % (roi / tc_d) -> Live nimmt Spitzen frueher mit, der 5m-Backtest sieht sie nicht.
APE 145: live -11,6 % (derisk_level_2), im Backtest Ende-Bewertung -27,7 % (force_exit); beide Seiten sehen denselben Einstieg.

## Runde N6 (06.12.2026): Signal 145 entschärfen

Anlass: Live-Verluste APE 145 (−51 USD) und XMR 144 (−24 USD) am 04./05.12. im BTC-Absturz (BTC 73,9k → 44,9k).
Live-Orders: Derisk-Stufen haben APE von 6458 auf 881 Coins reduziert, bevor der Kurs bis −32 % fiel; ohne Derisk wäre der Verlust größer gewesen.

**Statistik 145 (101 Trades, 7 Fenster, v18.0.241 + Signal 65 aus):** Summe +14,0k USD, aber 7 Einzel-Einstiege bei −22 bis −49 % (zusammen −7,4k USD).
**BTC-Crash-Filter für 145 (b72, b24, EMA200, Drawdown 30 d) bringt nichts:** blockiert mehr Gewinner als Verlierer (z. B. BTC 72 h < −10 %: 17 Trades, 3 Verlierer −2,3k, 14 Gewinner +3,4k).

**Varianten (aufgezinst, v18.0.241, 86 Pairs), Gewinn gegen NFI_N65 / Drawdown:**

| Fenster | 145 aus | halber Einsatz (H145) | Viertel (Q145) | Basis-Drawdown |
|---|---|---|---|---|
| h1 | −18 % / 10,6 % | −10 % / 10,7 % | −15 % / 10,7 % | 10,75 % |
| w3 | −8 % / 6,6 % | −8 % / 6,2 % | −14 % / 6,1 % | 6,51 % |
| h2 | −7 % / 0 % | −2,5 % / 4,8 % | −5 % / 2,4 % | 10,34 % |
| rec | −22 % / 5,9 % | −12 % / 4,2 % | −17 % / 5,9 % | 7,13 % |
| val | −29 % / 6,4 % | −15 % / 6,4 % | offen | 6,41 % |

Fazit: Halber Einsatz für 145 senkt den Drawdown in w3/h2/rec, kostet 2–15 % Gewinn; in Fenstern ohne große 145-Verlierer (h1, val) kostet er nur Gewinn. Risiko-Kompromiss, kein Gratis-Gewinn.
Paket: `deploy/nfi_v23m65h145_update.py` (Klasse `NFI_KF_V23M65H145` = v23M, Signal 65 aus, 145-Einsatz ×0,5). Live eingespielt am 06.12.2026 12:15 UTC (`docker compose up -d`; `restart` liest geänderte Compose-Datei nicht neu).

## Runde N7 (08.12.2026): Coin-Auswahl (liquidere Listen)

Basis: `NFI_N65_H145` (v18.0.241, Signal 65 aus, 145 mit halbem Einsatz), aufgezinst. Listen nach Median-Tagesvolumen (90 Tage, USD):
A = 32 Coins ab 1,0 Mio, B = 46 Coins ab 0,4 Mio, C = 72 Coins (86 ohne die 14 Coins der Zone 0,15-0,4 Mio, u. a. APE, OP, JUP, XPL, GALA, SHIB, ETC, PYTH, RAY, RUNE, ASTER, APT, KAVA, 1INCH).
Vorab-Statistik (638 Trades, 7 Fenster): 32 Coins ab 1,0 Mio liefern 86 % des Gewinns; die Zone 0,15-0,4 Mio (12 Coins) liegt bei -2 % Gewinn mit 8 von 19 grossen Verlierern.

| Fenster | alle 86 (Gewinn USD / DD) | A | B | C |
|---|---|---|---|---|
| h1 | 91.280 / 10,7 % | -31 % / 10,7 | -19 % / 10,7 | ±0 % / 10,7 |
| w3 | 165.931 / 6,2 % | -15 % / 0 | +5 % / 3,2 | +18 % / 3,3 |
| h2 | 26.052 / 4,8 % | -15 % / 0 | -18 % / 0 | -11 % / 2,3 |
| rec | 15.769 / 4,2 % | -54 % / 15,5 | -47 % / 23,3 | -25 % / 15,5 |
| val | 5.197 / 6,4 % | +8 % / 0 | +16 % / 0 | ±0 % / 6,4 |

Fazit: Eine kuerzere, liquidere Liste verbessert das Ergebnis nicht verlaesslich. In rec (juengster Markt) ist jede Teilliste deutlich schlechter und der Drawdown hoeher; Gewinne verteilen sich auf mehr Coins. Die Liste C (nur Problem-Zone raus) ist die einzige brauchbare Variante, gewinnt aber nur in w3. Empfehlung: bei 86 Coins bleiben; Risiko ueber Einsatz/Hebel steuern (Runde N8).

Hinweis zum Drawdown: Das Fenster rec endet am 06.12. und enthaelt die STRK-Verluste vom 07./08.12. nicht. Lauf 28.10.-09.12. (Live-Setup): Drawdown 19,8 %.

## Runde N9/N10 (08.12.2026): Wechsel auf NFI v18.1.16

Upstream v18.1.16 (Commit 4161a6f, SHA-256 ef2ef00b…): Grind-Derisk −0,22 → −0,30, Derisk-Modus "oldest", flache Grind-Einsaetze, neuer Gesamt-Stop fuer Grind-Trades (Faktor 2,4), keine neuen Einstiegssignale.
Backtests (86 Coins, aufgezinst, 10.000 USD Start; Gewinn % / Drawdown %):

| Fenster | v18.0.241 (H145) | v18.1.16 Basis (65 aus, 173 an) | + 145 halb | + 145 halb, 173 aus |
|---|---|---|---|---|
| 28.10.–09.12.2026 | +3,7 / 19,8 | **+16,6 / 13,9** | +9,0 / 14,7 | +6,8 / 15,0 |
| rec (Aug.–Dez. 2026) | +158 / 4,2 | **+173 / 7,8** | +148 / 7,8 | +93 / 7,8 |
| h2 (Mär.–Okt. 2026) | +261 / 4,8 | +227 / 13,3 | offen | offen |

Entscheidung des Nutzers: auf v18.1.16 mit Basisvariante wechseln. Live eingespielt am 08.12.2026 20:07 UTC (`deploy/nfi_v1116_update.py`, Klasse `NFI_KF_V23M65`, `docker compose up -d`); Heartbeat `strategy_version: v18.1.16` bestaetigt 20:12 UTC. Offener STRK-Trade 42 (4x, −49 % Marge, Liquidation 0,0430) blieb erhalten.

Hebel- und Coin-Tests (Runde N11) laufen; erstes Fenster 28.10.–09.12.: Hebel 3x +14,5/14,3, 2x +8,4/15,1, gestaffelt +15,3/14,2, Liste C +42,2/11,7, 3x+Liste C +40,0/12,0 (Basis +16,6/13,9).

## Runde N11-N13 (08.12.2026): Realitaets-Check, NFI-Empfehlung (3x, 8 Slots, 80 Pairs)

**Realitaets-Check Live gegen Backtest (33 gematchte Live-Trades 28.10.-08.12., v18.0.241, Marge-% je Trade, Summe):** Live +43, Backtest 5 min +216, Backtest 1 min (`--timeframe-detail 1m`) +123. Einstiege stimmen minutengenau (31/36 bzw. 33/36 Trades gefunden); die Lücke kommt aus den Ausstiegen: NFI prueft `custom_exit` live alle paar Sekunden, im Backtest nur je Kerze. Drawdown 1m-Backtest 29,8 % statt 19,4 % im 5m-Backtest -> 5m-Backtests unterschaetzen Risiko und ueberzeichnen Gewinne. Aussagen aus 5m-Hebel-/Slot-Vergleichen sind unsicher.

**NFI-Empfehlung (README/Strategie-Kopf):** Hebel 3x (Standard `futures_mode_leverage = 3.0`), 6-12 offene Trades mit `stake_amount: unlimited`, 40-80 Pairs, 5m-Zeitrahmen, `use_exit_signal`/`ignore_roi_if_entry_signal` nicht ueberschreiben. Unsere 4x-Hebel waren eine eigene Anpassung.

**1m-Detail Backtest v18.1.16, Fenster 28.10.-09.12.:** 4x/5 Slots +32,1 % / 13,3 % DD; 3x/5 Slots +32,4 % / 13,4 %; 3x/6 Slots +36,1 % / 13,1 %; 3x/10 Slots +24,2 % / 9,0 %. (rec und weitere Fenster stehen aus.)
Machbarkeit 8 Slots: Kraken-Schrittweite im Median 0,12 USD, max. 7,5 USD (ZEC); NFI-Minimum 5 USD Nominal; kleinste Nachkauf-Order bei 450 USD Konto ca. 7,6 USD; Kleinstorders (HBAR 3,6 USD Marge) liefen schon.

**Live eingespielt am 08.12.2026 21:33 UTC** (`deploy/nfi_empfehlung_update.py`): Klasse `NFI_KF_V23M65L3` (Hebel max. 3x), `max_open_trades` 8, Pair-Liste 86 -> 80 (entfernt KAVA, 1INCH, LUNA2, LPT, XPL, JASMY). Offener STRK-Trade 42 (4x) blieb erhalten.

**Nachtrag N13 (1m-Detail, v18.1.16, rec Aug.-Dez. 2026):** 4x/5 Slots +140 % / 16,0 % DD; 3x/5 Slots +126 % / 16,0 %; 3x/6 Slots +127 % / 12,6 %; 3x/10 Slots +80 % / 5,6 %. Mehr Slots senken den Drawdown deutlich und kosten Gewinn; 4x -> 3x kostet ca. 10 % Gewinn bei gleichem Drawdown.

## Runde N15/N16 (12.12.2026): Coin-Liste nach NFI (1m-Detail-Backtest, Gewinn % bei 10.000 USD Start / Drawdown)

| Variante | 28.10.-09.12.2026 | rec (Aug.-Dez. 2026) |
|---|---|---|
| ALT: v18.0.241, 4x, 5 Slots, 86 Coins, erweiterte Top-Liste | 45 Trades, +10,0 % / 29,1 % | 79 Trades, +77,8 % / 32,8 % |
| NEU: v18.1.16, 3x, 8 Slots, 75 Coins, erweiterte Top-Liste | 47 Trades, +28,7 % / 10,5 % | 122 Trades, +109,5 % / 8,5 % |
| NEU nach NFI: 75 Coins, Signale 141-145 nur auf NFIs 54 Top-Coins | 40 Trades, +28,3 % / 3,5 % | 111 Trades, +91,4 % / 8,5 % |
| NEU nach NFI: 56 Coins (in mind. einer NFI-Liste, ohne NFI-Blacklist), Top-Liste NFI | 36 Trades, +30,0 % / 2,6 % | 98 Trades, +83,3 % / 5,7 % |

Vorbehalt: 1m-Backtests ueberschaetzen Gewinne (Faktor ca. 2-3 gegenueber Live) und unterschaetzen den Drawdown; zwei Fenster. NFI-Coin-Quellen: README (40-80 Pairs), `configs/pairlist-static-kraken-spot-usd.json` (71), `configs/blacklist-kraken.json` (u. a. CHZ, FET, FLOW, STX, TRUMP), `top_coins_mode_coins` (54).
Paket `deploy/nfi_toplist_update.py` (Klasse `NFI_KF_V23M65L3N`, 56 Coins).

## Live-Stand 12.12.2026

- 09:02 UTC: `deploy/nfi_autoupdate.py --setup` (max_open_trades 8 -> 6, NFI-Kraken-Blacklist 71 Eintraege, Cron taeglich 05:17: Update hoechstens 1x pro Woche, nur ohne offene Trades, mit Wegwerf-Container-Test, Heartbeat-Pruefung und Rueckweg; kein Telegram).
- 09:05 UTC: `deploy/nfi_toplist_update.py` -> Klasse `NFI_KF_V23M65L3N` (NFI-Top-Coin-Liste fuer Signale 141-145), 56 Coins. Log bestaetigt `Using resolved strategy NFI_KF_V23M65L3N`, `max_open_trades: 6`.
- Aktuelle Live-Konfiguration: NFI v18.1.16, Signal 65 aus, Hebel max. 3x, 6 Slots, 56 Coins, NFI-Blacklist.

## Screening einfacher Trend-Strategien (12.12.2026, `tools/ScreenStrategies.py`)

Tageskerzen, nur Long, ohne Hebel, 32 liquide Kraken-Futures-Coins, 8 Slots, `stake_amount: unlimited`, 10.000 USD Start. Gewinn % / Drawdown %:

| Strategie | 2023 (ab 01.03.) | 2024 | 2025 | 2026 (bis 09.12.) | gesamt 03/2023-12/2026 |
|---|---|---|---|---|---|
| Donchian 55/20 | +40 / 11 | +64 / 11 | +64 / 19 | +0,7 / 21 | +223 / 19,5 (97 Trades) |
| Kurs > SMA100 | +51 / 25 | +58 / 19 | +75 / 30 | −9,7 / 38 | +262 / 31,5 (292 Trades) |
| Kurs > SMA200 | +39 / 26 | +102 / 19 | +6 / 58 | −38,6 / 43 | +46 / 36,8 (243 Trades) |
| Kaufen und Halten (Durchschnitt der Coins) | +29 | +72 | −23 | −31 | |

Vorbehalt: Ueberlebens-Verzerrung (nur heute gelistete Coins), vier Jahre, keine Spreads/Funding-Effekte im Live-Sinn. Nur als Gegenprobe zu NFI/NASMAO gedacht; Pruefung nur per Dry-Run.
