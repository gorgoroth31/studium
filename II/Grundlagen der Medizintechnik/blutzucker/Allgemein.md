
Sensor Libre3 sendet über BLE Daten alle 60 sek ans mobile Endgerät

# Wie funktioniert der Sensor?

- testet die interstitielle Flüssigkeit -> nicht direkt im Blut
- Zeitversatz von 3 - 5 min
- chemische Messung:
	- Glucose wird von Filament aufgespalten -> (geladener) Wasserstoff entsteht dadurch
- das elektrische Signal in $\micro$A muss verstärkt/gefiltert werden
- ADC wandelt analoges Signal in digitales Signal (integer) um
	- Auflösung: z.B. 10 Bit -> 1024 Stufen
	- Kalibriertier Faktor
	- Wert (Glucose) = Faktor * int => Gleitkommazahl

# Exkurs Diabetes Metabolic Simulator

- Matlab/Simulink as replacement for animal trials
- quasi eigene Bauchspeicheldrüse über Algorithmus, der Blutzucker misst und gibt Signal an Insulin-Pumpe ab
- LT1-Projekt als OSS, das im Browser läuft
- [lt1.org](http://lt1.org)
- Im Bereich Simulation, intelligente Auswertung Profs ansprechen nach Arbeiten 

# Code

- verwendet wird Mistral AI in der CLI mit dem Modell GLM-5.3

Ich möchte ein Python-Skript mit einer GUI, um Messdaten eines Blutzucker-Gerätes einzulesen und zu analysieren, wie hoch die Wahrscheinlichkeit ist, dass Diabetes vorliegt. Diabetes kann vorliegen, wenn der nüchterne Blutzucker > 126 mg/dl beträgt. Der nüchtern-Blutzucker ist der Blutzucker nach min. 8 Stunden ohne Nahrung. Beispielwerte sind in der Datei messwerte.tsv. 