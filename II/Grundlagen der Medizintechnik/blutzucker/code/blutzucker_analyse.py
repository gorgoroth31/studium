#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Blutzucker-Analyse
==================
Liest Messwerte eines Blutzucker-/CGM-Sensors (TSV-Datei) ein, erkennt
Mahlzeiten anhand von Glukoseanstiegen, ermittelt die Nüchtern-Messwerte
(mindestens N Stunden nach der letzten Nahrungsaufnahme) und schätzt
darüber die Wahrscheinlichkeit, dass Diabetes vorliegt.

Kriterium (nach ADA/WHO): Diabetes liegt vor, wenn der Nüchtern-Blutzucker
über 126 mg/dl beträgt. Nüchtern = mindestens 8 Stunden ohne Nahrung.

Die Wahrscheinlichkeit wird stufenlos (sigmoidförmig) um die Schwelle
126 mg/dl berechnet:

    p = 1 - Phi((126 - Mittelwert) / Streuung)

wobei Phi die Normalverteilungsfunktion ist. Die Streuung der
Nüchtern-Werte bestimmt, wie scharf die Schwelle bewertet wird.

Hinweis: keine medizinische Diagnose, nur eine statistische Einschätzung.

Start:  python3 blutzucker_analyse.py [messwerte.tsv]
"""

from __future__ import annotations

import calendar
import csv
import math
import os
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
try:
    from tkinter import filedialog, messagebox, ttk
    import tkinter as tk
except ImportError:
    sys.stderr.write(
        "Fehler: tkinter ist nicht installiert.\n"
        "Auf CachyOS/Arch installieren mit:  sudo pacman -S tk\n")
    sys.exit(1)

# ---------------------------------------------------------------- Konstanten

DIABETES_SCHWELLE = 126.0   # mg/dl, Nüchtern-Blutzucker
NUCHTERN_STUNDEN_DEFAULT = 8.0
FENSTER_STUNDEN_DEFAULT = 8.0
FENSTER_DAUERN = (2.0, 4.0, 8.0, 12.0, 24.0)  # wählbare Kurvenfenster
WOCHENTAG_KURZ = ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So")
MAHLZEIT_BASIS_MIN = 120.0  # Minuten: Basislinie (gleitendes Minimum)
MAHLZEIT_ANSTIEG = 30.0     # mg/dl über Basis: Ausmaß der Erhöhung
MAHLZEIT_HALTEN = 20.0      # mg/dl über Basis: Schwelle der Erhöhung
MAHLZEIT_DAUER = 30.0       # Minuten: Mindestdauer der Erhöhung
SIGMA_MIN = 4.0             # mg/dl, Mindeststreuung (Messgenauigkeit des Geräts)

# Glättung der angezeigten Kurve: (Name, Fensterbreite in Minuten)
GLAETTUNG_PRESETS = [("Aus", 0.0), ("Leicht", 5.0),
                     ("Mittel", 15.0), ("Stark", 30.0)]

HELL = {
    "fenster": "#f2f4f7",   # Fenster- und Leistenhintergrund
    "flaeche": "#ffffff",   # Karten, Tabelle, Diagramm
    "text": "#1f2430",
    "text_schwach": "#667085",
    "akzent": "#2563eb",
    "akzent_text": "#ffffff",
    "rahmen": "#d6dbe3",
    "plot": "#ffffff",
    "plot_text": "#3b424f",
    "gitter": "#8f99a8",
    "zebra": "#f5f7fa",
    "gut": "#137333",
    "mittel": "#b54708",
    "schlecht": "#b3261e",
    "kurve": "#1f9d57",
    "punkt": "#2563eb",
    "mahlzeit": "#e07b00",
    "schwelle": "#c62828",
}
DUNKEL = {
    "fenster": "#15171c",
    "flaeche": "#1e2128",
    "text": "#e6e8ec",
    "text_schwach": "#98a1ad",
    "akzent": "#4f8cff",
    "akzent_text": "#0d1220",
    "rahmen": "#313642",
    "plot": "#1e2128",
    "plot_text": "#c9cedb",
    "gitter": "#596372",
    "zebra": "#23262e",
    "gut": "#4ade80",
    "mittel": "#fbbf24",
    "schlecht": "#f87171",
    "kurve": "#4ade80",
    "punkt": "#93b4ff",
    "mahlzeit": "#f59e0b",
    "schwelle": "#ff7b7b",
}


# ---------------------------------------------------------------- Datenmodell

@dataclass
class Messwert:
    zeit: datetime
    mgdl: float


def _to_float(text: str) -> float | None:
    """Wandelt eine Zahl mit Punkt oder Komma in float um."""
    try:
        return float(text.strip().replace(",", "."))
    except (ValueError, AttributeError):
        return None


def lade_messwerte(pfad: str) -> dict[str, list[Messwert]]:
    """Liest eine TSV-Datei ein und gibt je Sensorid eine sortierte Messwertliste zurück."""
    with open(pfad, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter="\t"))

    if not rows:
        raise ValueError("Die Datei ist leer.")

    # Spaltenpositionen anhand des Headers ermitteln (Fehlzuteilung vermeiden)
    header = [h.strip().lower() for h in rows[0]]
    hat_header = not any(re.fullmatch(r"[-+0-9.,]+", h or "") for h in header)

    zeit_idx = gluc_idx = None
    sensor_idx = 0
    if hat_header:
        for i, h in enumerate(header):
            if "yyyy" in h or "unix" in h:
                zeit_idx = i
            if "mg/dl" in h or "mg\\dl" in h:
                gluc_idx = i
        if zeit_idx is None or gluc_idx is None:  # Fallback: feste Positionen
            zeit_idx, gluc_idx = 3, 6

    daten: dict[str, list[Messwert]] = {}
    for zeile in rows[1:] if hat_header else rows:
        if len(zeile) <= max(zeit_idx, gluc_idx):
            continue
        sensor = (zeile[sensor_idx] or "?").strip() or "?"

        zeit = None
        rohzeit = zeile[zeit_idx].strip()
        if rohzeit:
            try:
                zeit = datetime.fromisoformat(rohzeit)
            except ValueError:
                sekunden = _to_float(rohzeit)  # Unixzeit?
                if sekunden is not None and sekunden > 10**9:
                    zeit = datetime.fromtimestamp(sekunden)
        if zeit is None:
            continue

        mgdl = _to_float(zeile[gluc_idx])
        if mgdl is None or mgdl <= 0:  # 0/leer = Messfehler des Sensors
            continue

        daten.setdefault(sensor, []).append(Messwert(zeit, mgdl))

    if not daten:
        raise ValueError("Keine gültigen Messwerte gefunden (Spalten "
                         "'YYYY-mm-ddTHH:MM:SS' und 'mg/dL' erwartet).")

    for liste in daten.values():
        liste.sort(key=lambda m: m.zeit)
    return daten


# ---------------------------------------------------------------- Analyse

def _glaette(messwerte: list[Messwert], breite: int = 7) -> list[float]:
    """Beweglicher Median der Glukosewerte: unterdrückt kurze
    Ausreißerwerte des Sensors (typisch nachts beim Aufliegen auf dem
    Sensor), ohne echte Verläufe zu verzerren."""
    halb = breite // 2
    n = len(messwerte)
    geglaettet: list[float] = []
    for i in range(n):
        fenster = sorted(m.mgdl for m in
                         messwerte[max(0, i - halb):min(n, i + halb + 1)])
        geglaettet.append(fenster[len(fenster) // 2])
    return geglaettet


def erkenne_mahlzeiten(messwerte: list[Messwert],
                       basis_min: float = MAHLZEIT_BASIS_MIN,
                       anstieg: float = MAHLZEIT_ANSTIEG,
                       halten: float = MAHLZEIT_HALTEN,
                       dauer: float = MAHLZEIT_DAUER) -> list[datetime]:
    """Findet Nahrungsaufnahmen als überdauernde Erhöhungen über die
    Basislinie. Dafür werden die Werte vorher geglättet (Median) und
    jedem Messpunkt eine Basislinie zugeordnet: das geglättete Minimum
    der letzten `basis_min` Minuten. Diese Basislinie gleitet mit, sodass
    sich langsame Verschiebungen des Basisniveaus nicht als Erhöhung
    auswirken.

    Eine Erhöhung zählt als Mahlzeit, wenn sie

      - um mindestens `anstieg` mg/dl über die Basislinie ansteigt,
      - mindestens `dauer` Minuten lang um `halten` mg/dl erhöht bleibt.

    Kurze Spitzen (Druckartefakte des Sensors) erfüllen die Mindestdauer
    nicht. Der Zeitstempel ist der Beginn des Anstiegs; die eigentliche
    Essenszeit liegt wenige Minuten davor, was für die 8-Stunden-Regel
    vernachlässigbar ist."""
    werte = _glaette(messwerte)
    n = len(messwerte)
    basis_fenster = timedelta(minutes=basis_min)
    dauer_min = timedelta(minutes=dauer)

    # Basislinie pro Messpunkt: gleitendes Minimum der letzten basis_min Minuten
    basen = [0.0] * n
    for i in range(n):
        basis = werte[i]
        k = i - 1
        while k >= 0 and messwerte[i].zeit - messwerte[k].zeit <= basis_fenster:
            if werte[k] < basis:
                basis = werte[k]
            k -= 1
        basen[i] = basis

    # Zusammenhängende Erhöhungen (>= Basis + halten) prüfen
    mahlzeiten: list[datetime] = []
    start = -1
    peak = 0.0
    basis_am_start = 0.0
    for i in range(n + 1):
        erhoeht = i < n and werte[i] >= basen[i] + halten
        if erhoeht:
            if start < 0:
                start, peak, basis_am_start = i, werte[i], basen[i]
            elif werte[i] > peak:
                peak = werte[i]
        elif start >= 0:
            ende = i - 1
            if (messwerte[ende].zeit - messwerte[start].zeit >= dauer_min
                    and peak - basis_am_start >= anstieg):
                mahlzeiten.append(messwerte[start].zeit)
            start = -1
    return mahlzeiten


def nuechtern_markieren(messwerte: list[Messwert], mahlzeiten: list[datetime],
                        stunden: float) -> list[bool]:
    """Markiert Messwerte, die nüchtern gemessen wurden: mindestens
    `stunden` Stunden nach der letzten erkannten Mahlzeit. Zusätzlich muss
    die Messreihe selbst mindestens `stunden` Stunden zurückreichen, sonst
    könnte vor Messbeginn noch Nahrung aufgenommen worden sein."""
    fast = timedelta(hours=stunden)
    start = messwerte[0].zeit
    letzte_mahlzeit = None  # älteste relevante Mahlzeit läuft mit
    flags: list[bool] = []
    idx = 0
    for m in messwerte:
        while idx < len(mahlzeiten) and mahlzeiten[idx] <= m.zeit:
            letzte_mahlzeit = mahlzeiten[idx]
            idx += 1
        genug_historie = (m.zeit - start) >= fast
        stille_zeit = (letzte_mahlzeit is None
                       or (m.zeit - letzte_mahlzeit) >= fast)
        flags.append(genug_historie and stille_zeit)
    return flags


def _phi(x: float) -> float:
    """Verteilungsfunktion der Standardnormalverteilung."""
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def diabetes_wahrscheinlichkeit(nuechtern_werte: list[float]) -> tuple:
    """Schätzt die Wahrscheinlichkeit, dass der Nüchtern-Blutzucker der
    Person über der Diabetes-Schwelle liegt (sigmoidförmige Funktion um
    126 mg/dl). Rückgabe: (Mittelwert, Streuung, Wahrscheinlichkeit) oder
    None, wenn keine Nüchtern-Werte vorliegen."""
    n = len(nuechtern_werte)
    if n == 0:
        return None
    mittel = sum(nuechtern_werte) / n
    if n >= 2:
        var = sum((w - mittel) ** 2 for w in nuechtern_werte) / (n - 1)
        streuung = max(math.sqrt(var), SIGMA_MIN)
    else:
        streuung = SIGMA_MIN
    p = 1.0 - _phi((DIABETES_SCHWELLE - mittel) / streuung)
    return mittel, streuung, min(max(p, 0.0), 1.0)


def einordnung(wahrscheinlichkeit: float, mittelwert: float) -> str:
    """Verbale Einordnung des Ergebnisses."""
    if mittelwert >= DIABETES_SCHWELLE:
        bereich = "Nüchternwert im Diabetes-Bereich (>= 126 mg/dl)"
    elif mittelwert >= 100.0:
        bereich = "Nüchternwert im Prädiabetes-Bereich (100-125 mg/dl)"
    else:
        bereich = "Nüchternwert im Normalbereich (< 100 mg/dl)"

    if wahrscheinlichkeit >= 0.8:
        urteil = "Hinweis auf Diabetes - ärztliche Abklärung erforderlich."
    elif wahrscheinlichkeit >= 0.2:
        urteil = "Ergebnis ist nicht eindeutig - erneute Messung empfohlen."
    else:
        urteil = "Diabetes nach diesen Daten unwahrscheinlich."
    return f"{bereich}. {urteil}"


def glaette_verlauf(messwerte: list[Messwert], fenster_min: float) -> list[float]:
    """Zentrierter gleitender Mittelwert über `fenster_min` Minuten für
    die Anzeige der Kurve; 0 zeigt die Rohwerte. Das Fenster ist
    zeitbasiert, damit auch unregelmäßige Messabstände funktionieren."""
    roh = [m.mgdl for m in messwerte]
    n = len(messwerte)
    if fenster_min <= 0 or n < 2:
        return roh
    halb = timedelta(minutes=fenster_min / 2.0)
    ergebnis = [0.0] * n
    lo = hi = 0
    summe = 0.0
    for i in range(n):
        while hi < n and messwerte[hi].zeit <= messwerte[i].zeit + halb:
            summe += roh[hi]
            hi += 1
        while messwerte[lo].zeit < messwerte[i].zeit - halb:
            summe -= roh[lo]
            lo += 1
        ergebnis[i] = summe / (hi - lo)
    return ergebnis


def _skalen_bereich(messwerte: list[Messwert]) -> tuple:
    """Gemeinsame y-Skala über alle Tage, damit sich die Skala beim
    Tagwechsel nicht verschiebt: Minimum und Maximum der gesamten
    Messreihe, mit etwas Rand und auf glatte 10 mg/dl gerundet."""
    unter = min(m.mgdl for m in messwerte)
    ober = max(m.mgdl for m in messwerte)
    return (math.floor((unter - 5) / 10) * 10,
            math.ceil((ober + 5) / 10) * 10)


# ---------------------------------------------------------------- Kalender

class KalenderAuswahl(ttk.Frame):
    """Monatskalender als Ausklappebene direkt unter der Datumsanzeige
    (im selben Fenster, per place() über dem Rest der Oberfläche).
    Tage ohne Messwerte sind ausgegraut und nicht anklickbar; der
    gewählte Tag ist hervorgehoben. Durchgehend ttk-Widgets, damit das
    Farbthema und deaktivierte Tage auf allen Tk-Versionen funktionieren."""

    WOCHENTAGE = ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So")
    MONATE = ("Januar", "Februar", "März", "April", "Mai", "Juni",
              "Juli", "August", "September", "Oktober", "November",
              "Dezember")

    def __init__(self, elter, farben: dict, verfuegbare: set,
                 momentan, callback) -> None:
        super().__init__(elter, style="Kalender.TFrame")
        self.verfuegbare = verfuegbare
        self.gewaehlt = momentan
        self.callback = callback
        self.jahr, self.monat = momentan.year, momentan.month

        kopf = ttk.Frame(self, style="Kalender.TFrame")
        kopf.pack(fill="x", padx=10, pady=(10, 2))
        ttk.Button(kopf, text="\u25c0", width=2,
                   command=self._monat_zurueck).pack(side="left")
        self.monat_label = ttk.Label(kopf, style="KalTitel.TLabel",
                                     font=("TkDefaultFont", 10, "bold"))
        self.monat_label.pack(side="left", expand=True, fill="x")
        ttk.Button(kopf, text="\u25b6", width=2,
                   command=self._monat_vor).pack(side="left")

        self.gitter = ttk.Frame(self, style="Kalender.TFrame")
        self.gitter.pack(padx=10, pady=(2, 10))
        self._baue_gitter()

    def schliessen(self):
        self.place_forget()

    def _monat_zurueck(self):
        self.monat -= 1
        if self.monat < 1:
            self.monat, self.jahr = 12, self.jahr - 1
        self._baue_gitter()

    def _monat_vor(self):
        self.monat += 1
        if self.monat > 12:
            self.monat, self.jahr = 1, self.jahr + 1
        self._baue_gitter()

    def _baue_gitter(self):
        for kind in self.gitter.winfo_children():
            kind.destroy()
        self.monat_label.config(text=f"{self.MONATE[self.monat - 1]} {self.jahr}")

        for spalte, name in enumerate(self.WOCHENTAGE):
            ttk.Label(self.gitter, text=name, width=3,
                      style="KalKopfzeile.TLabel"
                      ).grid(row=0, column=spalte, padx=1, pady=1)

        erster_wochentag, tage_im_monat = calendar.monthrange(self.jahr, self.monat)
        for tag in range(1, tage_im_monat + 1):
            feld = date(self.jahr, self.monat, tag)
            reihe = (erster_wochentag + tag - 1) // 7 + 1
            spalte = (erster_wochentag + tag - 1) % 7
            knopf = ttk.Button(
                self.gitter, text=str(tag), width=3,
                style=("KalGewaehlt.TButton" if feld == self.gewaehlt
                       else "KalTag.TButton"),
                command=lambda d=feld: self._waehlen(d))
            if feld not in self.verfuegbare:
                knopf.config(state="disabled")
            knopf.grid(row=reihe, column=spalte, padx=1, pady=1)

    def _waehlen(self, tag: date):
        self.callback(tag)


# ---------------------------------------------------------------- GUI

class App(tk.Tk):
    def __init__(self, initial_pfad: str | None = None):
        super().__init__()
        self.title("Blutzucker-Analyse - Diabetes-Risiko")
        self.minsize(1000, 640)

        self.dunkel = True
        self.marker_an = True
        self._thema_anwenden()

        self.daten: dict[str, list[Messwert]] = {}
        self.pfad: str | None = None
        self.flags: list[bool] = []
        self.mahlzeiten: list[datetime] = []
        self.tag_ansichten: list = []   # (Beschriftung, Tag, Wochentage) je Ansicht
        self.tag_index = 0
        self._ansicht_schluessel: tuple | None = None
        self._im_update = False
        self.fenster_var = tk.DoubleVar(value=360.0)
        self._cache_sensor: str | None = None
        self._cache_stunden: float | None = None

        # Diagramme werden je Reiter einmalig erzeugt und nur neu gezeichnet
        self._canvases: dict = {}
        self.y_bereich: tuple | None = None
        self._diagramm_fehlt = False
        # Messwert-Tabelle und Statistik werden erst gefüllt/gezeichnet,
        # wenn ihr Reiter sichtbar ist
        self.tabelle_paare: tuple | None = None
        self.tabelle_gefuellt = False
        self.stats_gefuellt = False

        self._baue_oberleiste()
        self._baue_hauptbereich()
        self._thema_anwenden()  # Zebra-Muster erst nach dem Tabellenaufbau
        # Kalender-Ausklappebene bei Klicks außerhalb schließen
        self.bind_all("<Button-1>", self._kalender_klick_ausserhalb, add="+")
        self._setze_ergebnis_leer("Keine Datei geladen.")

        if initial_pfad and os.path.exists(initial_pfad):
            self.lade_datei(initial_pfad)

    # ------------------------------------------------ Thema

    def _farben(self) -> dict:
        """Farbpalette des aktiven Themas."""
        return DUNKEL if self.dunkel else HELL

    def _thema_wechseln(self):
        """Wird vom Mond-/Sonnen-Button aufgerufen."""
        self.dunkel = not self.dunkel
        self._thema_anwenden()
        self.aktualisiere()  # Diagramme und Ergebnisfarben neu zeichnen

    def _thema_anwenden(self):
        """Stellt das Erscheinungsbild ein: flaches, modernes Design mit
        hellem oder dunklem Farbthema (ttk-Stil 'clam').
        'Karte'-Stile gehören zu den hervorgehobenen Flächen (Ergebnis,
        Tabelle, Diagramm), die übrigen Elemente folgen der Fensterfarbe."""
        f = self._farben()
        self.configure(background=f["fenster"])

        stil = ttk.Style(self)
        stil.theme_use("clam")
        stil.configure(".", background=f["fenster"], foreground=f["text"])
        stil.configure("TFrame", background=f["fenster"])
        stil.configure("TLabel", background=f["fenster"], foreground=f["text"])
        stil.configure("Hinweis.TLabel", background=f["fenster"],
                       foreground=f["text_schwach"])
        stil.configure("TSeparator", background=f["rahmen"],
                       foreground=f["rahmen"])

        stil.configure("TButton", background=f["flaeche"],
                       foreground=f["text"], bordercolor=f["rahmen"],
                       lightcolor=f["flaeche"], darkcolor=f["flaeche"],
                       padding=(12, 4))
        stil.map("TButton",
                 background=[("disabled", f["fenster"]),
                             ("active", f["akzent"])],
                 foreground=[("disabled", f["text_schwach"]),
                             ("active", f["akzent_text"])])
        stil.configure("Haupt.TButton", background=f["akzent"],
                       foreground=f["akzent_text"], bordercolor=f["akzent"],
                       lightcolor=f["akzent"], darkcolor=f["akzent"])
        stil.map("Haupt.TButton",
                 background=[("active", f["flaeche"])],
                 foreground=[("active", f["text"])])
        # Schalter ('An'/'Aus') für die Markierungen
        stil.configure("SchalterAn.TButton", background=f["akzent"],
                       foreground=f["akzent_text"], bordercolor=f["akzent"],
                       lightcolor=f["akzent"], darkcolor=f["akzent"],
                       padding=(10, 4))
        stil.map("SchalterAn.TButton",
                 background=[("active", f["flaeche"])],
                 foreground=[("active", f["text"])])
        stil.configure("SchalterAus.TButton", background=f["flaeche"],
                       foreground=f["text_schwach"], bordercolor=f["rahmen"],
                       lightcolor=f["flaeche"], darkcolor=f["flaeche"],
                       padding=(10, 4))
        stil.map("SchalterAus.TButton",
                 background=[("active", f["fenster"])],
                 foreground=[("active", f["text"])])
        stil.configure("TSpinbox", background=f["flaeche"],
                       fieldbackground=f["flaeche"], foreground=f["text"],
                       arrowcolor=f["text"], bordercolor=f["rahmen"])
        stil.map("TSpinbox",
                 background=[("readonly", f["flaeche"])],
                 fieldbackground=[("readonly", f["flaeche"])],
                 foreground=[("readonly", f["text"])],
                 arrowcolor=[("readonly", f["text"])])
        stil.configure("TCombobox", background=f["flaeche"],
                       fieldbackground=f["flaeche"], foreground=f["text"],
                       arrowcolor=f["text"], bordercolor=f["rahmen"])
        # Der 'readonly'-Zustand hat bei clam eigene Farben
        stil.map("TCombobox",
                 background=[("readonly", f["flaeche"])],
                 fieldbackground=[("readonly", f["flaeche"])],
                 foreground=[("readonly", f["text"])],
                 arrowcolor=[("readonly", f["text"])])
        # Aufklappliste der Combobox (Tk-Listbox, nicht ttk-stilfähig)
        self.option_add("*TCombobox*Listbox.background", f["flaeche"])
        self.option_add("*TCombobox*Listbox.foreground", f["text"])
        self.option_add("*TCombobox*Listbox.selectBackground", f["akzent"])
        self.option_add("*TCombobox*Listbox.selectForeground", f["akzent_text"])

        # Karten: Ergebnisbereich
        stil.configure("Karte.TLabelframe", background=f["flaeche"],
                       bordercolor=f["rahmen"], relief="solid")
        stil.configure("Karte.TLabelframe.Label", background=f["flaeche"],
                       foreground=f["text_schwach"])
        stil.configure("Karte.TLabel", background=f["flaeche"],
                       foreground=f["text"])
        stil.configure("KarteHinweis.TLabel", background=f["flaeche"],
                       foreground=f["text_schwach"])
        stil.configure("Karte.TSeparator", background=f["rahmen"],
                       foreground=f["rahmen"])

        # Reiter
        stil.configure("TNotebook", background=f["fenster"],
                       borderwidth=0, tabmargins=(8, 8, 8, 0))
        stil.configure("TNotebook.Tab", background=f["fenster"],
                       foreground=f["text_schwach"], padding=(14, 7))
        stil.map("TNotebook.Tab",
                 background=[("selected", f["flaeche"])],
                 foreground=[("selected", f["text"])])

        # Messwert-Tabelle mit gestreiften Zeilen
        stil.configure("Treeview", background=f["flaeche"],
                       fieldbackground=f["flaeche"], foreground=f["text"],
                       bordercolor=f["rahmen"])
        stil.configure("Treeview.Heading", background=f["fenster"],
                       foreground=f["text_schwach"], relief="flat")
        stil.map("Treeview",
                 background=[("selected", f["akzent"])],
                 foreground=[("selected", f["akzent_text"])])

        # Kalender-Ausklappebene
        stil.configure("Kalender.TFrame", background=f["fenster"])
        stil.configure("KalTitel.TLabel", background=f["fenster"],
                       foreground=f["text"])
        stil.configure("KalKopfzeile.TLabel", background=f["fenster"],
                       foreground=f["text_schwach"])
        stil.configure("KalTag.TButton", background=f["flaeche"],
                       foreground=f["text"], bordercolor=f["flaeche"],
                       lightcolor=f["flaeche"], darkcolor=f["flaeche"],
                       padding=(6, 3))
        stil.map("KalTag.TButton",
                 background=[("disabled", f["fenster"]),
                             ("pressed", f["akzent"]),
                             ("active", f["akzent"])],
                 foreground=[("disabled", f["text_schwach"]),
                             ("pressed", f["akzent_text"]),
                             ("active", f["akzent_text"])])
        stil.configure("KalGewaehlt.TButton", background=f["akzent"],
                       foreground=f["akzent_text"], bordercolor=f["akzent"],
                       lightcolor=f["akzent"], darkcolor=f["akzent"],
                       padding=(6, 3))
        if getattr(self, "tabelle", None) is not None:
            self.tabelle.tag_configure("gerade", background=f["zebra"])
            self.tabelle.tag_configure("ungerade", background=f["flaeche"])
        if getattr(self, "hinweis_label", None) is not None:
            self.hinweis_label.config(foreground=f["mittel"])
        if getattr(self, "wk_label", None) is not None:
            if self.wk_label.cget("text") in ("-",):
                self.wk_label.config(foreground=f["text"])
        if getattr(self, "dunkel_button", None) is not None:
            # im Hell-Modus Mond anbieten, im Dunkel-Modus Sonne
            self.dunkel_button.config(
                text="\u2600" if self.dunkel else "\u263e")

    # ------------------------------------------------ Layout

    def _baue_oberleiste(self):
        leiste = ttk.Frame(self, padding=(14, 12, 14, 6))
        leiste.pack(fill="x")

        ttk.Button(leiste, text="Datei öffnen …", style="Haupt.TButton",
                   command=self._frage_datei).pack(side="left")
        self.pfad_label = ttk.Label(leiste, text="Keine Datei geladen",
                                    width=36, anchor="w")
        self.pfad_label.pack(side="left", padx=12)

    def _baue_hauptbereich(self):
        haupt = ttk.Frame(self)
        haupt.pack(fill="both", expand=True)

        # Rechte Spalte: Vorhersage oben, Einstellungen unten
        rechts = ttk.Frame(haupt)
        rechts.pack(side="right", fill="y", padx=(6, 14), pady=(0, 14))

        self.ergebnis = ttk.LabelFrame(rechts, text="Vorhersage", padding=14,
                                       style="Karte.TLabelframe")
        self.ergebnis.pack(side="top", fill="x")

        self.zeilen: dict[str, ttk.Label] = {}
        for name in ("Messwerte", "Zeitraum", "Mahlzeiten erkannt",
                     "Nüchtern-Werte", "Nüchtern Mittelwert", "Streuung"):
            ttk.Label(self.ergebnis, text=name + ":", style="Karte.TLabel").grid(
                column=0, row=len(self.zeilen), sticky="w", pady=2)
            label = ttk.Label(self.ergebnis, text="-", style="Karte.TLabel")
            label.grid(column=1, row=len(self.zeilen), sticky="e", pady=2, padx=(8, 0))
            self.zeilen[name] = label

        ttk.Separator(self.ergebnis, style="Karte.TSeparator").grid(
            column=0, columnspan=2, row=10, sticky="ew", pady=12)

        ttk.Label(self.ergebnis, text="Diabetes-Wahrscheinlichkeit:",
                  style="Karte.TLabel",
                  font=("TkDefaultFont", 10, "bold")).grid(
            column=0, columnspan=2, row=11, sticky="w")
        self.wk_label = ttk.Label(self.ergebnis, text="-", style="Karte.TLabel",
                                  font=("TkDefaultFont", 20, "bold"))
        self.wk_label.grid(column=0, columnspan=2, row=12, sticky="w", pady=2)
        self.bewertung_label = ttk.Label(
            self.ergebnis, text="", wraplength=230, justify="left",
            style="Karte.TLabel")
        self.bewertung_label.grid(column=0, columnspan=2, row=13, sticky="w", pady=(2, 12))
        self.hinweis_label = ttk.Label(
            self.ergebnis, text="", wraplength=230, justify="left")
        self.hinweis_label.grid(column=0, columnspan=2, row=14, sticky="w")
        ttk.Label(self.ergebnis,
                  text="Keine medizinische Diagnose - nur eine statistische "
                       "Einschätzung anhand der Schwelle 126 mg/dl.",
                  wraplength=230, justify="left", style="KarteHinweis.TLabel").grid(
            column=0, columnspan=2, row=15, sticky="w", pady=(14, 0))

        # Diagramm + Tabelle, darüber die Tages-Navigation
        links = ttk.Frame(haupt)
        links.pack(side="left", fill="both", expand=True)
        self._baue_einstellungen(rechts)

        nav = ttk.Frame(links, padding=(0, 8, 0, 0))
        nav.pack(fill="x")
        nav.columnconfigure(0, weight=1)
        nav.columnconfigure(4, weight=1)
        self.tag_zurueck = ttk.Button(nav, text="\u25c0", width=3,
                                      command=lambda: self._tag_wechseln(-1))
        self.tag_zurueck.grid(row=0, column=1)
        self.tag_label = ttk.Label(nav, text="-", cursor="hand2",
                                   font=("TkDefaultFont", 11, "bold"))
        self.tag_label.grid(row=0, column=2, padx=12)
        self.tag_label.bind("<Button-1>", self._kalender_zeigen)
        self.tag_vor = ttk.Button(nav, text="\u25b6", width=3,
                                  command=lambda: self._tag_wechseln(1))
        self.tag_vor.grid(row=0, column=3)

        self.notebook = ttk.Notebook(links)
        notebook = self.notebook
        notebook.pack(fill="both", expand=True, pady=(0, 8))
        notebook.bind("<<NotebookTabChanged>>",
                      lambda e: self._tab_gewechselt())

        self.diagramm_tab = ttk.Frame(notebook)
        notebook.add(self.diagramm_tab, text="Verlauf")
        self.tabelle_tab = ttk.Frame(notebook)
        notebook.add(self.tabelle_tab, text="Messwerte")
        self._baue_tabelle()

        self.statistik_tab = ttk.Frame(notebook)
        notebook.add(self.statistik_tab, text="Statistik")

        # 8-Stunden-Fenster der Tagesansicht: Regler unter dem Diagramm,
        # sichtbar nur im 'Verlauf'-Reiter
        self.fenster_leiste = ttk.Frame(links, padding=(10, 2, 14, 10))
        self.fenster_leiste.pack(fill="x")
        self.fenster_zeit_label = ttk.Label(self.fenster_leiste, text="",
                                            width=14, anchor="w")
        self.fenster_zeit_label.pack(side="left")
        self.fenster_skala = ttk.Scale(
            self.fenster_leiste, from_=0, to=1439, orient="horizontal",
            variable=self.fenster_var, command=self._fenster_bewegt)
        self.fenster_skala.pack(side="left", fill="x", expand=True, padx=(8, 0))

    def _baue_einstellungen(self, elter):
        """Einstellkarte unten rechts, unter der Vorhersage."""
        box = ttk.LabelFrame(elter, text="Einstellungen", padding=14,
                             style="Karte.TLabelframe")
        box.pack(side="bottom", fill="x")
        box.columnconfigure(1, weight=1)

        def zeile(titel, kontrolle, spalte_breite=12):
            reihe = zeile.nr
            zeile.nr += 1
            ttk.Label(box, text=titel, style="Karte.TLabel").grid(
                row=reihe, column=0, sticky="w", pady=3)
            kontrolle.grid(row=reihe, column=1, sticky="ew",
                           pady=3, padx=(8, 0))
        zeile.nr = 0

        self.sensor_auswahl = ttk.Combobox(box, state="readonly", width=12)
        self.sensor_auswahl.bind("<<ComboboxSelected>>",
                                 lambda e: self.aktualisiere())
        zeile("Sensor:", self.sensor_auswahl)

        self.stunden_var = tk.DoubleVar(value=NUCHTERN_STUNDEN_DEFAULT)
        spin = ttk.Spinbox(box, from_=0.5, to=24.0, increment=0.5, width=5,
                           textvariable=self.stunden_var,
                           command=self.aktualisiere)
        spin.bind("<Return>", lambda e: self.aktualisiere())
        zeile("Nüchtern ab (Stunden):", spin)

        self.glaettung_var = tk.StringVar(value=GLAETTUNG_PRESETS[2][0])
        glaettung = ttk.Combobox(
            box, state="readonly", width=8,
            textvariable=self.glaettung_var,
            values=[name for name, _ in GLAETTUNG_PRESETS])
        glaettung.bind("<<ComboboxSelected>>", lambda e: self.aktualisiere())
        zeile("Kurve glätten:", glaettung)

        self.fenster_dauer_var = tk.StringVar(value=f"{FENSTER_STUNDEN_DEFAULT:g} h")
        fenster = ttk.Combobox(
            box, state="readonly", width=8,
            textvariable=self.fenster_dauer_var,
            values=[f"{v:g} h" for v in FENSTER_DAUERN])
        fenster.bind("<<ComboboxSelected>>", lambda e: self.aktualisiere())
        zeile("Zeitfenster (Kurve):", fenster)

        self.marker_button = ttk.Button(
            box, width=5, text="An" if self.marker_an else "Aus",
            style="SchalterAn.TButton" if self.marker_an
            else "SchalterAus.TButton",
            command=self._marker_wechseln)
        zeile("Markierungen:", self.marker_button)

        self.dunkel_button = ttk.Button(box, width=3, text="\u263e",
                                        command=self._thema_wechseln)
        zeile("Design:", self.dunkel_button)

    def _baue_tabelle(self):
        spalten = ("Nr", "Zeitpunkt", "mg/dl", "Anmerkung")
        self.tabelle = ttk.Treeview(self.tabelle_tab, columns=spalten, show="headings")
        for s, b in zip(spalten, (50, 170, 70, 170)):
            self.tabelle.heading(s, text=b)
            self.tabelle.column(s, width=b, anchor="w")
        roll = ttk.Scrollbar(self.tabelle_tab, orient="vertical", command=self.tabelle.yview)
        self.tabelle.configure(yscrollcommand=roll.set)
        self.tabelle.pack(side="left", fill="both", expand=True)
        roll.pack(side="right", fill="y")

    # ------------------------------------------------ Laden / Aktualisieren

    def _frage_datei(self):
        pfad = filedialog.askopenfilename(
            title="Messdatei wählen",
            filetypes=[("TSV/CSV-Dateien", "*.tsv *.csv *.txt"), ("Alle Dateien", "*")])
        if pfad:
            self.lade_datei(pfad)

    def lade_datei(self, pfad: str):
        try:
            daten = lade_messwerte(pfad)
        except (OSError, ValueError) as e:
            messagebox.showerror("Fehler beim Einlesen", str(e))
            return
        self.daten = daten
        self.pfad = pfad
        self.pfad_label.config(text=os.path.basename(pfad))
        sensoren = list(daten)
        self.sensor_auswahl.config(values=sensoren)
        self.sensor_auswahl.set(sensoren[0])
        self._erneuere_tag_ansicht(reset=True)
        self.aktualisiere()

    def messreihe(self) -> list[Messwert]:
        sensor = self.sensor_auswahl.get()
        return self.daten.get(sensor, [])

    def _erneuere_tag_ansicht(self, reset: bool = False) -> None:
        """Baut die Navigations-Ansichten für den aktuellen Sensor auf:
        je Kalenderwoche (Montag bis Sonntag) ein 'Woche N'-Eintrag,
        gefolgt von den einzelnen Tagen der Woche. Beim Laden wird der
        erste Tag vorausgewählt."""
        tage = sorted({m.zeit.date() for m in self.messreihe()})
        wochen: dict = {}
        for t in tage:
            wochen.setdefault(t - timedelta(days=t.weekday()), []).append(t)

        ansichten: list = []
        for i, (montag, wtage) in enumerate(sorted(wochen.items()), start=1):
            ansichten.append((f"Woche {i} ({wtage[0]:%d.%m.}–{wtage[-1]:%d.%m.})",
                              None, wtage))
            ansichten.extend(
                (f"{WOCHENTAG_KURZ[t.weekday()]}, {t:%d.%m.}", t, None)
                for t in wtage)

        bisher = (self.tag_ansichten[self.tag_index][0]
                  if self.tag_ansichten and 0 <= self.tag_index < len(self.tag_ansichten)
                  else None)
        self.tag_ansichten = ansichten
        if reset:
            self.tag_index = min(1, len(ansichten) - 1)
        else:
            treffer = [i for i, eintrag in enumerate(ansichten)
                       if eintrag[0] == bisher]
            self.tag_index = (treffer[0] if treffer
                              else min(1, len(ansichten) - 1))
        self.tag_index = min(self.tag_index, len(ansichten) - 1)

        self.tag_label.config(text=ansichten[self.tag_index][0])
        zustand = "normal" if len(ansichten) > 1 else "disabled"
        self.tag_zurueck.config(state=zustand)
        self.tag_vor.config(state=zustand)

    def _kalender_zeigen(self, _ereignis=None):
        """Klappt den Kalender unter der Datumsanzeige aus (bzw. zu)."""
        kalender = getattr(self, "kalender", None)
        if kalender is not None and kalender.winfo_ismapped():
            self._kalender_schliessen()
            return
        verfuegbare = {e[1] for e in self.tag_ansichten if e[1] is not None}
        if not verfuegbare:
            return
        momentan = (self.tag_ansichten[self.tag_index][1]
                    if 0 <= self.tag_index < len(self.tag_ansichten)
                    and self.tag_ansichten[self.tag_index][1] is not None
                    else min(verfuegbare))
        self.kalender = KalenderAuswahl(self, self._farben(), verfuegbare,
                                        momentan, self._kalender_tag_waehlen)
        self.kalender.place(in_=self.tag_label, relx=0.5,
                            y=self.tag_label.winfo_reqheight() + 10,
                            anchor="n", bordermode="outside")
        self.kalender.lift()

    def _kalender_schliessen(self):
        kalender = getattr(self, "kalender", None)
        if kalender is not None:
            kalender.schliessen()

    def _kalender_klick_ausserhalb(self, ereignis):
        """Schließt die Ausklappebene bei Klicks außerhalb."""
        kalender = getattr(self, "kalender", None)
        if kalender is None or not kalender.winfo_ismapped():
            return
        if ereignis.widget is self.tag_label or self._ist_im_kalender(ereignis.widget):
            return  # Klick aufs Datum klappt selbst zu
        self._kalender_schliessen()

    def _ist_im_kalender(self, widget) -> bool:
        while widget is not None:
            if widget is self.kalender:
                return True
            widget = getattr(widget, "master", None)
        return False

    def _kalender_tag_waehlen(self, tag):
        """Wechselt nach Kalenderauswahl zur Tagesansicht."""
        self._kalender_schliessen()
        for i, eintrag in enumerate(self.tag_ansichten):
            if eintrag[1] == tag:
                self.tag_index = i
                break
        else:
            return
        self.aktualisiere()

    def _tag_wechseln(self, delta: int) -> None:
        """Blättert zyklisch durch Wochen und Tage."""
        if not self.tag_ansichten:
            return
        self.tag_index = (self.tag_index + delta) % len(self.tag_ansichten)
        self.aktualisiere()

    def _ansicht(self, messwerte: list[Messwert]) -> tuple:
        """Liefert Messwerte, Nüchtern-Flags und Mahlzeiten der gewählten
        Ansicht: ein einzelner Tag oder eine ganze Kalenderwoche."""
        paare = list(zip(messwerte, self.flags))
        mahlzeiten = list(self.mahlzeiten)
        if self.tag_ansichten:
            _, tag, wochen_tage = self.tag_ansichten[self.tag_index]
            filter_tage = ({tag} if tag is not None
                           else set(wochen_tage or []))
            paare = [(m, f) for m, f in paare if m.zeit.date() in filter_tage]
            mahlzeiten = [z for z in mahlzeiten if z.date() in filter_tage]
        return paare, mahlzeiten

    def _marker_wechseln(self):
        """Schalter für Mahlzeit-/Nüchtern-Markierungen in der Anzeige."""
        self.marker_an = not self.marker_an
        if getattr(self, "marker_button", None) is not None:
            self.marker_button.config(
                text="An" if self.marker_an else "Aus",
                style="SchalterAn.TButton" if self.marker_an
                else "SchalterAus.TButton")
        self.aktualisiere()

    def aktualisiere(self):
        if self._im_update:
            return  # gerade laufende Aktualisierung (z.B. Regler-Zug)
        self._im_update = True
        try:
            messwerte = self.messreihe()
            if not messwerte:
                self._setze_ergebnis_leer("Keine Messwerte geladen.")
                return
            self._erneuere_tag_ansicht()
            # Fenster-Regler nur zurücksetzen, wenn Tag/Sensor gewechselt wurde
            schluessel = (self.sensor_auswahl.get(),
                          self.tag_ansichten[self.tag_index][0]
                          if self.tag_ansichten else "")
            fenster_zuruecksetzen = schluessel != self._ansicht_schluessel
            self._ansicht_schluessel = schluessel
            try:
                stunden = float(self.stunden_var.get())
            except (ValueError, tk.TclError):
                stunden = NUCHTERN_STUNDEN_DEFAULT

            # Mahlzeiten/Nüchtern-Flags nur neu berechnen, wenn Sensor oder
            # Nüchtern-Dauer geändert wurden (Tagwechsel nutzt den Cache)
            sensor = self.sensor_auswahl.get()
            if (sensor != self._cache_sensor or stunden != self._cache_stunden):
                self.mahlzeiten = erkenne_mahlzeiten(messwerte)
                self.flags = nuechtern_markieren(messwerte, self.mahlzeiten, stunden)
                self.y_bereich = _skalen_bereich(messwerte)
                self._cache_sensor, self._cache_stunden = sensor, stunden
            nuechtern = [m.mgdl for m, f in zip(messwerte, self.flags) if f]

            # Sanduhr zeigen, während gezeichnet wird
            self.config(cursor="watch")
            self.update_idletasks()
            try:
                self._fuelle_ergebnis(messwerte, nuechtern)
                paare, mahlzeiten_ansicht = self._ansicht(messwerte)
                self.tabelle_paare = (paare, mahlzeiten_ansicht)
                self.tabelle_gefuellt = False
                self.stats_gefuellt = False
                self._tabelle_erneuern()
                self._statistik_erneuern()
                self._fenster_einstellen(paare, fenster_zuruecksetzen)
                self._zeichne_diagramm(paare, mahlzeiten_ansicht)
            finally:
                self.config(cursor="")
        finally:
            self._im_update = False

    @staticmethod
    def _uhrzeit(minuten: float) -> str:
        ganzzahl = int(round(minuten))
        return f"{ganzzahl // 60:02d}:{ganzzahl % 60:02d}"

    @staticmethod
    def _tagesminuten(messwert) -> float:
        z = messwert.zeit
        return z.hour * 60 + z.minute + z.second / 60

    def _fenster_dauer(self) -> float:
        """Gewählte Dauer des Kurvenfensters in Stunden."""
        for dauer in FENSTER_DAUERN:
            if f"{dauer:g} h" == self.fenster_dauer_var.get():
                return dauer
        return FENSTER_STUNDEN_DEFAULT

    def _fenster_start(self) -> float:
        """Fensteranfang in Minuten des Tages, auf 15 min gerastert."""
        return round(self.fenster_var.get() / 15.0) * 15.0

    def _fenster_einstellen(self, paare: list, zuruecksetzen: bool) -> None:
        """Stellt den Schieberegler für die Ansicht ein. Die Kurve selbst
        zeigt immer den ganzen Tag; das Fenster schränkt nur den
        sichtbaren Ausschnitt ein und kann dadurch ohne Neuplot
        flüssig verschoben werden."""
        if not paare:
            return
        einzeltag = paare[0][0].zeit.date() == paare[-1][0].zeit.date()
        if not einzeltag:
            self.fenster_skala.state(["disabled"])
            self.fenster_zeit_label.config(text="")
            return
        self.fenster_skala.state(["!disabled"])

        dauer = self._fenster_dauer() * 60  # Minuten
        erster = self._tagesminuten(paare[0][0])
        letzter = self._tagesminuten(paare[-1][0])
        # nicht weiter schieben, als dass das Fenster noch Werte enthält
        hoechster_start = max(erster + 15.0, letzter - dauer)
        self.fenster_skala.config(from_=erster, to=hoechster_start)
        if zuruecksetzen:
            # nach Möglichkeit um 06:00 beginnen, sonst beim ersten Wert
            wunsch = 360.0 if erster <= 360.0 <= letzter else erster
            self.fenster_var.set(min(max(wunsch, erster), hoechster_start))
        self._fenster_text_aktualisieren()

    def _fenster_text_aktualisieren(self) -> None:
        start = self._fenster_start()
        ende = min(start + self._fenster_dauer() * 60, 1440.0)
        self.fenster_zeit_label.config(
            text=f"{self._uhrzeit(start)} – {self._uhrzeit(ende)} Uhr")

    def _fenster_xlim_setzen(self) -> None:
        """Setzt den sichtbaren Ausschnitt der Tageskurve auf das
        gewählte Fenster, ohne neu zu zeichnen."""
        zugriff = self._canvases.get(self.diagramm_tab)
        if zugriff is None or not getattr(self, "_diagramm_einzeltag", False):
            return
        _, ax, _ = zugriff
        start = self._fenster_start()
        von = datetime.combine(
            self._diagramm_tag,
            time(hour=int(start // 60) % 24, minute=int(start) % 60))
        ax.set_xlim(von, von + timedelta(minutes=self._fenster_dauer() * 60))

    def _fenster_bewegt(self, _wert=None):
        """Schieberegler: Sichtfenster unmittelbar verschieben. Die Kurve
        wird nicht neu gezeichnet, nur der Ausschnitt verschoben; das
        eigentliche Zeichnen übernimmt draw_idle (zusammgefasst und
        dadurch flüssig)."""
        self._fenster_text_aktualisieren()
        zugriff = self._canvases.get(self.diagramm_tab)
        if zugriff is None or not getattr(self, "_diagramm_einzeltag", False):
            return
        _, ax, canvas = zugriff
        self._fenster_xlim_setzen()
        canvas.draw_idle()

    def _tabelle_erneuern(self):
        """Füllt die Messwert-Tabelle neu - aber nur, wenn ihr Reiter
        gerade sichtbar ist. Beim Tagwechsel im Verlaufs-Diagramm wird
        das Einfügen der vielen Zeilen auf den Reiterwechsel verschoben."""
        if self.tabelle_paare is None or self.tabelle_gefuellt:
            return
        sichtbar = (self.notebook is not None
                    and self.notebook.index("current") == 1)  # 1 = Messwerte
        if sichtbar:
            self._fuelle_tabelle(*self.tabelle_paare)
            self.tabelle_gefuellt = True

    def _fuelle_tabelle(self, paare: list, mahlzeiten_ansicht: list):
        self.tabelle.delete(*self.tabelle.get_children())
        mahlzeiten_menge = set(mahlzeiten_ansicht)
        marker = self.marker_an
        for i, (m, fast) in enumerate(paare, start=1):
            note = ("Nüchtern" if fast else "") if marker else ""
            if marker and m.zeit in mahlzeiten_menge:
                note = (note + " " if note else "") + "Mahlzeit erkannt"
            self.tabelle.insert(
                "", "end", tags=("gerade",) if i % 2 == 0 else ("ungerade",),
                values=(i, m.zeit.strftime("%Y-%m-%d %H:%M:%S"),
                        f"{m.mgdl:g}", note))

    def _fuelle_ergebnis(self, messwerte: list[Messwert], nuechtern: list[float]):
        zeiten = (messwerte[0].zeit, messwerte[-1].zeit)
        self.zeilen["Messwerte"].config(text=str(len(messwerte)))
        self.zeilen["Zeitraum"].config(
            text=f"{zeiten[0]:%d.%m. %H:%M} – {zeiten[1]:%d.%m. %H:%M}")
        if self.mahlzeiten:
            text = "; ".join(f"{z:%H:%M}" for z in self.mahlzeiten[:4])
            if len(self.mahlzeiten) > 4:
                text += ", …"
            self.zeilen["Mahlzeiten erkannt"].config(
                text=f"{len(self.mahlzeiten)} ({text})")
        else:
            self.zeilen["Mahlzeiten erkannt"].config(text="keine")

        self.zeilen["Nüchtern-Werte"].config(
            text=f"{len(nuechtern)} von {len(messwerte)}")

        ergebnis = diabetes_wahrscheinlichkeit(nuechtern)
        farben = self._farben()
        if ergebnis is None:
            self.zeilen["Nüchtern Mittelwert"].config(text="-")
            self.zeilen["Streuung"].config(text="-")
            self.wk_label.config(text="nicht bestimmbar",
                                 foreground=farben["schlecht"])
            self.bewertung_label.config(text="")
            self.hinweis_label.config(
                text="Keine Nüchtern-Messwerte gefunden: Für eine Aussage "
                     "muss die Messreihe mindestens die eingestellte "
                     "Stundenzahl nach der letzten Mahlzeit umfassen. "
                     "Für den Kursversuch kann die Nüchtern-Dauer testweise "
                     "verkleinert werden.")
            return

        mittel, streuung, p = ergebnis
        self.zeilen["Nüchtern Mittelwert"].config(text=f"{mittel:.1f} mg/dl")
        self.zeilen["Streuung"].config(text=f"{streuung:.1f} mg/dl")
        self.wk_label.config(
            text=f"{p * 100:.1f} %",
            foreground=(farben["schlecht"] if p >= 0.8 else
                         farben["mittel"] if p >= 0.2 else farben["gut"]))
        self.bewertung_label.config(text=einordnung(p, mittel))
        self.hinweis_label.config(text="")

    def _setze_ergebnis_leer(self, text: str):
        for label in self.zeilen.values():
            label.config(text="-")
        self.wk_label.config(text="-", foreground=self._farben()["text"])
        self.bewertung_label.config(text=text)
        self.hinweis_label.config(text="")

    # ------------------------------------------------ Diagramm

    def _canvas_bereitstellen(self, tab) -> tuple | None:
        """Erzeugt (Figure, Achse, Canvas) für einen Reiter einmalig und
        liefert sie zurück. Rückgabe None, wenn matplotlib fehlt."""
        if self._diagramm_fehlt:
            if not tab.winfo_children():
                ttk.Label(tab, padding=20, text=(
                    "Für dieses Diagramm wird matplotlib benötigt:\n"
                    "    pip install matplotlib\n"
                    "Alle Ergebnisse sind auch ohne Diagramm verfügbar.")).pack()
            return None
        cache = self._canvases.get(tab)
        if cache is None:
            try:
                from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
                from matplotlib.figure import Figure
            except ImportError:
                self._diagramm_fehlt = True
                if not tab.winfo_children():
                    ttk.Label(tab, padding=20, text=(
                        "Für dieses Diagramm wird matplotlib benötigt:\n"
                        "    pip install matplotlib\n"
                        "Alle Ergebnisse sind auch ohne Diagramm verfügbar.")).pack()
                return None
            fig = Figure(figsize=(7, 4), dpi=100)
            ax = fig.add_subplot(111)
            canvas = FigureCanvasTkAgg(fig, master=tab)
            canvas.get_tk_widget().pack(fill="both", expand=True)
            cache = (fig, ax, canvas)
            self._canvases[tab] = cache
        return cache

    def _achsen_stil(self, fig, ax, legende=None, gitter_achse=None):
        """Passt die Farben eines Diagramms an das aktuelle Thema an."""
        f = self._farben()
        fig.patch.set_facecolor(f["plot"])
        ax.set_facecolor(f["plot"])
        ax.tick_params(colors=f["plot_text"], labelsize=9)
        ax.xaxis.label.set_color(f["plot_text"])
        ax.yaxis.label.set_color(f["plot_text"])
        ax.title.set_color(f["plot_text"])
        for kante in ax.spines.values():
            kante.set_color(f["rahmen"])
        if gitter_achse is None:
            ax.grid(alpha=0.4, color=f["gitter"])
        else:
            ax.grid(axis=gitter_achse, alpha=0.4, color=f["gitter"])
        if legende is not None:
            legende.get_frame().set_facecolor(f["flaeche"])
            legende.get_frame().set_edgecolor(f["rahmen"])
            for text in legende.get_texts():
                text.set_color(f["plot_text"])

    def _zeichne_diagramm(self, paare: list, mahlzeiten_ansicht: list):
        """Zeichnet den Verlauf in die bestehende Abbildung. Das
        Canvas-Widget wird nicht neu erzeugt, damit sich die Größe des
        Diagramms beim Wechsel von Tag oder Datei nicht kurz ändert."""
        bereitgestellt = self._canvas_bereitstellen(self.diagramm_tab)
        if bereitgestellt is None or not paare:
            return
        fig, ax, canvas = bereitgestellt
        from matplotlib.dates import DateFormatter, AutoDateLocator

        einzeltag = paare[0][0].zeit.date() == paare[-1][0].zeit.date()
        self._diagramm_einzeltag = einzeltag
        self._diagramm_tag = paare[0][0].zeit.date()
        farben = self._farben()
        fenster_min = next((m for name, m in GLAETTUNG_PRESETS
                            if name == self.glaettung_var.get()), 0.0)
        ax.clear()
        zeiten = [m.zeit for m, _ in paare]
        werte = glaette_verlauf([m for m, _ in paare], fenster_min)
        kurvenname = "Blutzucker" + (f" ({fenster_min:g} min geglättet)"
                                     if fenster_min else "")
        ax.plot(zeiten, werte, "-", color=farben["kurve"],
                lw=0.8 if not einzeltag else 1.4, label=kurvenname)

        marker = self.marker_an
        nüchtern = [(m.zeit, m.mgdl) for m, f in paare if f] if marker else []
        if nüchtern:
            ax.scatter([z for z, _ in nüchtern], [w for _, w in nüchtern],
                       color=farben["punkt"], s=10, zorder=3, label="Nüchtern")
        if marker:
            for mz in mahlzeiten_ansicht:
                ax.axvline(mz, color=farben["mahlzeit"], ls=":", lw=1.2)
        ax.axhline(DIABETES_SCHWELLE, color=farben["schwelle"],
                   ls="--", lw=1.2,
                   label=f"Diabetes-Schwelle {DIABETES_SCHWELLE:g} mg/dl")
        if marker and mahlzeiten_ansicht:
            ax.plot([], [], ":", color=farben["mahlzeit"],
                    label="Mahlzeit erkannt")

        ax.set_ylabel("mg/dl")
        ax.set_xlabel("Uhrzeit" if einzeltag else "Datum")
        if self.y_bereich is not None:
            ax.set_ylim(*self.y_bereich)  # konstante Skala über alle Tage
        legende = ax.legend(loc="upper left", fontsize=8)
        self._achsen_stil(fig, ax, legende)
        ax.xaxis.set_major_locator(AutoDateLocator())
        ax.xaxis.set_major_formatter(
            DateFormatter("%H:%M") if einzeltag else DateFormatter("%d.%m."))
        fig.autofmt_xdate()
        fig.tight_layout()
        if einzeltag:
            self._fenster_xlim_setzen()  # Fenster-Ausschnitt setzen
        canvas.draw()

    def _zeichne_statistik(self):
        """Box-Plot der Blutzucker-Werte je Kalendertag der gewählten
        Ansicht: ist ein einzelner Tag gewählt, gibt es eine Box für
        diesen Tag; ist eine Woche gewählt, eine Box je Tag der Woche.
        Ausreißer (einzelne Sensorartefakte) werden nicht als Punkte
        gezeichnet, die Boxen beschreiben die Verteilung der regulären
        Werte."""
        bereitgestellt = self._canvas_bereitstellen(self.statistik_tab)
        if bereitgestellt is None:
            return
        messwerte = self.messreihe()
        if not messwerte:
            return
        fig, ax, canvas = bereitgestellt

        paare, _ = self._ansicht(messwerte)
        tage = sorted({m.zeit.date() for m, _ in paare})
        daten = [[m.mgdl for m, _ in paare if m.zeit.date() == t]
                 for t in tage]
        beschriftung = [t.strftime("%a\n%d.%m.") for t in tage]

        ax.clear()
        farben = self._farben()
        box_stil = dict(
            boxprops=dict(color=farben["plot_text"]),
            medianprops=dict(color=farben["akzent"]),
            whiskerprops=dict(color=farben["text_schwach"]),
            capprops=dict(color=farben["text_schwach"]),
            showfliers=False)
        try:  # matplotlib >= 3.9 nennt den Parameter tick_labels
            ax.boxplot(daten, tick_labels=beschriftung, **box_stil)
        except TypeError:
            ax.boxplot(daten, labels=beschriftung, **box_stil)

        # Nüchtern-Werte als Punkte über den Boxen (nur bei Markierungen)
        if self.marker_an:
            for i, tag in enumerate(tage, start=1):
                werte = [m.mgdl for m, f in paare
                         if f and m.zeit.date() == tag]
                if werte:
                    ax.scatter([i] * len(werte), werte,
                               color=farben["punkt"], s=6, zorder=3,
                               label="Nüchtern")
        ax.axhline(DIABETES_SCHWELLE, color=farben["schwelle"],
                   ls="--", lw=1.2,
                   label=f"Diabetes-Schwelle {DIABETES_SCHWELLE:g} mg/dl")

        auswahl = (self.tag_ansichten[self.tag_index][0]
                   if self.tag_ansichten else "")
        ax.set_title(f"Blutzucker-Verteilung je Tag - {auswahl}")
        ax.set_ylabel("mg/dl")
        if self.y_bereich is not None:
            ax.set_ylim(*self.y_bereich)
        ax.grid(axis="y", alpha=0.3)
        handles, labels = ax.get_legend_handles_labels()
        eindeutig = dict(zip(labels, handles))
        legende = ax.legend(eindeutig.values(), eindeutig.keys(), fontsize=8)
        self._achsen_stil(fig, ax, legende, gitter_achse="y")
        fig.tight_layout()
        canvas.draw()

    def _statistik_erneuern(self):
        """Zeichnet die Statistik neu - aber nur, wenn ihr Reiter
        sichtbar ist."""
        if self.stats_gefuellt:
            return
        sichtbar = (self.notebook is not None
                    and self.notebook.index("current") == 2)  # 2 = Statistik
        if sichtbar:
            self._zeichne_statistik()
            self.stats_gefuellt = True

    def _tab_gewechselt(self):
        """Stellt die Ansicht des neu gewählten Reiters bereit."""
        self._fenster_leiste_aktualisieren()
        self._tabelle_erneuern()
        self._statistik_erneuern()

    def _fenster_leiste_aktualisieren(self) -> None:
        """Der 8-Stunden-Regler gehört nur zur Kurvenansicht ('Verlauf');
        auf den übrigen Reitern wird er ausgeblendet."""
        auf_verlauf = (self.notebook is not None
                       and self.notebook.index("current") == 0)  # 0 = Verlauf
        if auf_verlauf:
            if not self.fenster_leiste.winfo_ismapped():
                self.fenster_leiste.pack(fill="x")  # wieder unter das Diagramm
        else:
            self.fenster_leiste.pack_forget()


# ---------------------------------------------------------------- Start

def main() -> None:
    basis = os.path.dirname(os.path.abspath(__file__))
    kandidaten = (
        [sys.argv[1]] if len(sys.argv) > 1 else [
            os.path.join(basis, "messwerte-woche.tsv"),
            os.path.join(basis, "messwerte.tsv"),
        ])
    initial = next((p for p in kandidaten if os.path.exists(p)), None)
    app = App(initial)
    app.mainloop()


if __name__ == "__main__":
    main()
