#medtech #III 

<hr>

# EKG

Bestimmung zur Herzfrequenz, EKG im Praxiseinsatz
Verwendetes Gerät: Creative Medical PC-80B
Messung von Spannungswerten über die Zeit

## Fragestellungen: Was wollen wir messen?

- Signatur eines Menschen feststellen -> Zuordnung von EKG-Daten zu Testpersonen
- Wie schnell ist Kaffee-Konsum im EKG feststellbar?
- Ist Schmerz feststellbar? (Kneifen, IQ-Test in der Gruppe) 
- Ist ein Elektroschock in den Daten sichtbar?

## Störfaktoren beseitigen

- Vor Messung aufs Klo gehen
- 3 min Ruhe vor Messung

## Inbetriebnahme

Gerät installieren

## Messprotokoll

Dauer, Position, Bewegung/Leistung, Anzahl
Verwendung von Einthoven

## Datenaufnahme

Art der Daten, Abtastrate, Auflösung Schnittstelle

## Datenverarbeitungs Protokoll

`python3 scpinfo.py --csv 6 ~/Dokumente/ecg-viewer-daten/ECG_0/1.SCP > ../rohdaten.csv

`python3 script.py`

`python3 auswertung.py`

In aufnahmen_skaliert.csv liegen die Spannungswerte der Ableitung für die entsprechende Zeit

## Messkette

Herz ist eine Spannungsquelle und hat Aktionspotenziale (-30 bis + 100$\micro$v) 

Elektrode: 0,5 - 5mV

Kennzahlen ADC (Analog-Digital-Converter): Abtastrate soll ziemlich hoch sein (160 Hz nicht so viel, aber OK) => Sinus-Kurve wird anhand mehrerer Zeitsprünge abgetastet und je öfter die Abtastung passiert, desto genauer kann die Kurve modeliert werden
Shannon-Theorem/Nyquist: Grundregel um schönes Signal zu bekommen
=> Abtastrate muss min. doppelt so groß wie die Sinus-Kurve sein, sonst tritt ungewollte Schwingung auf (wie beim Video machen, wenn Kamera mit 25 fps aufzeichnet und das Objekt sich mit 25 Rpm dreht, steht das Objekt quasi still, bei >25 Rpm dreht sich das Objekt im Video korrekt, bei <25 Rpm sieht es so aus, als ob das Objekt sich nach hinten dreht)
=> Filter, der alles über 1/2 Abtastrate rausfiltert = Anti-Aliasing

Auflösung: in bit (gute Auflösung wäre 12 bit = 4096)
3V / 4096 => ~0,8 mV (wir können mit 0,8 mV auflösen)
=> 0,8 mV ist auf jeden Fall ausreichend, da ja Verstärker den kleinsten Wert (0,5 mV der Elektrode) verstärkt

ADC wandelt Spannung in 0,8 mV Schritten in Zahl um (<0,8mv = 1, >0,8mv und <0,16mv = 2 usw.....)

Filter: Hochpassfilter (für Störungen z.B. Muskelzittern)
Tiefpassfilter (für Schwankungen)

## Auswertung Herzfrequenz

Pan-Tompkins-Algorithmus:
- fs=160 (frequenz der abtastrate)

Wir haben Sprünge in der Linie (gibt's da n Problem?

- Ableitung wird gebildet
- Dann quadriert man noch alles

[https://physionet.org/](Physionet Arrythmie Datenbank)

Ich brauch liste von intervall zu intervall und wie viel zeit 
-> beat zu beat herzfrequenz berechnen mit standardabweichung

## Learnings

- alles dokumentieren (verw. Geräte, Aufzeichnung d. Messversuchs (wann startet die Ruhephase, wann das Spiel/Schmerz etc...), Prompts)
- gescheite Prompts erstellen, damit Script möglichst gut ist
- Daten backup!!!

# Blutzucker

- verw. Gerät: Libre3Sensor
- Pat.: Prof

### Unterschiedliche Versuche

- morgen/abend kohlenhydrate konsum
- kartoffeln
- traubenzucker
- an einem morgen zum frühstück eine Banane und am nächsten Morgen die gleiche Äquivalente an Kohlenhydrate in Form von Traubenzucker

### Protokoll

- 8 Stunden vor Messung nichts essen
- Letzte Mahlzeit mit Uhrzeit festhalten
- Banane 20g Kohlenhydrate
- Traubenzucker 26g
- wie lange die Messung?

# Beschleunigung

- Center of mass Sensor

## Versuch

Fragestellung: Wie oft wippe ich mit den Beinen in einer Stunde (%-Satz)? Habe ich ein Bein, das mehr wippt?
Erweitert: Messung in verschiedenen Vorlesungen -> haben die unterschiedlichen Vorlesungen Einfluss auf Wipp-Verhalten?

Kontrolle:

Verwendete Sensoren: Shimmer3R GSR+ von der Hochschule gestellt

Ideen:
- Koffeinkonsum erkennbar? -> In Zwischenpause von Medizin muss ich Kaffee holen

### Protokoll

- Sensor 1 kommt an linken Knöchel
- Sensor 2 kommt an rechten Knöchel
- zu Vorlesungsanfang Messung beginnen
- an Vorlesungsende Messung beenden

### Auswertung

Auswertung in eigens geschriebener Anwendung, in der entweder nur eine Messung analysiert wird, oder zwei Messungen miteinander verglichen werden können

Anzeige:
- in der linken Hälfte/$\frac{3}{4}$ d. Bildschirms ist der Graph und auf der rechten Seite werden verschiedene Daten dargestellt
	- Graph: kann auf Zeitfenster eingeschränkt werden (in Minuten)
	- Datenanzeige: wie viele Minuten wurde insgesamt gewippelt? Prozentsatz der gesamten Zeit?

CSV:
- 256 Messungen in einer Sekunde, bzw. Automatische Erkennung anhand d. Timestamps

Zu erörtern:
- Wie wird Wippen erkannt? -> in Ruhe kau BeschlSensitivitäts-Einstellung in der App?
- Wie sehen die Daten aus? -> shimmer/sample.csv
- Herzfrequenz über Fourier auswerten