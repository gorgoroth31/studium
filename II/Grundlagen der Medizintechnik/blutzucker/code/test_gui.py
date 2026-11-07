""" GUI-Rauchtest: Einstellungen, Zeitfenster, Marker, Kalender (unsichtbar)."""
import sys

sys.path.insert(0, "/home/matthias/Dokumente/studium/II/Grundlagen der Medizintechnik/blutzucker/code")

import blutzucker_analyse as b

app = b.App()
try:
    app.geometry("1150x750+0+0")
    try:
        app.attributes("-alpha", 0.0)
    except Exception:
        pass
    app.update()

    app.lade_datei("/home/matthias/Dokumente/studium/II/Grundlagen der Medizintechnik/blutzucker/code/messwerte-woche.tsv")
    app.update()
    print("1) geladen, Ansicht:", app.tag_ansichten[app.tag_index][0])
    print("   Regler-Text:", app.fenster_zeit_label.cget("text"),
          "| Dauer:", app._fenster_dauer(), "h")

    # Zeitfenster auf 4 h stellen
    app.fenster_dauer_var.set("4 h")
    app.aktualisiere()
    app.update()
    zugriff = app._canvases[app.diagramm_tab]
    fig, ax, canvas = zugriff
    print("2) 4 h gewählt, Regler-Text:", app.fenster_zeit_label.cget("text"))

    # xlim-Breite in Stunden über matplotlib-Datenummern
    xmin, xmax = ax.get_xlim()
    import matplotlib.dates as mdates
    stunden = (mdates.num2date(xmax) - mdates.num2date(xmin)).total_seconds() / 3600
    print("   xlim-Breite:", round(stunden, 2), "h")

    # 24 h -> ganzer Tag
    app.fenster_dauer_var.set("24 h")
    app.aktualisiere()
    app.update()
    print("3) 24 h -> Regler-Text:", app.fenster_zeit_label.cget("text"),
          "| Regler-Status:", str(app.fenster_skala.cget("state")))

    # Marker-Schalter
    app._marker_wechseln()
    app.update()
    print("4) Marker aus -> Button:", app.marker_button.cget("text"),
          "| marker_an:", app.marker_an)
    app._marker_wechseln()
    app.update()

    # Einstell-/Steuerelemente in der Einstellkarte finden
    einstellungen = [w for w in app.winfo_children()]
    print("5) Sensor-Combobox vorhanden:", app.sensor_auswahl.winfo_exists(),
          "| Glättung:", app.glaettung_var.get(),
          "| Design-Button:", app.dunkel_button.cget("text"))
finally:
    app.destroy()
print("TEST ENDE")
