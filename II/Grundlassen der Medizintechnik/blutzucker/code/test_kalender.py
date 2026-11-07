"""Funktionstest für den Kalender-Overlay, ohne sichtbares Fenster."""
import sys

sys.path.insert(0, "/home/matthias/Dokumente/studium/II/Grundlagen der Medizintechnik/blutzucker/code")

import blutzucker_analyse as b

app = b.App()
try:
    app.geometry("1100x700+0+0")
    try:
        app.attributes("-alpha", 0.0)  # unsichtbar, bleibt aber gemappt
    except Exception as e:
        print("Alpha nicht unterstützt:", e)
    app.update()

    # Datei laden (übers Pfadargument geht nicht, da App geladen; direkt):
    app.lade_datei("/home/matthias/Dokumente/studium/II/Grundlagen der Medizintechnik/blutzucker/code/messwerte-woche.tsv")
    app.update()
    print("tag_ansichten:", len(app.tag_ansichten), "aktuell:", app.tag_ansichten[app.tag_index][0])

    # 1) Kalender öffnen
    app._kalender_zeigen()
    app.update()
    kal = getattr(app, "kalender", None)
    print("kalender vorhanden:", kal is not None)
    if kal is not None:
        print("gemappt:", kal.winfo_ismapped(), "geometrie:", kal.winfo_rootx(), kal.winfo_rooty(), kal.winfo_width(), kal.winfo_height())
        tage = [w for w in kal.gitter.winfo_children() if isinstance(w, b.tk.Button)]
        aktiv = [w for w in tage if str(w.cget("state")) == "normal"]
        print("Tagesbuttons:", len(tage), "| aktiv:", len(aktiv), "| deaktiviert:", len(tage) - len(aktiv))
        print("Monat/Titel:", kal.monat_label.cget("text"))
        # 2) Tag per Button-Command wählen (29.10. should be aktiv)
        cmd = aktiv[0].cget("command")
        print("Erster aktiver Tag:", aktiv[0].cget("text"), "| command gesetzt:", bool(cmd))
        from datetime import date as _d
        app._kalender_tag_waehlen(_d(2026, 11, 3))
        app.update()
        print("Nach Auswahl - Ansicht:", app.tag_ansichten[app.tag_index][0],
              "| kalender noch gemappt:", kal.winfo_ismapped())
        # 3) Nochmal öffnen und per Außenklick schließen
        app._kalender_zeigen()
        app.update()
        class _Evt: pass
        e = _Evt(); e.widget = app.sensor_auswahl
        app._kalender_klick_ausserhalb(e)
        app.update()
        print("Nach Außenklick - kalender gemappt:", app.kalender.winfo_ismapped())
finally:
    app.destroy()
print("TEST ENDE")
