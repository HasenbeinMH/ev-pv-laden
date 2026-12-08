# Changelog

Alle nennenswerten Aenderungen des Add-ons EV PV-Laden.
Format angelehnt an [Keep a Changelog](https://keepachangelog.com/de/1.1.0/).

## [0.19.1] - 2026-12-08

„Laden bis“ erreicht schaltet auf Stopp.

- **Stopp nach „Laden bis“:** Ist der Ladestand erreicht, schaltet das Add-on jetzt selbst auf Stopp (Schalter „Laden gestartet“ geht aus). Bisher blieb es gestartet, nur die Freigabe war weg
- **Anzeige:** „fertig: Laden bis … erreicht – gestoppt“ bis zum Abstecken; ein neuer Start wird abgelehnt, solange der Ladestand darüber liegt
- Nachlaufende Leistung direkt nach diesem Stopp wird nicht als Ladung über die go-e-App gedeutet

## [0.19.0] - 2026-11-29

„Laden bis“ gilt in jedem Lademodus.

- **„Laden bis“ in jedem Modus:** Der Ladestand, bis zu dem geladen wird, wirkte bisher nur im Modus „Zielzeit“. Jetzt gilt er auch in Nur PV, Min + PV und Sofort: Ist er erreicht, endet die Ladung („fertig“, keine Freigabe mehr). Erst Abstecken oder ein neuer Start macht das Ziel wieder offen
- **Start abgelehnt, wenn das Ziel schon erreicht ist:** mit Hinweis, „Laden bis“ höher zu setzen oder den Ladestand zu korrigieren
- **Meldung „Ladestand erreicht“** (event.ev_pv_laden_ladung) kommt jetzt in jedem Lademodus – die Telegram-Automation aus `docs/automationen.yaml` bleibt unverändert
- **Oberfläche:** „Laden bis“ steht in der Dashboard-Karte bei jedem Lademodus und im Reiter „Laden“ über dem Stellglied; die Marke im Ladebalken des Autos gilt jetzt für jeden Modus
- **Restladedauer** rechnet bis zum kleineren Wert aus „Laden bis“ und dem Ladelimit des Autos

## [0.18.3] - 2026-11-10

Oberfläche pausiert im Hintergrund, Obergrenzen für Abhängigkeiten. Am Regelverhalten ändert sich nichts.

- **Oberfläche:** Ist der Browser-Tab nicht sichtbar, fragt die Seite keine Daten mehr ab (bisher alle 2 s, auch im Hintergrund). Beim Zurückkehren wird sofort aufgefrischt. Eine dauerhaft angezeigte Seite (Wandtablet) läuft unverändert weiter
- **Abhängigkeiten:** Obergrenzen für jinja2 (<4), aiohttp (<4) und aiomqtt (<3). Kleine Updates kommen beim Bau des Images weiter automatisch, ein großer Versionssprung mit geänderten Schnittstellen nicht mehr ungetestet

## [0.18.2] - 2026-11-10

Ereignisse aufräumen, kleine Robustheitskorrekturen. Am Regelverhalten ändert sich nichts.

- **Ereignisse nach 90 Tagen löschen:** Die Ereignisliste (Seite „Diagnose“) wuchs bisher unbegrenzt. Jetzt wird beim Start und einmal am Tag alles gelöscht, was älter als 90 Tage ist. Bilanz, Zähler und Ladevorgänge bleiben unberührt
- **Tageskurve, Ladekurve, Prognose:** Die Web-Anfrage liest eine Kopie der Minutenwerte – vermeidet einen seltenen Fehler beim Minutenwechsel, wenn der Zyklus gleichzeitig einen Wert anhängt
- **Schreibaufträge:** Befehle an Home Assistant und MQTT-Ereignisse halten ihre Task-Referenz, damit kein laufender Auftrag vorzeitig weggeräumt werden kann

## [0.18.1] - 2026-11-04

Entladesperre nach einem Verbindungsabbruch sofort wiederherstellen (nur Doku/HA-Vorlagen, das Add-on selbst ist unverändert).

- **Anlass:** Am 04.11. war der Wechselrichter knapp 2 min per Modbus nicht erreichbar. Danach stand die Entladegrenze auf 5000 W (Steuermodus blieb „Remote Control“), und der Hausakku lieferte ~5 kW ins Auto – Automation F hätte erst beim nächsten 30-min-Lauf nachgestellt
- **`docs/batterie_steuerung.yaml`, Automation F:** zusätzlich ausgelöst, sobald sich Entladegrenze oder Steuermodus ändern – die Sperre steht nach etwa 5 s wieder
- **Neue Automation G (Rückmeldeüberwachung):** Sperre angefordert, Akku entlädt trotzdem mehr als 300 W (30 s) → Meldung in HA und F erneut auslösen. G schreibt nicht selbst auf den Wechselrichter

## [0.18.0] - 2026-10-24

Restladedauer bis zum Ladelimit des Autos.

- **Neue Option `sensor_auto_ladelimit`** (optional): das AC-Ladelimit des Autos aus HA, vorbelegt mit `number.ev3_ac_ladelimit`. Dort hört das Auto von selbst auf zu laden
- **Auto-Kachel:** Während der Ladung steht z. B. „bis 80 % (Ladelimit Auto) ≈ 38 min“ – gerechnet aus der SoC-Hochrechnung (Wallbox-Zähler) und der aktuellen Ladeleistung. Ohne Option rechnet das Add-on bis 100 %; ohne bekannten Ladestand oder unter 500 W steht nichts da
- Bewusst eigene Rechnung statt der Schätzung des Autos aus der Hersteller-Cloud: Die wird beim Laden nicht aktualisiert (am 24.10. stand sie die ganze Ladung über auf 45 min)
- **Ladekurve:** Die Zeitachse war bei längeren Ladungen nicht lesbar (Uhrzeiten alle 2 min lückenlos nebeneinander). Jetzt höchstens etwa 4–5 Marken in runden Abständen (5, 10, 15 … min)

## [0.17.1] - 2026-10-24

- **„Auto fertig geladen“ auch bei einer Ladung über die go-e-App:** Erkennt das Add-on eine Ladung von außen, gibt es selbst nicht frei – die Meldung kam dann nie. Jetzt zählt in diesem Fall die Wallbox: Wechselt der Status auf „Abgeschlossen“, während `frc` nicht auf „gesperrt“ steht, ist das Auto voll. Ein Stopp in der App (`frc=1`, kommt etwa 1 s vor „Abgeschlossen“) bleibt keine Fertig-Meldung
- `docs/M5_Inbetriebnahme.md`: Laden ohne Add-on (Start in der App, Erkennung „von außen“), Entladesperre beim Laden mit Zeiten, das EV3 regelt nach wenigen Sekunden selbst von 23 auf 19 A je Phase

## [0.17.0] - 2026-10-24

Entladesperre des Hausakkus im Energiefluss.

- **Neue Optionen `akku_steuermodus` und `akku_entladegrenze`** (optional): die Stellung am Wechselrichter. Gesperrt heißt: Entladegrenze 0 W **und** Steuermodus „Remote Control“ (SolarEdge – nur in diesem Modus gilt die Grenze). Vorbelegt mit `select.solaredge_storage_control_mode` und `number.solaredge_storage_remote_discharge_limit`; leer lassen, wenn es keine Sperre gibt
- **Energiefluss:** Bei Sperre ein Schloss oben rechts im Knoten Hausakku und „gesperrt“ statt „ruht“ – lädt der Akku aus PV weiter, steht da „lädt · gesperrt“. Ebenso in der Kachel Hausakku
- Nur Anzeige: Das Add-on schreibt nichts auf den Wechselrichter, die Sperre setzt weiterhin HA (Vorlage `docs/batterie_steuerung.yaml`)

## [0.16.2] - 2026-10-24

Fertig-Erkennung für „Abgeschlossen“, SoC-Sensor beim Anstecken, Ergebnisse der ersten Inbetriebnahme.

- **Batterie-Auto vom Sensor beim Anstecken:** Bisher übernahm das Add-on nur Sensorwerte, die *nach* dem Anstecken neu kamen. Die Hersteller-Cloud meldet den Ladestand aber meist nach dem Abstellen und dann lange nicht mehr – der Ladestand blieb leer. Jetzt gilt beim Anstecken der letzte Sensorwert, wenn er nach dem Abstecken kam; ein Wert von davor nicht (das Auto kann seitdem gefahren sein). Die Anzeige nennt den Zeitpunkt des Sensorwerts, z. B. „Sensor 67,5 % (Fr., 16:56), hochgerechnet“. Ohne Ladestand steht da, warum („wird beim Anstecken übernommen“ bzw. „älter als das Abstecken – bitte eintragen“). Eine Eingabe hat weiter Vorrang
- Nach einem Neustart überschreibt der alte Sensorwert keine neuere Eingabe mehr
- **„Auto fertig geladen“ kam nie:** Die Erkennung suchte nach „beendet“/„complete“, die go-e meldet auf Deutsch aber „Abgeschlossen“. Dieselbe Meldung kommt allerdings auch nach einem **Stopp** (Wallbox gesperrt). Deshalb zählt jetzt nur der Wechsel auf „Abgeschlossen“, während das Add-on freigibt – ein Stopp ist keine Fertig-Meldung mehr
- **Wiederanlauf:** „Abgeschlossen“ gilt nicht mehr pauschal als „Auto will nicht“ – so meldet die go-e auch eine Pause, also genau den Fall, in dem sie nicht wieder anläuft. Ausgenommen ist ein Auto, das als voll erkannt wurde
- `docs/M5_Inbetriebnahme.md`: Ergebnisse von Schritt 0 und 1 (Schreibweg, Stopp = gesperrt, Watchdog der go-e ~11 s statt ~5 s), Statustexte der Wallbox
- README: Watchdog der go-e ~10 s
- `docs/batterie_steuerung.yaml`: Vorlage B (Sperre Auto aufheben) löst jetzt auf jeden Zustand aus, der 3 min ansteht – vorher blieb die Sperre bei 2 → 4 → 1 (fertig, dann abgesteckt) stehen. Fahrzeugstatus-Codes geprüft (3 angesteckt, 2 lädt, 4 nach Stopp/fertig)

## [0.16.1] - 2026-10-16

PV-Prognose: Messung überwacht, Morgentau nachjustiert.

- **Warnung, wenn die PV-Messung fehlt:** Das Add-on prüft beim Training und bei der täglichen Sauberkeit, ob die Messwerte in der HA-Statistik aktuell sind. Sind sie älter als 2 Tage, steht eine Warnung im Protokoll und in den Ereignissen, und die Kachel „Modell“ (Reiter Prognose) zeigt „Messung fehlt“. Anlass: Ein Recorder-Ausschluss hatte die DC-Leistung vom 07.10. bis 16.10. aus der Statistik genommen – das Modell lernte nichts nach, ohne dass es auffiel
- **Morgentau-Faktor 0,9 statt 0,7:** Mit dem neuen Wettermodell (ECMWF + ICON) machte 0,7 den Tagesfehler im Winterhalbjahr schlechter (1,37 statt 1,24 kWh); 0,9 trifft die Morgenstunden am besten
- **Nachtwetter für den Tau aus ECMWF + ICON** (wie die Einstrahlung, Option `wettermodell`) statt best_match – dort sprangen die Wolken von Abruf zu Abruf, die Tau-Einstufung wechselte fast stündlich
- Details: `docs/PV_Modell.md`, Abschnitte „Morgentau“ und „Messung überwacht“

## [0.16.0] - 2026-10-08

Besseres Wettermodell für die PV-Prognose.

- **Neue Option `wettermodell`**, Standard **Mittel aus ECMWF und ICON**. Bisher kam die Einstrahlung aus Open-Meteo „best_match“ – für diesen Standort das niederländische KNMI-Modell, im Vergleich das schlechteste. Auswertung über 259 Tage 2026, die das Modell nie gesehen hat: Tagesfehler **1,62 statt 2,64 kWh** (etwa 39 % genauer); mit der Prognose vom Vortag 2,0 statt 3,1 kWh
- Prognose und Training nutzen dasselbe Wettermodell. Nach dem Update (und bei jeder Änderung der Option) **trainiert das Modell einmal neu** – das dauert ein paar Minuten
- Weitere Werte: `best_match` (wie bisher), `ecmwf`, `icon`
- Reiter Prognose: die Kachel „Modell“ zeigt das Wettermodell
- Details und alle verglichenen Modelle: `docs/PV_Modell.md`, Abschnitt „Wettermodell“

## [0.15.4] - 2026-10-08

- **Lebenszeichen der Wallbox korrigiert:** Bisher diente die „Zeit seit Boot“ als Lebenszeichen – marq24 liefert sie aber in Stunden, sie ändert sich also nur stündlich. Im Leerlauf stand die Wallbox deshalb auf rot und ihre Werte (Ladeleistung, Fahrzeugstatus …) galten als veraltet; der Treiber hätte nicht gestartet. Jetzt zählen die Spannungen L1–L3 und N (ändern sich alle paar Sekunden)
- Wallbox-Werte gelten 60 s als aktuell (vorher 15 s) – beim Laden ändert sich die Ladeleistung ohnehin jede Sekunde
- Vorlage „Ladung fertig“ (`docs/automationen.yaml`): Telegram mit Ziel-Chat, native Bedingung, „Ladestand“ statt „SoC“

## [0.15.3] - 2026-10-08

- Dashboard, Diagramm „Heute“: Die PV-Prognose steht im Tooltip als **kWh je Stunde** statt W. Auf der kW-Achse bleibt sie als mittlere Leistung der Stunde eingezeichnet, damit sie zur gemessenen Leistung passt

## [0.15.2] - 2026-10-07

- Vorlage „Lade-Vorschau abends“ (`docs/automationen.yaml`, Nr. 3) jetzt per **Telegram** mit `parse_mode: plain_text` (bei MarkdownV2 lehnt Telegram die Punkte ab) und **nur, wenn ab morgen mindestens ein Tag „mäßig“ oder „lohnt sich“ ist**
- Am Add-on selbst keine Änderung

## [0.15.1] - 2026-10-07

- 7-Tage-Vorschau gerechnet wie **„Min + PV“**: Fürs Auto zählt jeder PV-Rest nach Hausverbrauch und Hausakku, nicht nur Stunden ab 1,4 kW. Mit der strengen Rechnung blieb im Oktober praktisch nichts übrig
- Ampel: lohnt sich ab **3 kWh**, mäßig ab **1 kWh**

## [0.15.0] - 2026-10-07

7-Tage-Vorschau: lohnt sich das Laden?

- Die eigene PV-Prognose rechnet jetzt **8 Tage** (heute + 7)
- **Reiter Prognose:** neue Tabelle je Tag mit PV, Nachladen des Hausakkus, **Überschuss fürs Auto** und Ampel (lohnt sich ab 6 kWh · mäßig ab 2 kWh · kaum)
- Überschuss = PV – typischer Hausverbrauch je Uhrzeit (Mittel der letzten 4 Wochen aus der HA-Statistik, ohne Auto) – Tagesbedarf des Hausakkus (mittlere Entladung der letzten 14 Tage). Fürs Auto zählen nur Stunden ab 1,4 kW (kleinste Ladeleistung)
- **HA-Sensor** „PV fürs Auto (7 Tage)“ (`sensor.ev_pv_laden_pv_woche_auto`) mit Attribut `tage`; Vorlage für einen Push jeden Abend um 19:00 in `docs/automationen.yaml` (Nr. 3)
- Ab Tag 4 wird die Wetterprognose spürbar unsicherer

## [0.14.0] - 2026-10-07

Morgentau in der PV-Prognose.

- **Morgentau-Korrektur:** Nach klaren, feuchten, windstillen Nächten liegt im Winterhalbjahr (Okt–März) morgens Tau auf den Modulen. Die eigene Prognose rechnet dann die ersten 4 Sonnenstunden mit dem Faktor 0,7. Die Nacht wird aus Taupunkt, Wolken, Wind und Regen der Open-Meteo-Prognose eingestuft (Tau wahrscheinlich / möglich / trocken / nass)
- **Protokoll je Tag:** Einstufung, Merkmale der Nacht und Morgenprognose ohne/mit Korrektur stehen im Protokoll und in den Ereignissen und werden 120 Tage gespeichert – Grundlage zum Nachjustieren des Faktors
- Reiter Prognose: Hinweis „Morgentau heute: Vormittag bis HH:MM ×0,7“
- Details: `docs/PV_Modell.md`, Abschnitt „Morgentau“

## [0.13.6] - 2026-10-07

- **Protokoll:** Die Meldung „keine Prognose im Energie-Dashboard zugeordnet“ kam alle 15 Minuten, obwohl dort die eigene Integration eingetragen ist. Das ist gewollt und kein Fehler mehr; Meldungen zur HA-Prognose erscheinen nur noch, wenn sich etwas ändert
- **Nach einem Neustart des HA-Hosts** starten Training, Sauberkeit und eigene Prognose sofort. Vorher konnten sie sich um bis zu 6 h (Training), 24 h (Sauberkeit) bzw. 1 h (Prognose) verzögern, weil die Zeitgeber an der Laufzeit seit Systemstart hingen

## [0.13.5] - 2026-10-06

- Entwicklung: Auswertung, wie Morgentau die Prognose der Morgenstunden beeinflusst (`dev/modell/tau.py`). Ergebnis: nur im Winterhalbjahr spürbar, Tagesprognose kaum betroffen – am Add-on selbst keine Änderung

## [0.13.4] - 2026-10-06

- Reiter Prognose: Balken in **kWh je Stunde** statt W, Tooltip zeigt die Stunde (z. B. „13–14 Uhr“)

## [0.13.3] - 2026-10-06

- Start/Stopp nur noch in der Lademodus-Karte, nicht mehr doppelt in der Autokarte

## [0.13.2] - 2026-10-06

- Einstellung im Modus Zielzeit heißt jetzt **„Laden bis“** (auch HA-Entität, Entitäts-ID unverändert)
- Autokarte: Hinweise sprechen vom **Ladestand** des Autos („Ladestand unter ‚Details‘ eintragen“)

## [0.13.1] - 2026-10-06

- **„Ziel-SoC“ heißt jetzt „Ladestand“** – im Dashboard, im Reiter Laden, als Name der HA-Entität und in den Meldungen („Ladestand erreicht“). Die Entitäts-ID bleibt gleich, bestehende Automationen laufen weiter
- **„SoC Auto“ heißt jetzt „Batterie-Auto“** (aktueller Stand des Autos), ebenfalls mit gleicher Entitäts-ID

## [0.13.0] - 2026-10-06

Start/Stopp und neues Dashboard.

- **Start/Stopp wie an einer Maschine:** Lademodus und Einstellungen wählen und prüfen, dann **Start**. Während der Ladung sind Modus und Einstellungen gesperrt – zum Ändern erst **Stopp**. Abstecken stoppt automatisch, jede Ladung braucht einen neuen Start. Der Zustand bleibt über einen Neustart des Add-ons erhalten
- **Gestoppt** = Wallbox gesperrt (ersetzt den Modus „Aus“)
- **Ladung über die go-e-App:** Ist HA nicht verfügbar, kann die Ladung direkt in der go-e-App freigegeben werden. Kommt das Add-on danach wieder (Neustart oder Wiederverbindung) und die Wallbox lädt ohne Start im Add-on, greift es bis zum Abstecken nicht ein. Läuft HA normal, gilt die Bedienung im Add-on
- HA: neuer Schalter **„Laden gestartet“** (`switch.ev_pv_laden_laden`); Änderungen an Lademodus und Einstellungen werden während der Ladung abgelehnt
- **Dashboard:** Kennzahlen zweizeilig über dem Energiefluss – oben Haus · Hausakku · Auto, darunter **PV-Prognose heute** (mit „bis jetzt x von y kWh“) · PV. Lademodus-Karte: Modi kompakt, darunter die **Einstellungen des gewählten Modus direkt bearbeitbar**, großer Start/Stopp-Knopf; in der Autokarte ebenfalls Start/Stopp
- **Ladekurve** in der Autokarte: Linien für Leistung (kW), Ladestrom je Phase (A) und geladene Energie (kWh) seit Beginn der laufenden Ladung; der Strom wird auch im Tagesverlauf mitgeschrieben und nach einem Neustart aus der HA-Historie nachgeladen
- Passt ohne Scrollen auf Full HD (nutzt die volle Breite) und ab 1366 × 768

## Integration 0.1.1 - 2026-10-06

- „EV PV-Laden Prognose“ hat jetzt Icon und Logo (Ordner `brand/`, ab HA 2026.3)
- Einrichtung: eigene Meldung, wenn das Add-on erreichbar, aber älter als 0.12.0 ist

## [0.12.0] - 2026-10-06

PV-Prognose im Energie-Dashboard.

- **Neue HA-Integration „EV PV-Laden Prognose“** (im selben Repository, über HACS installierbar): Sie holt die Stundenprognose des eigenen Modells alle 15 min vom Add-on und
  - stellt sie dem **Energie-Dashboard** als „Prognose der Solarproduktion“ bereit,
  - liefert Sensoren: heute, Rest heute, morgen, aktuelle Stunde, nächste Stunde, nächste 3 Stunden (kWh); die Stundenwerte stehen als Attribut `wh_hours` am Sensor „Heute“ (z. B. für ApexCharts oder Automationen)
- Add-on: neue Schnittstelle `/api/prognose/stunden` für die Integration
- Ist die Integration im Energie-Dashboard zugeordnet, rechnet das Add-on die eigene Prognose aus der HA-Prognose heraus – der Vergleich läuft nicht im Kreis

## [0.11.2] - 2026-10-06

- Reiter Prognose → PV-Anlage: Tabelle der Dachflächen mit Neigung, Ausrichtung (Azimut mit Himmelsrichtung) und Leistung, dazu die Summe – aus den Add-on-Optionen `pv_flaechen`

## [0.11.1] - 2026-10-05

- **Schalter „Nachtladen“** direkt im Dashboard unter den Lademodi und in HA (`switch.ev_pv_laden_nachtladen`): *an* = ohne PV voll aus dem Netz, *aus* = Pause bis wieder PV da ist (Standard)
- Gilt für *Nur PV* und *Min + PV*. Die Auswahl „Mindestleistung weiter“ entfällt; war sie gespeichert, steht der Schalter auf *aus*. Die HA-Auswahl „Min + PV ohne PV“ wird entfernt

## [0.11.0] - 2026-10-05

Min + PV: Verhalten ohne PV.

- Neue Einstellung **„Min + PV, wenn keine PV da ist“** (Einstellungen und HA-Auswahl „Min + PV ohne PV“):
  - *Mindestleistung weiter* – wie bisher, 6 A aus dem Netz
  - *voll aus dem Netz* – ohne PV mit voller Leistung laden (wie Sofort), morgens zurück zu Min + PV
  - *Pause bis PV da ist* – ohne PV nicht laden, morgens startet Min + PV von selbst
- „Keine PV“ wird an der gemessenen PV-Leistung erkannt, mit Hysterese: unter 50 W für 15 min, „PV wieder da“ über 300 W für 5 min (alle Werte einstellbar). Ohne PV-Sensor bleibt Min + PV unverändert

## [0.10.5] - 2026-10-05

- Reiter Prognose: die **gemessene PV-Erzeugung von heute** steht als grüne Stundenbalken neben der Prognose; im Kopf „bis jetzt gemessen … gegenüber Prognose … (±x %)“
- Dashboard „Heute“: die PV-Prognose als gestrichelte Linie über der gemessenen PV-Kurve – Abweichungen sieht man ohne Reiterwechsel

## [0.10.4] - 2026-10-04

- Dashboard „Heute“: Nach einem Neustart oder Update lädt das Add-on den Verlauf seit Mitternacht aus der HA-Historie nach (PV, Haus, Auto) – die Kurve beginnt nicht mehr erst beim Add-on-Start
- y-Achse der Tageskurve mit Nachkommastelle (0,5 / 1 / 1,5 kW statt „1 kW, 1 kW, 2 kW“)

## [0.10.3] - 2026-10-04

Gemeinsame Zähler mit dem EV Tracker.

- Neue HA-Zähler **„EV Tracker: PV ins Auto“** (`sensor.ev_pv_laden_tracker_kwh_pv`) und **„EV Tracker: Netz ins Auto“** (`sensor.ev_pv_laden_tracker_kwh_netz`) – mit derselben Aufteilung wie die Einzelladungen (Hausakku zählt als PV, bei `akku_als_netz: true` als Netz). Im EV Tracker unter Einstellungen als „PV ins Auto“ und „Netz ins Auto“ eintragen: Dann zieht sein Monatsimport die Einzelladungen von genau diesen Zählern ab, nichts wird doppelt oder gar nicht gezählt
- Status der Übergabe in HA: „EV Tracker: Übergabe“ (alles übergeben / n offen / Fehlertext), „offene Ladungen“ und „zuletzt übergeben“
- Ladebeginn und -ende gehen als Ortszeit ohne Zeitzone an den Tracker – wie bei dessen HA-Vorlage; vorher hing die Uhrzeit von der Zeitzone im Tracker-Container ab

## [0.10.2] - 2026-10-04

- Reiter Laden → Ladevorgänge: Knopf **„Verbindung testen“** prüft Adresse und Token des EV Trackers. Gesendet wird eine leere Testladung – der Tracker lehnt sie nach der Token-Prüfung ab (422) und speichert nichts. Ergebnis: „Verbindung in Ordnung“, „Token abgelehnt“ oder „nicht erreichbar“; es steht auch im Ereignisprotokoll

## [0.10.1] - 2026-10-04

- Der Eintrag „EV PV-Laden“ in der Seitenleiste ist jetzt für alle Benutzer von Home Assistant sichtbar, nicht nur für Admins (`panel_admin: false`). Die Add-on-Optionen kann weiterhin nur ein Admin ändern; der feste Trockenlauf (`trockenlauf: true`) bleibt eine Sperre, die über die Oberfläche nicht aufgehoben werden kann

## [0.10.0] - 2026-10-04

Übergabe an den EV Tracker.

- Jeder beendete Ladevorgang geht automatisch an den EV Tracker (`POST /api/ladung` mit Bearer-Token): Start, Ende, kWh PV und kWh Netz. Den Preis des Netzanteils rechnet der Tracker mit seinem Tagestarif
- Der Hausakku zählt als PV (`akku_als_netz: false`, Standard) oder als Netz
- Sendepuffer: Ist der Tracker nicht erreichbar oder der Token falsch, bleibt der Vorgang offen und wird später erneut gesendet (Abstand wächst bis 1 h). Lehnt der Tracker die Daten ab, wird das vermerkt und nicht wiederholt. Erneutes Senden überschreibt im Tracker – nichts wird doppelt gezählt
- Neue Option `ev_tracker_fahrzeug` (Nummer oder Name, leer = Hauptfahrzeug)
- Ladevorgänge: neue Spalte „EV Tracker“ (übergeben / offen / abgelehnt) und Knopf „jetzt senden“
- **Neues Dashboard** – alles auf einen Blick ohne Scrollen (ab 1366 × 768): Kacheln PV/Haus/Hausakku/Auto, Energiefluss, Autokarte (SoC mit Ziel, Ladeleistung, Status, Zielzeit-Plan, „Laden pausieren“), Lademodus, Tageskurve „Heute“ und Tagesbilanz ins Auto mit PV-Anteil; Uhr im Kopf
- Reiter neu geordnet: Dashboard · Laden (Modus, Stellglied, Zielzeit, Entscheidung, Ladevorgänge) · Verlauf · Prognose · Einstellungen · Diagnose
- Energiefluss mit zentralem Netzknoten (Sternpunkt des Hausnetzes): PV, Netz und Hausakku speisen ein, Haus und Auto beziehen – das Haus hat jetzt eine eigene Kachel

## [0.9.0] - 2026-10-04

Bedienung aus Home Assistant, Trockenlauf-Schalter, Meldungen.

- **HA-Entitäten zum Bedienen:** Lademodus und Treiber (Auswahl), Trockenlauf (Schalter), Hausakku-Schwelle, SoC Auto, Ziel-SoC, Zielzeit-Puffer (Zahl), Abfahrt (Text HH:MM). HA zeigt immer den Wert, den das Add-on übernommen hat – ungültige Eingaben werden abgelehnt und im Ereignisprotokoll vermerkt. Der bisherige Sensor „Lademodus“ entfällt (ersetzt durch die Auswahl)
- **Trockenlauf in zwei Stufen** (wie Hauptschalter und Betriebsartenwahl): `trockenlauf: true` in den Optionen sperrt fest. Ist die Option aus, wird der Trockenlauf in der Oberfläche (Klick auf das Kennzeichen oben) oder in HA geschaltet – Anfangswert „an“, gespeichert. Beim Einschalten sperrt Treiber A vorher die Ladung
- **Meldungen:** `event.ev_pv_laden_ladung` mit „fertig“ (Fahrzeug meldet Ladung beendet) und „ziel_erreicht“ (Zielzeit), je einmal pro Ansteckvorgang, mit kWh, PV-Anteil und SoC
- **Vorlagen** in `docs/automationen.yaml`: Watchdog (sperrt die Ladung, wenn das Add-on 2 min schweigt, und meldet per Telegram) und Telegram-Nachricht „Auto fertig geladen“

## [0.8.0] - 2026-10-04

Zielzeit / Ziel-SoC.

- **Modus Zielzeit:** Bis zum spätesten Start lädt das Add-on nur mit PV, danach mit voller Leistung aus dem Netz bis zum Ziel-SoC. Die Netzphase hält sich selbst, bis das Ziel erreicht oder das Auto abgesteckt ist – auch über die Abfahrtszeit hinaus. Danach weiter wie „Nur PV“
- Spätester Start = Abfahrt − benötigte kWh ÷ P_max − Puffer, neu gerechnet in jedem Zyklus (was die Sonne vorher lädt, schiebt ihn nach hinten). P_max = kleinerer Wert aus Auto (`ev_max_leistung_kw`, Standard 22) und Wallbox-Grenze (24 A dreiphasig = 16,6 kW)
- **SoC des Autos:** in der Oberfläche eintragen oder per Sensor (`sensor_auto_soc`); dazwischen rechnet der Zähler der Wallbox hoch (× Ladewirkungsgrad ÷ Akkukapazität). Beim Abstecken verfällt der Wert
- Ohne SoC lädt die Zielzeit nur mit PV und sagt warum – nie blind aus dem Netz
- PV-Prognose bis zur Abfahrt als Hinweis (noch nicht in der Planung)
- Neue HA-Sensoren: SoC Auto (geschätzt), Zielzeit: spätester Netzstart

## [0.7.0] - 2026-10-04

Treiber A als Ausweich und Erkennung, wenn die Ladung nach einer Pause nicht wieder anläuft.

- **Treiber A:** Das Add-on stellt den Ladestrom selbst – Standardmodus, fest dreiphasig, Start/Stopp über `frc`, Strom in 1-A-Stufen höchstens alle 10 s. Start erst ab 3 × 6 A (4,1 kW), die Stopp-Schwelle wandert mit derselben Hysterese mit
- Treiberwahl in der Oberfläche (Lademodus → Stellglied); gewechselt wird nur, wenn gerade nicht geladen wird
- **Wiederanlauf-Erkennung** (Treiber ids, bekanntes Problem FW 59.4): Freigabe da, Auto steckt, lädt aber nicht seit 5 min → nur melden, `fup` kurz umschalten oder nach 2 erfolglosen Versuchen bis zum Abstecken auf Treiber A (Standard). Einstellbar in den Strategie-Parametern
- Treiber A sperrt die Ladung beim Beenden des Add-ons – er hat keinen go-e-Watchdog wie ids
- go-e-Grund aus `sensor.goe_…_modelstatus_value` (die Code-Entity ist ab Werk deaktiviert), neu: Fahrzeugstatus `…_car_value`

## [0.6.1] - 2026-10-04

- Hausverbrauch im Energiefluss aus eigenem Sensor (`sensor_haus`). Misst er hinter dem Netzzähler und damit die Wallbox mit (`sensor_haus_enthaelt_auto: true`), zieht das Add-on die Ladeleistung ab. Ohne Sensor wird der Hausverbrauch wie bisher aus PV, Netz, Akku und Auto berechnet.

## [0.6.0] - 2026-10-04

Eigenes PV-Prognosemodell, auf die Anlage zugeschnitten (Details: `docs/PV_Modell.md`).

- PV-Prognose = Open-Meteo-Einstrahlung je Dachfläche × gelerntes Kennfeld (Verschattung je Sonnenstand, Wirkungsgrad, Laub im Sommer). Das Add-on trainiert es selbst aus der HA-Statistik (bis 3 Jahre) – im Test rund ein Viertel genauer als die Standardrechnung
- Sauberkeit der Anlage wird laufend geschätzt: Anzeige, Verlauf, Reinigungshinweis und Knopf „Anlage gereinigt“ (hebt die Prognose an)
- Prognose-Diagramm mit Vergleich zur HA-Prognose (Energie-Dashboard)
- Neue HA-Sensoren: PV-Prognose heute / Rest heute / morgen, PV-Sauberkeit
- Neue Optionen: `pv_flaechen` (Neigung, Azimut, kWp je Fläche) und die Sensoren der gemessenen PV-Erzeugung

## [0.5.1] - 2026-10-03

- Icon und Logo für den Add-on-Store, Symbol auch oben links in der Oberfläche

## [0.5.0] - 2026-10-03

Neue Oberfläche im Stil von [eedc](https://github.com/supernova1963/eedc-homeassistant).

- Reiter Live / Bilanz / Ladevorgänge / Diagnose, Kennzahl-Kacheln, Hell/Dunkel-Umschalter
- Energiefluss: PV, Netz, Hausakku, Haus und Auto mit animierten Linien; unter dem Auto die Aufteilung PV/Akku/Netz
- PV-Prognose aus Home Assistant: Rest heute, morgen, Stundenwerte als Diagramm.
  Voraussetzung: Prognose im Energie-Dashboard der PV-Quelle zugeordnet
- Texte mit echten Umlauten

## [0.4.0] - 2026-10-03

Treiber „ids“ – **kann jetzt auf die Wallbox schreiben, aber nur mit `trockenlauf: false`.**
Standard bleibt der Trockenlauf; die Oberfläche zeigt unter „Stellglied“, was geschrieben würde.
Vor dem Scharfschalten: `docs/M5_Inbetriebnahme.md`.

- Treiber ids: go-e im Eco-Modus, das Add-on sendet alle 2 s einen virtuellen Netzwert (pGrid = P_auto − P_erlaubt)
- Sollkonfiguration der go-e (lmo, fup, frc, psm, frm, amp) wird überwacht und bei Abweichung nachgestellt
- Sofort: fest dreiphasig mit Maximalstrom; Aus: Laden gesperrt
- Harte Grenzen: amp einphasig begrenzt (Schieflast/Fahrzeug), Überstrom → Laden gesperrt und verriegelt
- Neue Option `ids_ppv_senden` (echte PV-Leistung als pPv oder 0)

## [0.3.0] - 2026-10-03

Strategie im Trockenlauf – rechnet und zeigt, schreibt aber nichts auf die Wallbox.

- Berechnet die erlaubte Ladeleistung: Hausakku zuerst bis zur SoC-Schwelle, darüber wird sein Überschuss zum Auto umgeleitet; Akku-Entladung zählt immer als Defizit
- Glättung, Start-/Stopp-Hysterese, Mindestladedauer und Mindestpause; Modi Aus, Nur PV, Min + PV, Sofort
- Veraltete Messwerte: kein Überschuss, Stopp ohne Verzögerung
- Oberfläche: Moduswahl, Entscheidung mit Grund, Diagramm der letzten Stunde, Parameter
- HA-Entitäten: erlaubte Ladeleistung, virtueller Netzwert, Grund, Regelzustand, Modus, Treiber

## [0.2.0] - 2026-10-03

Bilanz PV/Akku/Netz – noch ohne Regelung. **Braucht den Mosquitto-Broker** (für die HA-Entitäten).

- Teilt die Ladeleistung je Sekunde in PV, Hausakku und Netz auf (Haus zuerst, Auto bekommt den Überschuss)
- Der Energiezähler der Wallbox führt: PV + Akku + Netz ergeben immer genau dessen Anstieg
- Zähler als HA-Entitäten per MQTT (Ladung PV/Hausakku/Netz, Ladeleistungen, Lebenszeichen) – springen nie zurück
- Tagesbilanz mit Plausibilitätsprüfung (Integral der Leistung) und einzelne Ladevorgänge
- Warnung, wenn `ama` der Wallbox von der konfigurierten Grenze abweicht
- Schreibt weiterhin nichts auf die Wallbox

## [0.1.0] - 2026-10-03

Geruest – noch ohne Regelung.

- Add-on mit Ingress-Oberflaeche, Konfiguration, Protokoll und Datenbank unter /data
- Liest die konfigurierten Messwerte live aus Home Assistant und zeigt Wert und Alter an
- Schreibt noch nichts auf die Wallbox
