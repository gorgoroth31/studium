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
Es wird ein Wert zwischen -1 und 1 berechnet und die Zwischenräume zeigen eine entsprechende Korrelation auf:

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
	- dessen Ergebnis ungewiss ist und nicht exakt vorausgesagt werden kann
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
> [!hint] Hinweis
> Auf dem Taschenrechner lässt sich der Binomialkoeffizient mit \[n\] \[SHIFT\] \[DIVIDE\] \[k\] berechnen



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
### Beispiele

Studierende schreiben einen Test:
- T+: Der Test ist bestanden
- T-: Der Test ist nicht bestanden

Lediglich ein Teil der Studierenden hat sich auf den Test vorbereitet:
- L+: Der Studierende hat gelernt
- L-: Der Studierende hat nicht gelernt

Wie groß ist die Wahrscheinlichkeit, dass
- Der Studierende hat gelernt, wenn der Test bestanden ist -> **P(L+|T+)**
- Der Studierende hat gelernt und der Test ist bestanden -> **P(L+** $\cap$ **T+)**
- Der Test ist bestanden, wenn der Studierende gelernt hat -> **P(T+|L+)**
- Falls der Studierende nicht gelernt hat, ist der Test bestanden -> **P(T+|L-)**

> [!tldr] Kurz gesagt
> Das, was im Hauptsatz steht, ist die **Bedingung B**. Das, was im kausalen Nebensatz steht ist die **Wahrscheinlichkeit von A**. Sollte kein kausaler Nebensatz vorhanden sein, lohnt es sich zu überlegen, ob eine andere Form der Verkettung vorliegt.


## Stochastische Unabhängigkeit

Zwei Ereignisse heißen (stochastisch) **unabhängig**, wenn $$P(A | B) = P(A)$$ gilt. Dann gilt auch $$P(B|A) = P(B)$$
Hieraus folgt der **Multiplikationssatz**: 
Seien A und B stochastisch unabhängig, so ist $P(A \cap B) = P(A) * P(B)$

da $P(A \cap B) = P(A|B) * P(B) = P(A) * P(B)$

## Satz der totalen Wahrscheinlichkeit

$$P(B) = P(B \cap A) + P(B \cap \bar{A}) = P(B|A) * P(A) + P(B|\bar{A}) * P(\bar{A})$$

![[SatzTotaleWK.png]]

### Beispiel Fabrik

In einer Fabrik stehen 3 Maschinen mit unterschiedlicher Kapazität zur Verfügung:
- Maschine 1, prod. 50% aller Teile, Fehlerrate 0,1%
- Maschine 2, prod. 30% aller Teile, Fehlerrate 0,25%
- Maschine 3, prod. 20% aller Teile, Fehlerrate 0,5%

Wir bezeichnen folgende Ereignisse:
- $M_i$: Maschine i wird zur Produktion eingesetzt (i=1,2,3) (ersetzt A und B)
- $F$: ein fehlerhaftes Teil wird produziert (gesuchte WK)

Frage: Wie groß ist die Wahrscheinlichkeit, ein fehlerhaftes Teil zu erhalten?

(berechnet werden die Wahrscheinlichkeiten, dass ein Teil fehlerhaft ist, *wenn* es aus Maschine i kommt, multipliziert mit der Wahrscheinlichkeit, dass ein Teil aus Maschine i kommt => Addition aller Maschinen)

$$P(F) = P(M_1) * P(F|M_1) + P(M_2) * P(F|M_2) + P(M_3) * P(F|M_3)$$

Ergebnis: 0.225%

## Satz von Bayes

Dient der Bestimmung der bedingten Wahrscheinlichkeit $P(A|B)$, wenn die umgekehrte Wahrscheinlichkeit $P(B|A)$ bekannt ist.

$$P(A|B) = \frac{P(B|A) * P(A)}{P(B)}$$

# Diskrete Zufallsvariablen

> [!definition] Definition
> $X: \Omega -> \mathbb{R}$ heißt diskret, falls $X$ endlich ist, oder abzählbar viele Werte annimmt

## Beispiele

### Einmaliges Werfen eines Laplace-Würfels

X = "Augenzahl"

| $x_i$   | 1               | 2               | 3               | 4               | 5               | 6               |
| ------- | --------------- | --------------- | --------------- | --------------- | --------------- | --------------- |
| $$P_i$$ | $$\frac{1}{6}$$ | $$\frac{1}{6}$$ | $$\frac{1}{6}$$ | $$\frac{1}{6}$$ | $$\frac{1}{6}$$ | $$\frac{1}{6}$$ |

### Zweimaliges Werfen eines Laplace-Würfels

X = "Summe der Augenzahlen"

| $x_i$   | 2                | 3                | 4                | 5                | 6                | 7                | 8                | 9                | 10               | 11               | 12               |
| ------- | ---------------- | ---------------- | ---------------- | ---------------- | ---------------- | ---------------- | ---------------- | ---------------- | ---------------- | ---------------- | ---------------- |
| $$P_i$$ | $$\frac{1}{36}$$ | $$\frac{2}{36}$$ | $$\frac{3}{36}$$ | $$\frac{4}{36}$$ | $$\frac{5}{36}$$ | $$\frac{6}{36}$$ | $$\frac{5}{36}$$ | $$\frac{4}{36}$$ | $$\frac{3}{36}$$ | $$\frac{2}{36}$$ | $$\frac{1}{36}$$ |

## Dichte

Die **Dichtefunktion** (kurz: Dichte) von $X$ ist gegeben durch die Funktion $f: \mathbb{R} -> [0,1]$ mit $$f(X) =
  \begin{cases}
    P(X = x_i) = p_i       & \quad \text{, falls } x = x_i \in \left\{x_1, x_2, ...\right\} \\
    0  & \quad \text{,sonst} 
  \end{cases}
  $$
Die Dichte gibt für jeden Wert einer diskreten Zufallsvariablen $X$ an, mit welcher Wahrscheinlichkeit dieser auftritt. Außerdem ist die Summe aller Wahrscheinlichkeiten 1. Daraus folgt: $0 \leq f(x) \leq 1$ und $\displaystyle\sum_{i \geq 1}{} p_i = 1$

<p align="center">
<img src="./../../img/Dichtefunktion.jpg" width="50%" align="center"/>
</p>

## Verteilung

Die **Verteilungsfunktion** (kurz: Verteilung) von $X$ ist die Funktion $F: \mathbb{R} -> [0,1]$ mit $$F(X) = P(X \leq x) = \displaystyle\sum_{i:x_i \leq x}^{} f(x_i) = \displaystyle\sum_{i:x_i \leq x}^{} P(X = x_i) = \displaystyle\sum_{i:x_i \leq x}^{} p_i$$
Die Verteilung gibt jür jeden Wert der Zufallsvariablen $X$ an, mit welcher Wahrscheinlichkeit ein Wert kleiner oder gleich diesem ist: $P(X \leq x)$. Für die Verteilung $F(X)$ gilt:
$$f(X) =
  \begin{cases}
    1,       & \quad x \geq max(x_i) \\
    0,  & \quad x \leq min(x_i) 
  \end{cases}
  $$
  $F(X)$ ist eine monoton wachsende, rechtsseitig stetige Treppenfunktion mit Wertebereich von 0 bis 1.

<p align="center">
<img src="./../../img/Verteilungsfunktion.jpg" width="50%" align="center"/>
</p>

## Erwartungswert

Der Erwartungswert ist eine Maßzahl für das Zentrum einer Verteilung und ist definiert als gewichtetes arithmetisches Mittel: $$E(X) = \mu = \displaystyle\sum_{i \geq 1} x_i * f(x_i)$$
### Beispiel 2-maliges Würfeln

(Werte s.o.)

$$\mu = 2 * \frac{1}{36} + 3 * \frac{2}{36} + 4 * \frac{3}{36} + 5 * \frac{4}{36} + 6 * \frac{5}{36} + 7 * \frac{6}{36} + \break 8 * \frac{5}{36} + 9 * \frac{4}{36} + 10 * \frac{3}{36} + 11 * \frac{2}{36} + 2 * \frac{1}{36} + 12 * \frac{1}{3} = 7$$
### Rechenregeln

Für **lineare Transformationen** von Erwartungswerten glt insbesondere: $$E(aX + b) = aE(X) + b \break \break E(a) = a \break \break E(X + Y) = E(X) + E(Y)$$
### Symmetrische Verteilung

 Eine Verteilung heißt **symmetrisch** um $c$, wenn die Wahrscheinlichkeitsfunktion $f(x)$ symmetrisch um $c$ ist, d.h. $f(c - x) = f(c+x)$. $c$ bildet hierbei das **Spiegelzentrum**

Der Erwartungswert bei einer symmetrischen Verteilung ergibt $c$.


## Quantile und Median

Der Wert $x_p$ mit $0 < p < 1$, wobei $$P(X \leq x_p) = F(x_p) \ge p \text{ und } P(x \ge x_p) \ge 1 - p$$ heißt $p$-Quantil.

Falls $p = 0.5$, ist $x_{0.5}$ der Median.

## Varianz und Standardabweichung

Sei $X$ eine diskrete Zufallsvariable mit dem Erwartungswert $\mu = E(X)$, so ist die **Varianz** von X definiert als: $$\sigma^2 = Var(X) = E((X - \mu)^2) \break\break = E(X^2) - \mu^2 \break\break = E(X^2) - (E(X))^2 $$
Die **Standardabweichung (Streuung)** von X ist definiert als $$\sigma = +\sqrt{Var(X)}$$
### Beispiel

Beim einmaligen Würfeln sei X die Augenzahl des Würfeln, Es ist $$x_1 = 1, x_2 = 2, ... , x_6 = 6$$ und $$p_i = P(X = x_i) = P(X=i) = \frac{1}{6}$$
Wir berechnen nun die Varianz von X: $$Var(X) = E(x^2) - (E(x))^2 = \frac{1}{6} * 1^2 + \frac{1}{6} * 2^2 + \frac{1}{6} * 3^2 + \frac{1}{6} * 4^2 + \frac{1}{6} * 5^2 + \frac{1}{6} * 6^2 - 3,5^2 \break = 15,17 - 12,25 = \frac{35}{12} \break\break \text{somit gilt: } \sigma = \sqrt{\frac{35}{12}}$$
### Rechenregeln

#### Varianz einer linearen Funktion

Sei $X$ eine Zufallsvariable und $a,b$ reelle Zahlen, so gilt $$Var(a * X +b) = a^2*Var(X) \break\break Var(b) = 0\break\break Var(X + b) = Var(X) \break\break Var(a * X) = a^2*Var(X)$$
#### Summe von unabhängigen Zufallsvariablen

Seien $X$ und $Y$ unabhängige Zufallsvariablen, so gilt $$Var(X + Y) = Var(X) + Var(Y)$$
## Spezielle diskrete Verteilungen

### Bernoulli-Verteilung

**Motivation:**
- Ein Bernoulli-Experiment hat zwei mögliche Ausgänge: Erfolg oder Misserfolg
- Hierfür gibt es feste Wahrscheinlichkeiten: $p$ für Erfolg und $1  - p$ für Misserfolg
- Die Zufallsvariable $X$ mit $$X =
  \begin{cases}
    1,       & \quad \text{mit Wahrscheinlichkeit }p \\
	0,       & \quad \text{mit Wahrscheinlichkeit } 1 - p
  \end{cases}
  $$ ist Bernoulli verteilt und es gilt $T_X$ = {0, 1}

**Beispiel**: Münzwurf, $p = 0.5$

Sei $X$ eine Zufallsvariable, die die Werte 0 und 1 annehmen kann.
Sei $p \in (0,1)$ mit $P(X = 1) = p$. Dann heißt $X$ **bernoulli-verteilt** mit Parameter $p$.

Man schreibt: $X \sim Ber(p)$ 

Es gilt:
- $E(X) = p$
- $Var(X) = p * (1 - p)$

### Binomialverteilung

**Motivation**
- $n$ unabhängige Wiederholungen eines Bernoulli-Experiments $X_1, ... , X_n$ 
- Die Zufallsvariable $X = X_1 + ... + X_n$, welche die Anzahl der Erfolge aus $n$ Bernoulli-Experimenen angibt, folgt dann einer Binomialverteilung
- Eine binomialverteilte Zufallsvariable $X$ hat $n + 1$ mögliche Ausgänge:
	- 0 Erfolge, 1 Erfolge, 2 Erfolge, ..., $n$ Erfolge

Eine Zufallsvariable X heißt **binomialverteilt** mit den Paramtern $n$ und $p$, falls $$P(X = k) = \binom{n}{k}p^k(1-p)^{n-k}$$ für k = 0, 1, 2, ..., $n$
Man schreibt: $X \sim Bin(n, p)$ 

Es gilt:
- $E(X) = n * p$
- $Var(X) = n * p * (1-p)$ 

#### Beispiel

Wie wahrscheinlich ist es, dass eine Familie mit 3 Kindern genau 0, 1, 2 oder 3 Mädchen hat?

Sei $X$ die Anzahl der Mädchen und $p$ die Wahrscheinlichkeit ein Mädchen zu bekommen, welche gerade 0.487 sei.

**Herleitung**:
- $k$ Erfolge = $k$ Mädchen = {0, 1, 2, 3}
- $n$ = 3
- $p$ = 0.487

**In Formel einsetzen**
- $P(X = 0)$: $\binom{3}{0}* 0.487^0 * (1-0.487)^{3-0} = 0.14$
- $P(X = 1)$: $\binom{3}{1}* 0.487^1 * (1-0.487)^{3-1} = 0.38$
- $P(X = 2)$: $\binom{3}{2}* 0.487^2 * (1-0.487)^{3-2} = 0.37$
- $P(X = 3)$: $\binom{3}{3}* 0.487^3 * (1-0.487)^{3-3} = 0.12$

### Diskrete Gleichverteilung

Eine Zufallsvariable $X$ heißt **diskret gleichverteilt** auf dem Träger, $T_X = \{x_1, x_2, ..., x_n\}$, wenn für alle $i = 1, ..., k$ gilt $$p_i = P(X = x_i) = \frac{1}{k}$$, d.h. wenn jedes $X$ gleich wahrscheinlich ist.

**Spezialfall**:

Eine Zufallsvariable $X$ ist gleichverteilt auf den natürlichen Zahlen bis $k$, falls gilt $T_X = \{1, 2, 3, ..., k - 1, k\}$ und $p_i = P(X = x_i) = \frac{1}{k}$

Es gilt dann:
- $E(X) = \frac{k + 1}{2}$
- $Var(X) = \frac{k^2 - 1}{12}$

### Poisson-Verteilung

**Motivation**:
- Die Poisson-Verteilung eignet sich um Zählvorgänge zu beschreiben
- Dabei werden Ereignisse gezählt, die innerhalb eines bestimmten, fest vorgegebenen Zeitraums auftreten.
- Die mögliche Anzahl der Ereignisse ist nicht nach oben beschränkt, d.h. beliebige ganzzahlige Werte können angenommen werden
- Die Poisson-Verteilung modelliert seltene Ereignisse, d.h. die Wahrscheinlichkeit, dass ein Ereignis in einem sehr kleinen Intervall eintritt, ist ebenfalls klein
- Beispiele sind: Seltene Erkrankungen, Schaden- oder Fehlermeldungen

Eine Zufallsvariable $X$ heißt **Poisson-verteilt** mit dem Parameter $\lambda > 0$, falls $$P(X = k) = \frac{e^{- \lambda} \lambda^k}{k!}$$
für $k = 0, 1, 2, ...$

Man schreibt $X \sim Poi(\lambda)$

Es gilt:
- $E(X) = \lambda$
- $Var(X) = \lambda$

- Der Parameter $\lambda$ heißt (Intensitäts- oder Zähl-)Rate
- Die Varianz einer Poisson-verteilten Zufallsvariable ist gleich ihrem Erwartungswert und werden durch den Parameter $\lambda$ beschrieben, d.h. $E(X) = Var(X) = \lambda$
- Die Poisson-Verteilung lässt sich als Grenzverteilung der Binomialverteilung auffassen. Dabei definiert man $\lambda = n * p$ und lässt $n -> \infty$ und $p -> 0$ gehen, so ergibt sich für die binomialverteilte Zufallsvariable $X$ eine Poisson-Verteilung $Poi(\lambda)$ 

#### Beispiel

Das Eintreffen von Kunden an einer Tankstelle wird als Poisson-verteilt angenommen. Im Mittel treffen pro Stunde 6 Autos ein. Hieraus ergibt sich für den Parameter der Poisson-Verteilung $\lambda = 6$.

Wir berechnen die Wahrscheinlichkeit, dass innerhalb einer Stunde mindestens ein Auto eintrifft

$X \sim Poi(\lambda = 6), P(X = k) = \frac{e^{- \lambda} \lambda^k}{k!}$

$(P(X \ge 1) = 1 - P(X = 0)) = 1 - \frac{e^{-6} * 6^0}{0!} = 0.998$


# Stetige Zufallsvariablen

Ab jetzt können die Ausprägungen des Zufallsexperiments unendlich viele Werte annehmen.

**Beispiel**: Glücksrad
- Diskrete Zufallsvariablen: das Glücksrad ist in $n$ (unterschiedlich oder gleich große) Bereiche aufgeteilt
- Stetige Zufallsvariablen: die Zahl, die beim drehen rauskommt, ist die Länge des Kreisumfangs vom Anfang bis zum Ergebnis

-> Alle Werte, die bei diskreten Zufallsvariablen durch Summen ausgedrückt wurden, werden jetzt durch eine Fläche beschrieben 

**TODO**: ganz am Ende von diesem Kapitel eine Übersicht erstellen, die den Unterschied von stetigen zu diskreten Werten genauer beschreibt

## Dichte

Die **(Wahrscheinlichkeits-)Dichte** von $X$ wird durch eine Funktion $f(x)$ beschrieben, für die gilt: $$P(a \le X \le b) = \int\limits_a^b f(x)dx$$
<p align="center">
<img src="./../../img/stetige_dichtefunktion.jpg" width="50%" align="center"/>
</p>


## Verteilung

Die **Verteilungsfunktion** $F(x)$ der Zufallsvariable $X$ ist gegeben durch das Integral $$F(x) = P(X \le x) = \int\limits_{- \infty}^x f(y) \; dy$$
<p align="center">
<img src="./../../img/stetige_verteilungsfunktion.jpg" width="50%" align="center"/>
</p>

## Dichte und Verteilung mit zwei Grenzen

<p align="center">
<img src="./../../img/stetigedichteundverteilung.jpg" width="66%" align="center"/>
</p>

> [!summary] Merke
> Die Verteilungsfunktion ist die **Stammfunktion** der Dichte


## Unabhängigkeit

Zwei stetige Zufallsvariablen $X$ und $Y$ sind **unabhängig**, wenn für alle $x \in \mathbb{R}$ und $y \in \mathbb{R}$ gilt: $$P(X \le x, Y \le y) = P(X \le x) * P(Y \le y) = F_X(x) * F_Y(y)$$
## Erwartungswert 

Der **Erwartungswert** $E(X)$ einer stetigen Zufallsvariablen $X$ mit der Dichte $f(x)$ ist $$\mu = E(X) = \int\limits_{- \infty}^{+\infty} x \; f(x) \; dx$$
### Eigenschaften des Erwartungswertes

1. **Konstante**: Sei $a \in \mathbb{R}$, so gilt $E(a) = a$
2. **Transformation**: Sei $X$ eine stetige Zufallsvariable und $g(x)$ eine reelle Funktion. Dann gilt für $Y = g(X)$: $$E(Y) = E(g(X)) = \int\limits_{- \infty}^{+ \infty} g(x) \; f(x) \; dx$$
3. **Lineare Transformation**: Seien $a, b \in \mathbb{R}$, so gilt für $Y = a X + b$ $$E(Y) = E(aX +b) = aE(X) + b$$
4. **Additivität**: Für zwei Zufallsvariablen $X$ und $Y$ gilt: $$E(X+Y) = E(X) + E(Y)$$
5. **Symmetrische Verteilung**: Ist die Dichte $f(x)$ symmetrisch um den Punkt $c$, d.h. $f(c -x) = f(c + x)$ für alle $x$, so ist $$E(X) = c$$

