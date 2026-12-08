# -*- coding: utf-8 -*-
"""
Version und Aenderungslog von EV PV-Laden.

Pflege bei einer neuen Version (wie beim EV Tracker):
  1. VERSION erhoehen (major.minor.patch), config.yaml "version:" mitziehen
  2. Oben in CHANGELOG einen neuen Eintrag einfuegen – neueste Version zuerst
  3. CHANGELOG.md (Update-Dialog des Add-on-Stores) passend ergaenzen
"""

VERSION = "0.19.1"

CHANGELOG = [
    {
        "version": "0.19.1",
        "datum": "2026-12-08",
        "titel": "\"Laden bis\" erreicht schaltet auf Stopp",
        "aenderungen": [
            "Ist \"Laden bis\" erreicht, schaltet das Add-on jetzt selbst auf Stopp (Schalter \"Laden gestartet\" geht aus) - bisher blieb es gestartet und nur die Freigabe war weg",
            "Anzeige bleibt \"fertig: Laden bis ... erreicht - gestoppt\" bis zum Abstecken; ein neuer Start wird abgelehnt, solange der Ladestand darueber liegt",
            "Nach dem Stopp durch \"Laden bis\" wird eine nachlaufende Leistung nicht als Ladung ueber die go-e-App gedeutet",
        ],
    },
    {
        "version": "0.19.0",
        "datum": "2026-11-29",
        "titel": "\"Laden bis\" gilt in jedem Lademodus",
        "aenderungen": [
            "\"Laden bis\" (Ladestand des Autos) wirkt jetzt in jedem Lademodus, nicht mehr nur in der Zielzeit: ist der Ladestand erreicht, endet die Ladung (Zustand \"fertig\", keine Freigabe mehr)",
            "Erst Abstecken oder ein neuer Start macht das Ziel wieder offen; ein Sensor, der danach kleinere Werte meldet, startet die Ladung nicht erneut",
            "Start wird abgelehnt, solange der Ladestand schon ueber \"Laden bis\" liegt - mit Hinweis, das Ziel hoeher zu setzen oder den Ladestand zu korrigieren",
            "Meldung \"Ladestand erreicht\" (event.ev_pv_laden_ladung) kommt jetzt in jedem Lademodus, nicht nur bei der Zielzeit",
            "Oberflaeche: \"Laden bis\" steht in der Dashboard-Karte bei jedem Modus und im Reiter Laden ueber dem Stellglied; die Marke im Ladebalken gilt fuer jeden Modus",
            "Restladedauer rechnet bis zum kleineren Wert aus \"Laden bis\" und dem Ladelimit des Autos",
        ],
    },
    {
        "version": "0.18.3",
        "datum": "2026-11-10",
        "titel": "Oberflaeche pausiert im Hintergrund, Obergrenzen fuer Abhaengigkeiten",
        "aenderungen": [
            "Oberflaeche: ist der Browser-Tab nicht sichtbar, werden keine Daten abgefragt; beim Zurueckkehren wird sofort aufgefrischt",
            "requirements.txt: Obergrenzen fuer jinja2 (<4), aiohttp (<4) und aiomqtt (<3) - ein grosser Versionssprung kommt nicht mehr ungetestet ins Image",
        ],
    },
    {
        "version": "0.18.2",
        "datum": "2026-11-10",
        "titel": "Ereignisse aufraeumen, kleine Robustheitskorrekturen",
        "aenderungen": [
            "Ereignisse (Protokoll der Oberflaeche) werden nach 90 Tagen geloescht - beim Start und einmal am Tag; vorher wuchs die Tabelle unbegrenzt",
            "Tageskurve/Ladekurve/Prognose: Web-Anfrage liest eine Kopie der Minutenwerte - vermeidet einen seltenen Fehler 500 beim Minutenwechsel",
            "Schreibauftraege an Home Assistant und MQTT-Ereignisse halten ihre Task-Referenz, damit kein laufender Auftrag weggeraeumt wird",
        ],
    },
    {
        "version": "0.18.1",
        "datum": "2026-11-04",
        "titel": "Entladesperre nach Verbindungsabbruch sofort wiederherstellen (Doku)",
        "aenderungen": [
            "docs/batterie_steuerung.yaml: Automation F zusaetzlich bei Aenderung von Entladegrenze oder Steuermodus - nach einem Modbus-Abbruch stand die Grenze auf 5000 W, der Akku lieferte ~5 kW ins Auto",
            "Neue Automation G: Rueckmeldeueberwachung - Sperre angefordert, Akku entlaedt > 300 W -> Meldung in HA und F erneut ausloesen",
        ],
    },
    {
        "version": "0.18.0",
        "datum": "2026-10-24",
        "titel": "Restladedauer bis zum Ladelimit des Autos",
        "aenderungen": [
            "Neue Option sensor_auto_ladelimit (optional, z. B. number.ev3_ac_ladelimit): AC-Ladelimit des Autos, dort hoert es von selbst auf",
            "Auto-Kachel: waehrend der Ladung 'bis 80 % (Ladelimit Auto) ~ 38 min' - aus der SoC-Hochrechnung und der aktuellen Ladeleistung; ohne Limit bis 100 %",
            "Eigene Rechnung statt der Schaetzung des Autos aus der Hersteller-Cloud - die wird beim Laden nicht aktualisiert",
            "Ladekurve: Zeitachse lesbar - hoechstens etwa 4-5 Marken in runden Abstaenden statt alle 2 min",
        ],
    },
    {
        "version": "0.17.1",
        "datum": "2026-10-24",
        "titel": "'Fertig geladen' auch bei Ladung ueber die go-e-App",
        "aenderungen": [
            "Meldung 'Auto fertig geladen' auch bei einer Ladung von aussen (go-e-App): statt der Freigabe des Add-ons zaehlt dann frc der Wallbox - frc=1 (in der App gestoppt) ist kein 'fertig'",
            "docs/M5_Inbetriebnahme.md: Laden ohne Add-on (Fall A), Entladesperre beim Laden, EV3 regelt selbst von 23 auf 19 A",
        ],
    },
    {
        "version": "0.17.0",
        "datum": "2026-10-24",
        "titel": "Entladesperre des Hausakkus im Energiefluss",
        "aenderungen": [
            "Neue Optionen akku_steuermodus und akku_entladegrenze (optional): Stellung am Wechselrichter. Gesperrt = Entladegrenze <= 0 W und Steuermodus 'Remote Control' (SolarEdge)",
            "Energiefluss: Schloss im Knoten Hausakku, Text 'gesperrt' bzw. 'laedt - gesperrt'; ebenso in der Kachel Hausakku",
            "Nur Anzeige - das Add-on schreibt nichts auf den Wechselrichter",
        ],
    },
    {
        "version": "0.16.2",
        "datum": "2026-10-24",
        "titel": "Fertig-Erkennung fuer 'Abgeschlossen', SoC-Sensor beim Anstecken",
        "aenderungen": [
            "Batterie-Auto: beim Anstecken gilt der letzte Sensorwert, wenn er nach dem Abstecken kam (bisher nur Werte, die nach dem Anstecken neu kamen - die Cloud meldet aber meist nur nach dem Abstellen). Anzeige mit Zeitpunkt des Sensorwerts; ohne Ladestand steht da, warum",
            "Nach einem Neustart ueberschreibt der alte Sensorwert keine neuere Eingabe mehr",
            "Meldung 'Auto fertig geladen' erkennt den Fahrzeugstatus 'Abgeschlossen' (bisher nur 'beendet'/'complete' - kam nie) und zaehlt nur den Wechsel darauf, waehrend das Add-on freigibt; nach einem Stopp meldet die go-e ebenfalls 'Abgeschlossen'",
            "Wiederanlauf: 'Abgeschlossen'/'Complete' gilt nicht mehr pauschal als 'Auto will nicht' (so meldet die go-e auch eine Pause); ausgenommen ist ein als voll erkanntes Auto",
            "docs/M5_Inbetriebnahme.md: Ergebnisse Schritt 0 und 1, Statustexte der Wallbox, Modus Aus = Stopp, Watchdog der go-e ~11 s",
            "docs/batterie_steuerung.yaml: Vorlage B loest auf jeden Zustand aus, der 3 min ansteht (vorher blieb die Sperre bei 2 -> 4 -> 1 stehen)",
        ],
    },
    {
        "version": "0.16.1",
        "datum": "2026-10-16",
        "titel": "PV-Prognose: Messung ueberwacht, Morgentau nachjustiert",
        "aenderungen": [
            "Warnung, wenn die PV-Messung in der HA-Statistik aelter als 2 Tage ist (Protokoll, Ereignisse, Kachel Modell: 'Messung fehlt') - Anlass: Recorder-Ausschluss nahm die DC-Leistung vom 07.10. bis 16.10. aus der Statistik",
            "Morgentau-Faktor 0,9 statt 0,7 - mit ECMWF + ICON verschlechterte 0,7 den Tagesfehler im Winterhalbjahr (1,37 statt 1,24 kWh)",
            "Nachtwetter fuer den Tau aus denselben Wettermodellen wie die Einstrahlung statt best_match (Tau-Klasse wechselte fast stuendlich)",
        ],
    },
    {
        "version": "0.16.0",
        "datum": "2026-10-08",
        "titel": "Besseres Wettermodell fuer die PV-Prognose",
        "aenderungen": [
            "Neue Option wettermodell: Standard Mittel aus ECMWF und ICON statt best_match (KNMI) - Auswertung 259 Tage 2026: Tagesfehler 1,62 statt 2,64 kWh (~39 % genauer)",
            "Training mit dem juengsten Lauf je Stunde des gewaehlten Wettermodells (previous-runs-api); bei Wechsel der Option trainiert das Modell neu",
            "Reiter Prognose: Kachel Modell zeigt das Wettermodell",
            "dev/modell/wettermodelle*.py: Vergleich der Wettermodelle",
        ],
    },
    {
        "version": "0.15.4",
        "datum": "2026-10-08",
        "titel": "Lebenszeichen der Wallbox",
        "aenderungen": [
            "Lebenszeichen der Wallbox = Spannungen L1-L3 und N statt 'Zeit seit Boot' (marq24 liefert diese in Stunden, aendert sich nur stuendlich) - die Wallbox stand dadurch im Leerlauf auf rot und ihre Werte galten als veraltet",
            "Wallbox-Werte gelten 60 s als aktuell (vorher 15 s)",
            "docs/automationen.yaml: Ladung fertig per Telegram mit Ziel-Chat, native Bedingung, 'Ladestand' statt 'SoC'",
        ],
    },
    {
        "version": "0.15.3",
        "datum": "2026-10-08",
        "titel": "Dashboard: Prognose in kWh",
        "aenderungen": ["Dashboard, Diagramm Heute: PV-Prognose im Tooltip als kWh je Stunde statt W"],
    },
    {
        "version": "0.15.2",
        "datum": "2026-10-07",
        "titel": "Vorlage Lade-Vorschau per Telegram",
        "aenderungen": [
            "docs/automationen.yaml: Lade-Vorschau abends per Telegram (parse_mode plain_text), nur wenn ab morgen ein Tag maessig oder lohnt sich ist",
            "Am Add-on selbst keine Aenderung",
        ],
    },
    {
        "version": "0.15.1",
        "datum": "2026-10-07",
        "titel": "7-Tage-Vorschau wie Min + PV",
        "aenderungen": [
            "Fuers Auto zaehlt jeder PV-Rest nach Haus und Hausakku (wie Lademodus Min + PV), nicht nur Stunden ab 1,4 kW",
            "Ampel: lohnt sich ab 3 kWh, maessig ab 1 kWh",
        ],
    },
    {
        "version": "0.15.0",
        "datum": "2026-10-07",
        "titel": "7-Tage-Vorschau: lohnt sich das Laden?",
        "aenderungen": [
            "Eigene Prognose rechnet 8 Tage (heute + 7)",
            "Reiter Prognose: Tabelle je Tag mit PV, Nachladen Hausakku, Ueberschuss fuers Auto und Ampel (lohnt sich / maessig / kaum)",
            "Ueberschuss = PV - typischer Hausverbrauch je Uhrzeit (4 Wochen HA-Statistik) - Hausakku-Tagesbedarf (14 Tage); Auto erst ab 1,4 kW",
            "HA-Sensor 'PV fuers Auto (7 Tage)' mit Attribut 'tage' (z. B. fuer eine Nachricht)",
        ],
    },
    {
        "version": "0.14.0",
        "datum": "2026-10-07",
        "titel": "Morgentau in der PV-Prognose",
        "aenderungen": [
            "Eigene Prognose: nach Tau-Naechten (Okt-Maerz) die ersten 4 Sonnenstunden x0,7; Einstufung der Nacht aus Taupunkt, Wolken, Wind und Regen der Open-Meteo-Prognose",
            "Protokoll je Tag (Klasse, Merkmale, Morgenprognose ohne/mit Korrektur) in Log, Ereignissen und Datenbank zum Nachjustieren",
            "Reiter Prognose: Hinweis, wenn der Vormittag wegen Morgentau abgeschwaecht ist",
        ],
    },
    {
        "version": "0.13.6",
        "datum": "2026-10-07",
        "titel": "Protokoll aufgeraeumt, Start nach Host-Neustart",
        "aenderungen": [
            "Protokoll: 'keine Prognose im Energie-Dashboard zugeordnet' nicht mehr alle 15 min; ist nur die eigene Integration zugeordnet, ist das kein Fehler",
            "Nach einem Neustart des HA-Hosts starten Training, Sauberkeit und eigene Prognose sofort (vorher bis zu 6 h / 24 h / 1 h verzoegert)",
        ],
    },
    {
        "version": "0.13.5",
        "datum": "2026-10-06",
        "titel": "Auswertung Morgentau",
        "aenderungen": ["Entwicklung: Auswertung, wie Morgentau die Prognose der Morgenstunden beeinflusst "
                        "(dev/modell/tau.py) - am Add-on selbst keine Aenderung"],
    },
    {
        "version": "0.13.4",
        "datum": "2026-10-06",
        "titel": "Prognose in kWh",
        "aenderungen": ["Reiter Prognose: Balken in kWh je Stunde statt W, Tooltip mit Stunde (z. B. 13-14 Uhr)"],
    },
    {
        "version": "0.13.3",
        "datum": "2026-10-06",
        "titel": "Ein Start-Knopf",
        "aenderungen": ["Start/Stopp nur noch in der Lademodus-Karte, nicht mehr doppelt in der Autokarte"],
    },
    {
        "version": "0.13.2",
        "datum": "2026-10-06",
        "titel": "Laden bis",
        "aenderungen": [
            "Einstellung im Modus Zielzeit heisst Laden bis; Autokarte spricht vom Ladestand",
        ],
    },
    {
        "version": "0.13.1",
        "datum": "2026-10-06",
        "titel": "Ladestand und Batterie-Auto statt SoC",
        "aenderungen": [
            "Ziel-SoC heisst jetzt Ladestand (Dashboard, Reiter Laden, HA-Entitaet, Meldungen); Entitaets-ID bleibt number.ev_pv_laden_ziel_soc",
            "SoC Auto heisst jetzt Batterie-Auto; Entitaets-ID bleibt number.ev_pv_laden_auto_soc",
        ],
    },
    {
        "version": "0.13.0",
        "datum": "2026-10-06",
        "titel": "Start/Stopp und neues Dashboard",
        "aenderungen": [
            "Start/Stopp: Modus und Einstellungen pruefen, dann Start; waehrend der Ladung gesperrt, zum Aendern erst Stopp; Abstecken stoppt; Zustand bleibt ueber einen Neustart",
            "Gestoppt = Wallbox gesperrt (ersetzt den Modus Aus). Ladung ueber die go-e-App bei nicht verfuegbarem HA wird erkannt, das Add-on greift bis zum Abstecken nicht ein",
            "HA: Schalter 'Laden gestartet'; Modus- und Einstellungsaenderungen werden waehrend der Ladung abgelehnt",
            "Dashboard: Kennzahlen zweizeilig ueber dem Energiefluss mit neuer Kachel 'PV-Prognose heute'; Lademodus-Karte mit den Einstellungen des gewaehlten Modus (direkt bearbeitbar) und grossem Start/Stopp-Knopf",
            "Autokarte: Ladekurve der laufenden Ladung mit Leistung, Ladestrom je Phase und geladener Energie",
            "Passt ohne Scrollen auf Full HD und ab 1366 x 768",
        ],
    },
    {
        "version": "0.12.0",
        "datum": "2026-10-06",
        "titel": "PV-Prognose im Energie-Dashboard",
        "aenderungen": [
            "Neue HA-Integration 'EV PV-Laden Prognose' (HACS, Ordner custom_components): bringt die Prognose des eigenen Modells ins Energie-Dashboard und liefert Sensoren heute, Rest heute, morgen, aktuelle Stunde, naechste Stunde, naechste 3 Stunden (Stundenwerte als Attribut)",
            "Add-on: Schnittstelle /api/prognose/stunden fuer die Integration",
            "Die eigene Prognose wird aus der HA-Prognose herausgerechnet (kein Kreislauf beim Vergleich)",
        ],
    },
    {
        "version": "0.11.2",
        "datum": "2026-10-06",
        "titel": "Dachflaechen im Reiter Prognose",
        "aenderungen": ["Reiter Prognose, PV-Anlage: Tabelle der Dachflaechen mit Neigung, Ausrichtung und Leistung"],
    },
    {
        "version": "0.11.1",
        "datum": "2026-10-05",
        "titel": "Schalter Nachtladen im Dashboard",
        "aenderungen": [
            "Statt der Auswahl ein Schalter 'Nachtladen' im Dashboard und in HA: an = ohne PV voll aus dem Netz, aus = Pause bis PV da ist",
            "Gilt fuer Nur PV und Min + PV; 'Mindestleistung weiter' entfaellt (gespeichert -> aus)",
        ],
    },
    {
        "version": "0.11.0",
        "datum": "2026-10-05",
        "titel": "Min + PV: Verhalten ohne PV",
        "aenderungen": [
            "Neue Einstellung fuer Min + PV, wenn keine PV da ist (Nacht): Mindestleistung weiter, voll aus dem Netz oder Pause bis PV da ist",
            "Erkennung ueber die gemessene PV-Leistung mit Hysterese: keine PV unter 50 W fuer 15 min, PV wieder da ueber 300 W fuer 5 min (einstellbar)",
            "Auch als HA-Auswahl 'Min + PV ohne PV'",
        ],
    },
    {
        "version": "0.10.5",
        "datum": "2026-10-05",
        "titel": "PV-Prognose mit gemessenem Verlauf",
        "aenderungen": [
            "Reiter Prognose: gemessene PV-Erzeugung heute als Stundenbalken neben der Prognose, dazu 'bis jetzt gemessen gegenueber Prognose' in kWh und Prozent",
            "Dashboard 'Heute': PV-Prognose als gestrichelte Linie ueber der gemessenen PV-Kurve",
        ],
    },
    {
        "version": "0.10.4",
        "datum": "2026-10-04",
        "titel": "Tageskurve nach Neustart vollstaendig",
        "aenderungen": [
            "Dashboard 'Heute': nach einem Neustart oder Update wird der Verlauf seit Mitternacht aus der HA-Historie nachgeladen",
            "y-Achse der Tageskurve mit Nachkommastelle (0,5 / 1 / 1,5 kW statt doppelter Werte)",
        ],
    },
    {
        "version": "0.10.3",
        "datum": "2026-10-04",
        "titel": "Gemeinsame Zaehler mit dem EV Tracker",
        "aenderungen": [
            "Neue HA-Zaehler 'EV Tracker: PV ins Auto' und 'EV Tracker: Netz ins Auto' (Hausakku wie bei den Einzelladungen) - im Tracker als Monatssensoren eintragen",
            "Status der Uebergabe in HA: Uebergabe, offene Ladungen, zuletzt uebergeben",
            "Ladebeginn und -ende gehen als Ortszeit ohne Zeitzone an den Tracker (wie dessen HA-Vorlage)",
        ],
    },
    {
        "version": "0.10.2",
        "datum": "2026-10-04",
        "titel": "EV Tracker: Verbindung testen",
        "aenderungen": ["Knopf 'Verbindung testen' bei den Ladevorgaengen: prueft Adresse und Token des EV Trackers mit einer leeren Testladung, die dort nicht gespeichert wird"],
    },
    {
        "version": "0.10.1",
        "datum": "2026-10-04",
        "titel": "Fuer alle Benutzer sichtbar",
        "aenderungen": ["Seitenleisten-Eintrag fuer alle HA-Benutzer sichtbar, nicht nur fuer Admins (panel_admin: false)"],
    },
    {
        "version": "0.10.0",
        "datum": "2026-10-04",
        "titel": "Uebergabe an den EV Tracker",
        "aenderungen": [
            "Beendete Ladevorgaenge gehen automatisch an den EV Tracker (POST /api/ladung mit Token): Start, Ende, kWh PV und Netz",
            "Hausakku zaehlt als PV (akku_als_netz: false) oder Netz; Kosten rechnet der Tracker mit seinem Tagestarif",
            "Sendepuffer: nicht erreichbar oder falscher Token -> spaeter erneut; vom Tracker abgelehnt -> vermerkt, kein Wiederholen",
            "Neue Option ev_tracker_fahrzeug; Spalte EV Tracker und Knopf 'jetzt senden' bei den Ladevorgaengen",
            "Energiefluss mit zentralem Netzknoten; Haus als eigene Kachel",
            "Neues Dashboard ohne Scrollen; Reiter Dashboard/Laden/Verlauf/Prognose/Einstellungen/Diagnose",
        ],
    },
    {
        "version": "0.9.0",
        "datum": "2026-10-04",
        "titel": "Bedienung aus HA, Trockenlauf-Schalter, Meldungen",
        "aenderungen": [
            "HA-Entitaeten zum Bedienen: Lademodus, Treiber, Trockenlauf, Hausakku-Schwelle, SoC Auto, Ziel-SoC, Abfahrt, Puffer",
            "Trockenlauf in zwei Stufen: Add-on-Option sperrt fest; ist sie aus, schaltet Oberflaeche oder HA (Anfangswert an)",
            "Ereignis event.ev_pv_laden_ladung: Auto fertig geladen / Ziel-SoC erreicht, mit kWh und PV-Anteil",
            "Vorlagen fuer Watchdog- und Telegram-Automation (docs/automationen.yaml)",
        ],
    },
    {
        "version": "0.8.0",
        "datum": "2026-10-04",
        "titel": "Zielzeit / Ziel-SoC",
        "aenderungen": [
            "Modus Zielzeit: bis zum spaetesten Start nur PV, danach Netzladen bis zum Ziel-SoC (selbsthaltend bis Ziel oder Abstecken)",
            "Spaetester Start = Abfahrt - benoetigte kWh / P_max - Puffer; P_max = min(Auto, Wallbox-Grenze)",
            "SoC des Autos: Eingabe in der Oberflaeche oder Sensor, Hochrechnung mit dem Wallbox-Zaehler; verfaellt beim Abstecken",
            "Ohne SoC laedt Zielzeit nur mit PV und meldet den Grund",
            "Neue Optionen ev_max_leistung_kw (22) und sensor_auto_soc; neue HA-Sensoren SoC Auto und spaetester Netzstart",
        ],
    },
    {
        "version": "0.7.0",
        "datum": "2026-10-04",
        "titel": "Treiber A und Wiederanlauf-Erkennung",
        "aenderungen": [
            "Treiber A als Ausweich: das Add-on stellt den Ladestrom selbst (Standardmodus, fest dreiphasig, Start/Stopp ueber frc); Start erst ab 3 x 6 A",
            "Treiberwahl in der Oberflaeche (ids / A), gewechselt wird nur, wenn nicht geladen wird",
            "Wiederanlauf-Erkennung (ids): Freigabe, Auto steckt, laedt aber nicht -> melden, fup kurz umschalten oder bis zum Abstecken auf Treiber A",
            "Treiber A sperrt die Ladung beim Beenden des Add-ons (kein go-e-Watchdog wie bei ids)",
            "go-e-Status aus der Klartext-Entity (modelstatus_value), neu: Fahrzeugstatus (car_value)",
        ],
    },
    {
        "version": "0.6.1",
        "datum": "2026-10-04",
        "titel": "Hausverbrauch im Energiefluss",
        "aenderungen": ["Neuer optionaler Sensor sensor_haus fuer den Hausverbrauch im Energiefluss; misst er die Wallbox mit (sensor_haus_enthaelt_auto), wird die Ladeleistung abgezogen"],
    },
    {
        "version": "0.6.0",
        "datum": "2026-10-04",
        "titel": "Eigenes PV-Prognosemodell und Sauberkeit",
        "aenderungen": [
            "PV-Prognose aus eigenem Modell: Open-Meteo-Einstrahlung je Dachflaeche x gelerntes Kennfeld (Verschattung, Wirkungsgrad) – trainiert aus der HA-Statistik",
            "Sauberkeit der Anlage wird laufend geschaetzt, mit Reinigungshinweis und Knopf 'Anlage gereinigt'",
            "Prognose-Diagramm mit Vergleich zur HA-Prognose (Energie-Dashboard)",
            "Neue HA-Sensoren: PV-Prognose heute/Rest/morgen, PV-Sauberkeit",
            "Neue Optionen: pv_flaechen, Sensoren fuer die gemessene PV-Erzeugung",
        ],
    },
    {
        "version": "0.5.1",
        "datum": "2026-10-03",
        "titel": "Icon und Logo",
        "aenderungen": ["Icon und Logo fuer den Add-on-Store, Symbol auch in der Oberflaeche"],
    },
    {
        "version": "0.5.0",
        "datum": "2026-10-03",
        "titel": "Neue Oberflaeche im eedc-Stil, Energiefluss, PV-Prognose",
        "aenderungen": [
            "Oberflaeche im Stil von eedc: Reiter Live/Bilanz/Ladevorgaenge/Diagnose, Kennzahl-Kacheln, Hell/Dunkel",
            "Energiefluss: PV, Netz, Hausakku, Haus und Auto mit animierten Linien; Aufteilung PV/Akku/Netz unter dem Auto",
            "PV-Prognose aus HA (Energie-Dashboard): Rest heute, morgen, Stundenwerte als Diagramm",
            "Texte mit echten Umlauten",
        ],
    },
    {
        "version": "0.4.0",
        "datum": "2026-10-03",
        "titel": "Treiber ids",
        "aenderungen": [
            "Treiber ids: go-e im Eco-Modus, das Add-on sendet alle 2 s einen virtuellen Netzwert (pGrid = P_auto - P_erlaubt)",
            "Sollkonfiguration der go-e (lmo, fup, frc, psm, frm, amp) wird ueberwacht und bei Abweichung nachgestellt",
            "Sofort: fest dreiphasig mit Maximalstrom; Aus: Laden gesperrt",
            "Harte Grenzen: amp einphasig begrenzt (Schieflast/Fahrzeug), Ueberstrom -> Laden gesperrt und verriegelt",
            "Trockenlauf zeigt, was geschrieben wuerde; geschrieben wird nur mit trockenlauf: false",
        ],
    },
    {
        "version": "0.3.0",
        "datum": "2026-10-03",
        "titel": "Strategie im Trockenlauf",
        "aenderungen": [
            "Berechnet die erlaubte Ladeleistung: Hausakku zuerst bis zur SoC-Schwelle, darueber wird sein Ueberschuss zum Auto umgeleitet; Akku-Entladung zaehlt immer als Defizit",
            "Glaettung, Start-/Stopp-Hysterese, Mindestladedauer und Mindestpause; Modi Aus, Nur PV, Min + PV, Sofort",
            "Veraltete Messwerte: kein Ueberschuss, Stopp ohne Verzoegerung",
            "Oberflaeche: Moduswahl, Entscheidung mit Grund, Diagramm der letzten Stunde, Parameter",
            "HA-Entitaeten: erlaubte Ladeleistung, virtueller Netzwert, Grund, Regelzustand, Modus, Treiber",
            "Schreibt weiterhin nichts auf die Wallbox",
        ],
    },
    {
        "version": "0.2.0",
        "datum": "2026-10-03",
        "titel": "Bilanz PV/Akku/Netz",
        "aenderungen": [
            "Teilt die Ladeleistung je Sekunde in PV, Hausakku und Netz auf (Haus zuerst, Auto bekommt den Ueberschuss)",
            "Der Energiezaehler der Wallbox fuehrt: PV + Akku + Netz ergeben immer genau dessen Anstieg",
            "Zaehler als HA-Entitaeten per MQTT (Ladung PV/Hausakku/Netz, Ladeleistungen, Lebenszeichen) – springen nie zurueck",
            "Tagesbilanz mit Plausibilitaetspruefung (Integral der Leistung) und einzelne Ladevorgaenge",
            "Warnung, wenn ama der Wallbox von der konfigurierten Grenze abweicht",
            "Schreibt weiterhin nichts auf die Wallbox",
        ],
    },
    {
        "version": "0.1.0",
        "datum": "2026-10-03",
        "titel": "Geruest",
        "aenderungen": [
            "Add-on mit Ingress-Oberflaeche, Konfiguration, Protokoll und Datenbank unter /data",
            "Liest die konfigurierten Messwerte live aus Home Assistant und zeigt Wert und Alter an",
            "Schreibt noch nichts auf die Wallbox",
        ],
    },
]
