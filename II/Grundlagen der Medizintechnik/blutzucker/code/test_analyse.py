"""Kurztest der Analyse-Funktionen (aus der GUI-Datei importiert)."""
import collections

import blutzucker_analyse as b

daten = b.lade_messwerte("messwerte-woche.tsv")
mw = daten["XX0RMEYWLR8"]
mz = b.erkenne_mahlzeiten(mw)
flags = b.nuechtern_markieren(mw, mz, 8.0)
nue = [m.mgdl for m, f in zip(mw, flags) if f]
res = b.diabetes_wahrscheinlichkeit(nue)
print(f"Woche: {len(mw)} Werte, {len(mz)} Mahlzeiten, "
      f"{len(nue)} Nüchtern-Werte, Mittel {res[0]:.1f}, P={res[2]*100:.1f}%")
print("Skalenbereich:", b._skalen_bereich(mw))
print("Einordnung:", b.einordnung(res[2], res[0]))

per_tag = collections.OrderedDict()
for m, f in zip(mw, flags):
    if f:
        per_tag.setdefault(m.zeit.strftime("%d.%m."), []).append(m.mgdl)
for tag, vs in per_tag.items():
    print(f"  Nüchtern {tag}: n={len(vs)}, min={min(vs):.0f}, max={max(vs):.0f}")
