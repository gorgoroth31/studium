#stoc #II

# Einführung

Stochastik beschreibt die Gesamtheit der Gebiete Wahrscheinlichkeitsrechnung und mathematische Statistik. Ziel der Stochastik ist es, **Entscheidungen unter Unsicherheit** zu treffen. Hierfür werden theoretische Grundlagen benötigt, die die **Wahrscheinlichkeitsrechnung** bereit stellt. Hierbei handelt es sich um Theorie ohne Daten und es werden **diskrete** und **stetige Zufallsvariablen** definiert.

In der **deskriptiven Statistik** befassen wir uns mit den **Daten, ohne dass wir Schlüsse** aus den Daten ziehen. Wir **beschreiben** also nur die Daten, die wir beobachtet haben.

In der **konfirmatorischen (schließenden) Statistik** bringen wir Daten und Theorie zusammen und **treffen Entscheidungen**, die auf den beobachteten Daten beruhen.

## Grundgesamtheit und Stichprobe

- **Grundgesamtheit**: Alle Personen/Untersuchungsgegenstände, über die eine Aussage getroffen werden soll
- **Stichprobe**: Auswahl von Personen/Untersuchungsgegenständen aus der Grundgesamtheit
- **Repräsentative Stichprobe**: Spiegelt die Grundgesamtheit im Kleinen wider, d.h. auch die Struktur vorhandener Untergruppen wird durch die Stichprobe abgebildet

## Datenanalyse

Zur Datenanalyse stehen die Verfahren der **deskriptiven Statistik** zur Verfügung, sowie **statistische Tests** welche (richtig angewandt) eine **konfirmatorische** Auswertung garantieren

**Deskriptive Statistik**:
- Zusammenfassung der Daten in wenigen, aussagekräftigen Größen (Maßzahlen, z.B. Mittelwerte, Median, Varianz)
- Beschreibung und Erläuterung ohne Bewertung oder Ableitung von Aussagen oder Handlungsempfehlungen

**Konfirmatorische Statistik**:
- Bestätigung und Beurteilung von Aussagen anhand einer Stichprobe und induktiver Schluss auf die Grundgesamtheit


*Zusammengefasst*: Auswahl einer **rep. Stichprobe** aus der **Grundgesamtheit**, mit den Daten aus dieser Stichprobe werden Operationen der **deskriptiven Statistik** ausgeführt, die Daten liefert, anhand derer man mittels Methoden der **konfirmatorischen Statistik** Rückschlüsse auf die Grundgesamtheit ziehen kann

# Deskriptive Statistik

## Grundbegriffe

Gegenstand von (statistischen) Experimenten sind
- **Merkmale**: die zu untersuchenden Eigenschaften, wie z.B. Blutdruck, Herzfrequenz, Unternehmensgewinn
- **Skalenniveau** und der **Datentyp** eines Merkmals hängt davon ab, wie das Merkmal erfasst (gemessen) wird
	-> **Merkmalsausprägung**

| Frage in Fragebogen                                                                                                         | Skala                  | mögl. Operatoren         | stetig/diskret                                                            |                                                                                              |
| --------------------------------------------------------------------------------------------------------------------------- | ---------------------- | ------------------------ | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| Raucherjahre / Pack years                                                                                                   | **verhältnisskaliert** | =, !=, <, >, +, -, \*, / | stetig, metrisch, quantitativ                                             | *most information we can get* <br>=> alles unterhalb kann aus diesen Daten abgeleitet werden |
| Anzahl Zigaretten pro Tag: ____                                                                                             | **intervallskaliert**  | =, !=, <, >, +, -        | stetig,<br>metrisch,<br>quantitativ                                       |                                                                                              |
| Nichtraucher: [ ]<br>Schwacher R. (1-5 Z./Tag): [ ]<br>mäßig starker R. (6-20 Z./Tag): [ ]<br>starker R. (> 20 Z./Tag): [ ] | **ordinalskaliert**    | =, !=, <, >              | diskret,<br>kategorial,<br>qualitativ<br>(Ordnung der Größe nach möglich) |                                                                                              |
| Raucher: ja / nein                                                                                                          | **nominalskaliert**    | =, !=                    | diskret,<br>kategorial,<br>qualitativ                                     | *least information we can get*<br>=> kaum mathematische Möglichkeiten                        |
Cave: Temperatur in Kelvin ist verhältnisskaliert, in Celsius jedoch intervallskaliert!

### Diskret vs. stetige Merkmale

- **Diskrete Merkmale**: ein Merkmal heißt diskret, wenn es nur *abzählbar* viele Werte annehmen kann (< 30)
- **Stetige Merkmale**: ein stetiges Merkmal kann dagegen alle Werte innerhalb eines bestimmten Intervalls annehmen

## Univariate deskriptive Statistik

Im Folgenden werden wir statistische Kennzahlen und graphische Methoden zur Beschreibung eines Merkmals kennen lernen

### Charakterisierung der Merkmale

- **Lagemaße**: wo ist das Zentrum der Verteilung?
- **Streuungsmaße**: Wie sehr schwanken die Beobachtungen um dieses Zentrum?
- **Verteilung**: Streuen die Beobachtungen links und rechts vom Zentrum gleich?

#### Mittelwert

Der **Mittelwert** (das arithmetische Mittel) der Stichprobe ist definiert als:

$$
\bar{x} = \frac{1}{n}(x_{1}+x_{2}+...+x_{n}) = 
$$
$$
\frac{1}{n} \displaystyle\sum_{k=1}^{n} x_{k}
$$
####  Median

Der **Median** teilt eine *geordnete* Stichprobe in zwei Hälften

Gilt für den **Median**:

$$
\tilde{x} =
  \begin{cases}
    x_{\frac{n+1}{2}},       & \quad \text{für } n \text{ ungerade}\\
    \frac{1}{2}(x_{(\frac{n}{2})} + x_{(\frac{n}{2}+1)}),  & \quad \text{für } n \text{ gerade}
  \end{cases}
$$

#### Quantile

Das $\alpha$ - Quantil $\tilde{x}_{\alpha}$ teilt eine geordnete Stichprobe $x_{(...)}$ in zwei Teile, so dass
- ungefähr $\alpha$ x 100% der Daten links von $\tilde{x}_{\alpha}$ sind und
- ungefähr (1 - $\alpha$) x 100% der Daten sind rechts von $\tilde{x}_{\alpha}$

Der **Median** ist z.B. das 50%-Quartil

$$
\tilde{x} =
  \begin{cases}
    x_{k},       & \quad \text{falls } n * \alpha \text{ keine ganze Zahl ist, k ist dann die auf n * \\alpha folgende Zahl}\\
    \frac{1}{2}(x_{(k)} + x_{(k+1)}),  & \quad \text{falls } n * alpha \text{ eine ganze Zahl ist, k = } n * \alpha
  \end{cases}
$$

#### Modus

Der **Modus** bzw. **Modalwert** einer Stichprobe ist definiert als die Ausprägung mit der größten Häufigkeit

### Streuungsmaße

Das Wissen um die Lage des Zentrums einer Verteilung ist fast wertlos, wenn man nichts über die Streuung der Stichprobe weiß

- **Spannweite**: Differenz zwischen dem größten und dem kleinsten Wert der Stichprobe (*min. ordinalskaliert*)
$$
range = x_{max} - x_{min}
$$
- **Interquartilsabstand IQA**: Differenz zwischen dem 3. und 1. Quartil (*min. ordinalskaliert*)
$$
IQA = Q3 - Q1
$$
- **(Stichproben-) Varianz**: (*min. intervallskaliert*)
$$
s² = \frac{1}{n-1}\displaystyle\sum_{i=1}^{n} (x_{i} - \bar{x})² 
$$
$$
= \frac{1}{n - 1}(\displaystyle\sum_{i=1}^{n} (x_{i}²) - n * \bar{x}²)
$$
- **Standardabweichung**: (*min. intervallskaliert*)
$$
s = \sqrt{s²}
$$
> [!attention] Achtung
> Kein Lagemaß ohne Streuungsmaß!
> 
> Beim Berichten von Daten sollte man (wenn möglich) immer Maße für Lage und Streuung angeben:
> 
Sinnvolle Kombinationen sind:
> - Mittelwert +/- Standardabweichung
> - Median und 1. und 3. Quartil

### Grafische Darstellungen

#### Empirische Verteilungsfunktion

Es werden für jede Merkmalseigenschaften die kumulierten Werte eingezeichnet. Hierbei handelt es sich um eine monoton wachsende Treppenfunktion, die an den Ausprägungen $a_1 < ... < a_k$ nach oben springt

![[Pasted image 20261021150316.png]]

#### Box-Plot

![[boxplot.jpg]]

Die Whiskers gehen maximal zum 1.5-fachen des *Interquartilsabstandes (IQA)*. Alles was darüber, bzw. darunter liegt wird als "Ausreißer" deklariert und extra eingetragen.

#### Histogramm

Darstellung der relativen oder absoluten Häufigkeitsverteilung von Messwerten. Der Datenbereich wird in Klassen/Intervalle aufgeteilt. Die Höhe des Rechtecks über jeder Klasse ist proportional zur klassenspez. Häufigkeit.

Beispiel: Körpergröße

| 4 Klassen             | [160, 170) | [170, 180) | [180, 190) | [190, 210) | $\sum$ |
| --------------------- | ---------- | ---------- | ---------- | ---------- | ------ |
| Klassenbreite ($d_j$) | 10         | 10         | 10         | 20         |        |
| Merkmal $h_j$         | 3          | 5          | 2          | 1          | 11     |
| Rel. Häufigkeit       | 3/11       | 5/11       | 2/11       | 1/11       | 1      |
![[histogramm 1.jpg]]

## Bivariate deskriptive Statistik

Bivariate Maßzahlen geben den Zusammenhang zwischen zwei Merkmalen wieder. Im folgenden lernen wir statistische Methoden kennen, die derartige Wechselbeziehung verdeutlichen.

### Korrelation

Eine Korrelation beschreibt die Abhängigkeit zw. zwei quantitativen Merkmalen
- positive Korrelation: je mehr X, desto mehr Y
- negative Korrelation: je mehr X, desto weniger Y

Eine Korrelation erlaubt **keine** Rückschlüsse auf eine Kausalität, d.h. es kann weder gesagt werden, ob ein Merkmal Ursache des anderen ist, noch ob überhaupt ein Ursache-Wirkungsprinzip besteht.

### Scatterplot/Streudiagramm

Bei stetigen Daten können die Datenpunkte ($x_i$, $y_i$) sehr anschaulich in einem **Scatterplot, bzw. Streudiagramm** dargestellt werden.

### Kovarianz

Die Kovarianz wird verwendet, um das Vorliegen eines linearen, monotonen Zusammenhangs zw. zwei Zufallsvariablen zu überprüfen.

Die Formel zur Berechnung lautet:

$$
s_{xy} = \frac{\sum_{i=1}^n(x_i - \bar{x})*(y_i - \bar{y})}{n - 1}
$$

### Korrelationskoeffizient nach Pearson

Maß für den Grad d. **linearen Zusammenhangs** zw. zwei min. intervallskalierten Merkmalen und gegeben durch:

$$
r_{xy} = \frac{\text{Kovarianz}}{\text{Produkt der Standardabweichungen}}
$$
$$
= \frac{\sum_{i=1}^n(x_i - \bar{x})*(y_i - \bar{y})}{\sqrt{\sum_{i=1}^n(x_i - \bar{x})^2 * \sqrt{\sum_{i=1}^n(y_i - \bar{y})^2}}}
$$
Es wird ein Wert zwischen -1 und 1 berechnet und die Zwischenräume eine entsprechene Korrelation aufzeigt:

- Kovarianz = 1: **vollständige Korrelation**
- 0 < Kovarianz < 1: **partielle Korrelation**
- Kovarianz = 0: **vollständige Unkorrelation**
- -1 < Kovarianz < 0: **partielle Antikorrelation**
- Kovarianz = -1: **vollständige Antikorrelation**


> [!tip] Tipp
> Bei der Berechnung des Korrelationskoeffizienten nach Pearson, und auch später bei der Linearen Regression, hilft es, folgende Tabelle aufzustellen, und für jeden Wert $x_i$ und $y_i$ die Werte in der Tabelle einzutragen

| $x_i$           | $y_i$         | $x_i - \bar{x}$ | $y_i - \bar{y}$ | $(x_i - \bar{x})^2$ | $(y_i - \bar{y})^2$ | $(x_i - \bar{x})*(y_i - \bar{y})$ |
| --------------- | ------------- | --------------- | --------------- | ------------------- | ------------------- | --------------------------------- |
| 0               | 6             | -2              | 5               | 4                   | 25                  | -10                               |
| 1               | 4             | -1              | 3               | 1                   | 9                   | -3                                |
| ...             |               |                 |                 |                     |                     |                                   |
| $\bar{x} = 0.5$ | $\bar{y} = 5$ |                 |                 | $\sum = 5$          | $\sum = 34$         | $\sum = -13$                      |

### Lineare Regression

Die Regressionsgerade ist diejenige Gerade $$ŷ_{i} = ß_{0} + ß_{1}*x_{i}$$, die die Summe der quadrierten Abstände minimiert.

Dies ergibt $$
ß_{1} = \frac{\sum_{i=1}^n(x_i - \bar{x})*(y_i - \bar{y})}{\sum_{i=1}^n(x_{i} - \bar{x})^2} = \frac{s_{xy}}{s_{x}^2}
$$ und 

$$
ß_{0} = \bar{y} - ß_{1} * \bar{x}
$$

- Beschriebt die **Art d. linearen Zusammenhangs** zwischen einer abhängigen Variablen und einer (oder mehreren) unabhängigen Variablen.
- Erlaubt die **Vorhersage** d. Wertes d. abhängigen Variable durch den Wert d. unabhängigen Variablen

#### Anwendungsprobleme

- Regressionsgerade ist stark von **Ausreißern abhängig**
  -> Ausreißer mit Box Plot identifizieren und ggf. ohne die Ausreißer bilden, oder 2 Varianten bilden (mit/ohne Ausreißer)
- **Keine Extrapolation** über den Wertebereich d. Stichprobe hinaus zulässig! 
  -> Regressionsgerade beginnt kurz vor erstem und endet kurz nach letztem x-Wert, keine "Vorhersagen" anhand d. Regressionsgeraden treffen

# Wahrscheinlichkeitsrechnung

## Grundbegriffe

- **Zufallsexperiment/Zufallsvorgang**: Hierbei handelt es sich um ein Experiment,
	- das nach einer ganz bestimmten Vorschrift (mit/ohne Zurücklegen) ausgeführt wird,
	- unter gleichen Bedingungen beliebig oft wiederholbar ist und
	- dessen Ergebnis ungewiss ist und nicht exakt orausgesagt werden kann
- **Elementarereignis $\omega$**: $\omega_{1}$ = "Kopf" und $\omega_{2}$ = "Zahl"
- **Ergebnisraum $\Omega$ (Gesamtraum)**: $\Omega$ = {"Kopf", "Zahl"}
- Ergebnis $A \subseteq \Omega$: A = {"Kopf"} (bzw. A ist gerade -> A = {2, 4, 6})
	- mit $\emptyset$ wird die **leere Menge** bezeichnet, man spricht hier von einem unmöglichen Ereignis, während $\Omega$ das sichere Ereignis ist

### kartesisches Produkt

Der Ergebnisraum von zwei zusammengesetzten, einander nicht beeinflussenden Zufallsexperimenten ist das **kartesische Produkt** $$\Omega = \Omega_{1} \times \Omega_{2}$$
der beiden Ereignisräume $\Omega_{1}$ und $\Omega_{2}$

Beispiel: zweimaliges Würfeln: $\Omega$ = {1,2,3,4,5,6} x {1,2,3,4,5,6}

### Wahrscheinlichkeit P(A)

Chance für das Eintreten von A

### Laplace Wahrscheinlichkeit

Besteht der Ereignisraum $\Omega$ aus nur endlich vielen Elementarereignissen, die alle die gleiche Wahrscheinlichkeit haben, dann gilt für jedes Ereignis A: $$P(A) = \frac{|A|}{|\Omega|} = \frac{\text{Anzahl der für A günstigen Ausgänge}}{\text{Anzahl der möglichen Ausgänge}}$$
### Axiome von Kolmogorov

1. $P(A) \geq 0$ 
2. $P(\Omega) = 1$
3. $A \cap B = \emptyset => P(A \cup B) = P(A) + P(B)$

## Kombinatorik

Die **Kombinatorik** beschäftigt sich mit der Anzahl der möglichen Anordnungen bei einem Versuch:

1. Gegeben seien n verschiedene Objekte. Wie viele verschiedene Anordnungsmöglichkeiten (unterschiedlicher Reihenfolgen) gibt es?
   -> Anzahl aller **Permutationen**
2. Gegeben seien n verschiedene Objekte, hiervon werden k zufällig ausgewählt, wobei es nicht auf die Reihenfolge ankommt. Wie viele Möglichkeiten gibt es?
   **Beispiel**: Lotto 6 aus 49

### Binomialkoeffizient

Es seien n und k natürliche Zahlen mit $k \leq n$. Dann wird der Binomialkoeffizienz (gesprochen als "n über k") definiert als: $$\binom{n}{k} = \frac{n!}{k!(n-k)!}$$

### Vier Grundaufgaben der Kombinatorik

- Aus n verschiedenen Objekten werden k ausgewählt
- **Wie viele Möglichkeiten gibt es?**
   Dies hängt davon ab, ob die Reihenfolge eine Rolle spielt und ob ein Objekt mehrfach ausgewählt werden kann (Stichwort *mit Zurücklegen*)


|                  | mit Zurücklegen          | ohne Zurücklegen        |
| ---------------- | ------------------------ | ----------------------- |
| mit Reihenfolge  | $$n^k$$                  | $$\frac{n!}{(n - k)!}$$ |
| ohne Reihenfolge | $$\binom{n + k - 1}{k}$$ | $$\binom{n}{k}$$        |

## Bedingte Wahrscheinlichkeit

**P(A | B)** heißt **Wahrscheinlichkeit von A unter der Bedingung B**

$$P(A|B) = \frac{P(A \cap B)}{P(B)}$$

oder umgeformt: $$P(A \cup B) = P(A|B) * P(B) = P(B | A) * P(A)$$ 