---
id: odmr_experiment_ger
title: "ODMR – Experiment: Optisch Detektierte Magnetresonanz"
---

# Anleitung: Aufbau eines ODMR‑Setups (Optisch Detektierte Magnetresonanz)

In diesem Workshop bauen wir ein ODMR‑System (Optisch Detektierte Magnetresonanz) mit dem UC2‑modularen Mikroskop‑Werkzeugkasten und NV‑Diamanten auf. ODMR ist eine Quantensensorik-Technik, mit der wir Magnetfelder messen, indem wir Änderungen der Fluoreszenz von Quantensystemen beobachten. Dieses Experiment führt Studierende in Quantenmechanik, Spin‑Physik und moderne Sensortechniken bei Raumtemperatur ein.

![](../IMAGES/ODMR_setup/ODMR_SETUP_17.jpg)
*3ODMR‑Setup*

**Was wir messen und lernen**

Durch dieses Experiment lernen die Schüler:
* Wie Quantensysteme optisch manipuliert und gemessen werden können
* Die Beziehung zwischen Magnetfeldern und Quantenspinzuständen  
* Wie Mikrowellenstrahlung Elektronenübergänge beeinflussen kann
* Die Prinzipien hinter der konfokalen Mikroskopie und Fluoreszenzdetektion
* Reale Anwendungen der Quantensensorik

**Technische Details des ODMR-Verfahrens**

Das Ziel des ODMR-Aufbaus ist es, zu verstehen, wie wir Magnetfelder optisch messen können, indem wir die Fluoreszenz im Resonanzfall reduzieren, wenn Mikrowellen mit einem Diamanten interagieren. Dieser Effekt ist interessant, um Magnetfelder indirekt durch optische Auslesung präzise zu messen.

Was wir konkret messen, ist die Resonanz der Defektstelle in einem Diamanten mit NV-Zentren. Wir haben kleine Diamanten mit einem Durchmesser von etwa 100 Nanometern und mehreren NV-Stellen auf einer Leiterplatte, die als Antenne dient. Diese regen wir mit Laserlicht einer bestimmten Wellenlänge an. Auch ohne angelegte Mikrowellen können wir die Fluoreszenz des Diamanten messen. Das bedeutet, dass wir den Diamanten mit grünem Licht (532 Nanometer) anregen und die Emissionen im roten Spektrum (über 600 Nanometer) messen können.

Die Kernidee besteht darin, dass wir bei Anwendung von Mikrowellen den Zeeman-Effekt beobachten können, indem wir den Spin-Flip in negative und positive Komponenten aufspalten, wobei sich die Verringerung der Fluoreszenz symmetrisch zu den jeweiligen negativen und positiven Teilen verschiebt.

## Diagramm

![](../IMAGES/odmrdiagramm.png)
*Schema des ODMR‑Aufbaus mit beschrifteten Komponenten*

## Benötigte Materialien

1. Grundplatte zur Montage
2. Grüner Laserdiode (532 nm) zur NV‑Anregung
3. Zwei 45°‑Spiegel zur Strahllenkung
4. Strahlteiler mit Filter für Anregung und Fluoreszenz
5. Konvexlinse zum Fokussieren des Lasers
6. Lichtsensor (Photodiode) zur Fluoreszenzdetektion
7. Elektronik‑Steuerbox mit Mikrowellengenerator
8. XY‑Stage mit NV‑Diamantprobe
9. Schirm für erste Justage
10. Farbfilter (rot) zur Fluoreszenzisolation
11. Magnet zur Erzeugung des externen Magnetfelds
12. Mikrowellenantenne zur Spinmanipulation

![](../IMAGES/image5.png)
![](../IMAGES/odmr_components.jpg)
*Alle Komponenten im Kit*

## Funktionsprinzip

Das ODMR‑Setup funktioniert, indem Laserlicht verwendet wird, um Stickstoff‑Vakanzen (NV‑Zentren) in Diamantkristallen anzuregen und deren Fluoreszenz zu detektieren. Wenn Mikrowellen bei der Resonanzfrequenz (ca. 2,87 GHz) angelegt werden, bewirken sie Übergänge zwischen quantenmechanischen Spin‑Zuständen, was zu einer messbaren Abnahme der Fluoreszenzintensität führt. Dieser Effekt bildet die Grundlage für hochsensible Magnetfeldmessungen.

Das System arbeitet als Quantenmagnetometer, indem es die Fluoreszenz bei variierenden Mikrowellenfrequenzen überwacht. In der Resonanz werden weniger Photonen emittiert, da Spin‑Übergänge stattfinden, was charakteristische Dips im Fluoreszenzsignal erzeugt. Externe Magnetfelder verschieben diese Resonanzfrequenzen, was eine präzise Bestimmung der Magnetfeldstärke ermöglicht.

### Theoretischer Hintergrund

**Quanten‑Spin und NV‑Zentren**
Stickstoff‑Vakanzen (NV‑Zentren) sind Punktdefekte in Diamant, bestehend aus einem Stickstoffatom neben einer leeren Gitterstelle. Diese Quantensysteme weisen einzigartige Eigenschaften auf, die sie ideal für Sensorik machen:

**Elektronische Struktur und Spin‑Zustände**

* NV‑Zentren besitzen einen Spin‑1‑Grundzustand mit drei Projektionen: mₛ = –1, 0, +1
* Der mₛ = 0‑Zustand ist um ca. 2,87 GHz von den mₛ = ±1‑Zuständen getrennt
* Anregungs‑ und Relaxationszyklen sind spinabhängig

**Prinzip der Optisch Detektierten Magnetresonanz**

1. **Optisches Pumpen**: Grünes Laserlicht (532 nm) initialisiert NV‑Zentren bevorzugt in den mₛ = 0‑Zustand
2. **Mikrowellenmanipulation**: Resonante Mikrowellen treiben Übergänge zwischen den Spin‑Zuständen
3. **Optische Auslese**: Die Intensität der roten Fluoreszenz hängt von der Spin‑Zustandsverteilung ab
4. **Magnetempfindlichkeit**: Externe Magnetfelder verschieben Resonanzfrequenzen über den Zeeman‑Effekt

![](../IMAGES/image8.png)
*NV‑Zentrum im Diamantgitter*

**Zeeman‑Effekt und Magnetfeldmessung**
Bei Anlegen eines externen Magnetfelds spalten sich die Energie­niveaus gemäß:
E = D + γ mₛ B\_z (wobei D ≈ 2,87 GHz, γ das gyromagnetische Verhältnis und B\_z das Magnetfeld ist)
Diese Aufspaltung erzeugt zwei Resonanzpeaks, getrennt um 2γB\_z. Die Frequenzdifferenz liefert direkt die Magnetfeldstärke.

**Quantenkohärenz und Empfindlichkeit**
NV‑Zentren behalten Quantenkohärenz bei Raumtemperatur, was ermöglicht:

* **Einzelspin‑Empfindlichkeit**: Optische Adressierung einzelner NV‑Zentren
* **Lange Kohärenzzeiten**: Zustände bleiben Mikrosekunden stabil
* **Hohe räumliche Auflösung**: Magnetfeldkartierung im Nanobereich
* **Breiter Temperaturbereich**: Betrieb von Kryo‑ bis erhöhten Temperaturen

**Konfokales Mikroskopie‑Setup**
Die Optik folgt konfokalen Prinzipien:

* **Anregungsweg**: Laserstrahl wird mit einer Konvexlinse auf NV‑Zentren fokussiert
* **Detektionsweg**: Fluoreszenz wird durch die gleiche Linse gesammelt (konfokale Anordnung)
* **Spektrale Trennung**: Dichroitischer Strahlteiler trennt Anregungs‑ und Fluoreszenzwellenlängen
* **Optische Detektion**: Ein Fokus‑Objektiv leitet das Licht auf eine Photodiode (Adafruit) zur Signal­auslese

**Moderne Anwendungen und Bedeutung**
ODMR mit NV‑Zentren ist eine führende Quantensensorik‑Technologie mit Anwendungen in:

* **Biomedizinischer Bildgebung**: Magnetfeldmapping in lebenden Zellen und Geweben
* **Materialwissenschaft**: Untersuchung magnetischer Domänen und Spin‑Transport
* **Fundamentaler Physik**: Tests der Quantenmechanik und Messung physikalischer Konstanten
* **Quanteninformation**: Bausteine für Quantencomputer und -netzwerke

### Diamanten sind des Physikers bester Freund

NV steht für Nitrogen‑Vacancy, d. h. ein Diamant mit einem spezifischen „Verunreinigungs“-Defekt, oft sichtbar als rosa Färbung.

**Wie entstehen NV‑Diamanten?**
Diamanten bestehen aus einem Kohlenstoffgitter. In einem NV‑Diamanten fehlt ein Kohlenstoffatom und wird durch ein Stickstoffatom ersetzt. Dabei entsteht eine benachbarte Vakanz – das NV‑Zentrum.

**Was macht NV‑Diamanten besonders?**

* Spin‑Zustände sind mit Laserlicht, Magnetfeldern und Mikrowellen manipulierbar und auslesbar
* NV‑Zentren sind stabile Quantensysteme bei Raumtemperatur, geeignet für Quantencomputer
* Außerordentliche Empfindlichkeit gegenüber Magnetfeldern, elektrischen Feldern und Temperatur
* Einzelne NV‑Zentren sind optisch adressierbar und steuerbar



## Anleitung: ODMR‑Aufbau

### Sicherheitshinweise

:::danger Laser

Nie in den Laser blicken, er schädigt das Auge sofort. Den Laser nie unbeabsichtigt einschalten und nur, wenn er fest montiert ist. Vor jedem Umbau ausschalten.

Vor dem Einschalten die Strahlrichtung prüfen: Der Strahl läuft immer parallel zur Tischoberfläche und immer von euch weg. Reflektierende Schmuckstücke ablegen und reflektierende Objekte vom Tisch entfernen.

:::

:::danger Magnete

Personen mit Implantaten müssen vorher Bescheid wissen und die Lehrperson informieren. Lose Magnete nicht verschlucken und sofort der Lehrperson melden.

Elektronische Geräte und Karten (Handys, Bankkarten) fernhalten.

:::

## Schritt 1: Zusammenbau der optischen Komponenten

### 1.1 Einrichtung des ODMR-Aufbaus mit Bildern
Bauen Sie den Aufbau wie auf den Fotos gezeigt auf. Dadurch entsteht eine für ODMR-Messungen optimierte konfokale Mikroskopiekonfiguration. Dies ist die Grundkonfiguration, bei der der Laser auf den Diamanten fokussiert wird und das Fluoreszenzsignal dann zum Detektor zurückkehrt.

Dies ist eine empfohlene Schritt-für-Schritt-Anleitung zum Aufbau des ODMR-Setups. Sie können es nach Belieben gestalten. Elemente wie der XY-Tisch und die Grundplatte können in Ihrer Version verbessert werden. Dies hat keinen Einfluss auf die Funktion oder das Ergebnis.


![](../IMAGES/ODMR_setup/ODMR_SETUP_1.jpg)
*Die Box in ihrer vollständigen Form*

![](../IMAGES/ODMR_setup/ODMR_SETUP_2.jpg)
*Öffnen Sie die Box*

![](../IMAGES/ODMR_setup/ODMR_SETUP_3.jpg)
*Alle Komponenten für Experimente wie Interferometer, Polarisation usw.*

![](../IMAGES/ODMR_setup/ODMR_SETUP_9.jpg)
*Beginnen wir damit, den 532-nm-Laser so auf das Gitter zu setzen, dass der Laser nach rechts zeigt. Schalten Sie ihn noch nicht ein.*

![](../IMAGES/ODMR_setup/ODMR_SETUP_10.jpg)
*Fügen Sie die 45°-Kinematikspiegelhalterung hinzu – falls sie 90° beträgt, können Sie sie die Halterung öffnen und ihre Ausrichtung ändern.*

![](../IMAGES/ODMR_setup/ODMR_SETUP_11.jpg)
*Fügen Sie die dichroitische Spiegelhalterung hinzu, damit der reflektierende grünliche Filter das Licht nach links reflektiert.*

![](../IMAGES/ODMR_setup/ODMR_SETUP_12.jpg)
*Sie können die Einrichtung testen, indem Sie den Laser einschalten – SCHAUEN SIE NICHT IN DEN LASER*

![](../IMAGES/ODMR_setup/ODMR_SETUP_13.jpg)
*Fügen Sie die Linse f=44.5 mm hinzu und beobachten Sie, wo sie das Licht fokussiert*

![](../IMAGES/ODMR_setup/ODMR_SETUP_14.jpg)
*Sie können den Fokus mit der weißen Karte verfolgen*

![](../IMAGES/ODMR_setup/ODMR_SETUP_15.jpg)
*Fügen Sie die XYZ-Stage mit dem daran befestigten Diamanten hinzu. Stellen Sie ihn so ein, dass der schwarze Punkt, auch bekannt als Diamant, ungefähr im Fokus des Lasers platziert ist. Auf dem Bild ist der Magnet bereits hinter den Diamanten platziert. Sie können dies tun, müssen ihn aber später wieder entfernen, sodass Sie diesen Schritt vorerst auch überspringen können.*

![](../IMAGES/ODMR_setup/ODMR_SETUP_16.jpg)
*Fügen Sie die Fotodiode hinter dem dichroitischen Spiegel ein. Achten Sie darauf, dass die Linse zum rote Emissionsfilter zeigt, der das Anregungslicht blockiert.*

![](../IMAGES/ODMR_setup/ODMR_SETUP_17.jpg)
*Verbinden Sie das I2C-Kabel (Stemma) mit der ODMR-Platine, die die zur Anregung des Diamanten erforderliche Hochfrequenzschwingung erzeugt.*


![](../IMAGES/ODMR_setup/ODMR_SETUP_18.jpg)
*Fügen Sie eine Puzzle-Schicht hinzu, um alles zu fixieren*

![](../IMAGES/ODMR_setup/ODMR_SETUP_19.gif)
*Passen Sie die Diamanten in Bezug auf den Laserfokus in X/Y/Z an, um sicherzustellen, dass wir den Diamanten im Fokus des grünen Laserlichts treffen. Dies erfordert einige Tests und Übung. Passen Sie die XYZ-Bühne an, um den Diamanten im Fokus der Linse zu platzieren. Der Diamant sollte durch den Rotfilter betrachtet hell leuchten, was auf eine effiziente Anregung der NV-Zentren hinweist. Der Fleck auf dem Diamanten sollte möglichst klein sein. Dies wird erreicht, wenn der Abstand zwischen der Linse und der Diamant-Leiterplatte der Brennweite der Linse (44.5 mm) entspricht.*

![](../IMAGES/ODMR_setup/ODMR_SETUP_20.gif)
*Identifizieren Sie das Fluoreszenzsignal mit dem roten Zusatzfilter*

![](../IMAGES/ODMR_setup/ODMR_SETUP_21.gif)
*Stellen Sie den Diamanten in Y ein (dieser Mechanismus kann sich in Ihrer Version geändert haben)*

![](../IMAGES/ODMR_setup/ODMR_SETUP_22.gif)
*Nahaufnahme: Identifizieren Sie das Fluoreszenzsignal mit dem roten Zusatzfilter*

![](../IMAGES/ODMR_setup/ODMR_SETUP_23.gif)
*Bewegen Sie den Diamanten und beobachten Sie das Fluoreszenzsignal, bis die Helligkeit maximiert ist, während Sie den Diamanten in X/Y/Z bewegen*


## Schritt 2: Elektronik

### 2.1: Elektronik anschließen

![](../IMAGES/odmr_setupreal.jpg)
*Elektronik‑Setup: Photodiode an ESP32S3 via I2C, Antenne an Steuerbox via SMA*

* Laserdiode mit eigenem Akku, Schalter an Rückseite verwenden
* Photodiode an I2C‑Port der ODMR-Platine anschließen
* Mikrowellenantenne an ODMR-Platine anschließen
* XY‑Stage‑Motoren verbinden (falls verfügbar)
* ESP32 per USB‑C an PC anschließen (nicht im Bild abgebildet)

### 2.2: ESP32‑Firmware flashen

1. Verbinden Sie den ESP32 auf der ODMR-Platine über das USB-C-Kabel mit Ihrem Computer.

2. Stellen Sie sicher, dass Ihr ESP32-Board über die neueste Firmware verfügt. Öffnen Sie den [openUC2-Webflasher](https://youseetoo.github.io/) in **Chrome** oder **Edge** auf einem Computer, wählen Sie die Kategorie **qBOX (ODMR)** und Ihr Board (**ODMR Xiao ESP32C3** oder **ODMR Xiao ESP32S3**, steht auf der kleinen Platine) und klicken Sie dann auf die Schaltfläche „Verbinden“.

  Den Quellcode finden Sie [hier](https://github.com/openUC2/TechnicalDocs-openUC2-QBox/tree/main/Production_Files/Software/ODMR_Server).

3. Im Browser werden Sie in einem Dialogfeld aufgefordert, den seriellen Port Ihres ESP32 auszuwählen. Der XIAO nutzt seinen eingebauten USB-Anschluss und erscheint daher als „USB JTAG/serial debug unit“ (Windows: „USB-Serielles Gerät (COMx)“, macOS: „cu.usbmodem…“) – ein Treiber ist nicht nötig. Sobald die Verbindung hergestellt ist, installieren Sie die neueste Firmware mit einem Klick auf „Installieren“. Die Firmware enthält die Steuer-App, das Board liefert sie also selbst aus.

4. Warten Sie, bis die Firmware erfolgreich geflasht wurde.

<div style={{position: 'relative', paddingBottom: '56.25%', height: 0, overflow: 'hidden'}}>
  <iframe
    style={{position: 'absolute', top: 0, left: 0, width: '100%', height: '100%'}}
    src="https://www.youtube.com/embed/rGLcOb0IWbg?si=rmYORgaFhbwyFtMG"
    title="YouTube video player"
    frameBorder="0"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
    allowFullScreen
  />
</div>

### 2.3: Steuer-App verbinden

Nach dem Flashen der Firmware ziehen Sie den Stecker des ESP ab und stecken ihn wieder ein. Auf allen unten genannten Wegen läuft dieselbe Steuer-App – gleiche Reiter, gleiche Messungen: *Anleitung* (16 animierte Schritte zum Aufbau und zur Justage, bei den Justageschritten mit Live-Signal), *Frequenz-Sweep*, *Live-Monitor*, *B-Field Monitor*, *Justage* und *Infos*. Vom Board geladen braucht sie kein Internet. Jedes Diagramm hat einen Knopf **↕ Auto**, der die y-Achse neu skaliert.

**A – USB am Computer (empfohlen):** Öffnen Sie https://youseetoo.github.io/odmr in Chrome oder Edge (oder nutzen Sie die unten eingebettete App), klicken Sie auf **Gerät verbinden** und wählen Sie den Port des ESP32 (115200 Baud). Sweeps lassen sich überlagern, als CSV oder PNG speichern und teilen.

**B – USB am iPad / iPhone (nur XIAO ESP32-S3):** Verbinden Sie das Board mit einem USB-C-Kabel. Es erscheint als kabelgebundenes Netzwerk; öffnen Sie http://192.168.7.1 in Safari. Das klappt auch an Computern, deren Browser kein Web Serial kann (Safari, Firefox). Das iPad behält seine eigene Internetverbindung.

**C – USB am Android-Smartphone oder -Tablet:** Installieren Sie die App **UC2 Control** ([APK herunterladen](https://github.com/youseetoo/UC2Control/releases/latest) und die Installation erlauben), verbinden Sie den ESP32 mit einem USB-C-(OTG-)Kabel, erlauben Sie den USB-Zugriff, wenn Android fragt, und öffnen Sie den Reiter **ODMR**. Er bietet dieselben Messungen (Sweep, Live, B-Feld, Justage mit Anleitung); Diagramme lassen sich mit zwei Fingern zoomen, ein Tipp zeigt den Messwert; CSV- und PNG-Dateien landen in `Download/UC2 ODMR/` und können direkt geteilt werden (E-Mail, Cloud, Messenger). Chrome auf Android unterstützt kein Web Serial, dort also die App verwenden.

**D – WLAN, beliebiges Gerät (ab Werk aus):** Der Funk des Boards ist bei Auslieferung ausgeschaltet.

:::warning
Das Gerät ist mit ausgeschaltetem Funk CE-konform. Mit eingeschaltetem WLAN gilt diese Konformitätsbewertung nicht mehr – Betrieb auf eigene Verantwortung.
:::

- Zum Einschalten einmal über A oder B verbinden, oben auf **📶 WLAN aus** klicken und bestätigen. Die Einstellung bleibt auch nach einem Neustart erhalten, bis Sie sie dort wieder ausschalten (serieller Befehl: `WIFI ON` / `WIFI OFF`).
- Mit dem Netzwerk `openUC2_ODMR_XXXXXX` verbinden (kein Passwort) und http://192.168.4.1 in einem beliebigen Browser öffnen.

#### Direkt hier ausprobieren

Board per USB anschließen und auf **Gerät verbinden** klicken (Chrome oder Edge am Computer):

<iframe
  src="https://youseetoo.github.io/odmr/"
  title="openUC2 ODMR control app"
  allow="serial"
  style={{width: '100%', height: '850px', border: '1px solid var(--uc2-line)'}}
/>


### 2.4: Test im Web‑Interface
1. Steuern Sie die verschiedenen Komponenten über die Webschnittstelle:

![](../IMAGES/odmr_web.png)

   - Überwachen Sie die Signalpegel der Fotodioden.
   - Testen Sie die Mikrowellenleistung (Frequenzdurchläufe).

Wenn Sie eine Erfassung starten, sollten Sie sehen, wie die Frequenz schrittweise die Minimal-/Maximalwerte durchläuft. Das Diagramm zeigt die Intensität des roten Lichts als Funktion der Frequenz. Die Minima zeigen Spin-Flips an.


![](../IMAGES/odmrwithoutmagnet.png)
*ODMR Electronik: Fluoreszentantwort mit Spin-Flips*


## Schritt 3: Optimieren Sie die ODMR-Einrichtung
Nachdem die Elektronik nun funktioniert, können Sie Ihre Einrichtung für ein maximales Fluoreszenzsignal und ein optimales Signal-Rausch-Verhältnis feinabstimmen, indem Sie Folgendes anpassen:
- Laserfokus auf den Diamanten
- Sammeleffizienz der Fluoreszenz
- Mikrowellenkopplung an die NV-Zentren

Stellen Sie sicher, dass der Laserstrahl auf die optische Achse des „konfokalen” Mikroskops ausgerichtet ist. Der Laser sollte auf die Diamantoberfläche fokussiert sein und einen kleinen, hellen Punkt erzeugen. **Verwenden Sie den im folgenden Video beschriebenen Smartphone-Trick.**


<div style={{position: 'relative', paddingBottom: '56.25%', height: 0, overflow: 'hidden'}}>
  <iframe
    style={{position: 'absolute', top: 0, left: 0, width: '100%', height: '100%'}}
    src="https://www.youtube.com/embed/8tJhlHfuvL0?si=ohXf12IAvCqg6zOh"
    title="YouTube video player"
    frameBorder="0"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
    allowFullScreen
  />
</div>


---
## Experiment 1: Grundlegende ODMR-Signalerfassung

### 1.1: Festlegen der Basis-Fluoreszenz

Schalten Sie den Laser ein und messen Sie das Basis-Fluoreszenzsignal der NV-Zentren ohne Mikrowellenanregung. Zeichnen Sie den Signalpegel und die Stabilität auf.

### 1.2: Anwenden von Mikrowellenstrahlung

Schalten Sie die Mikrowellenquelle ein und durchlaufen Sie Frequenzen um 2,87 GHz, während Sie die Fluoreszenzintensität überwachen.

### 1.3: ODMR-Dip beobachten

Achten Sie auf den charakteristischen Dip in der Fluoreszenz bei der Resonanzfrequenz. Dieser weist auf eine erfolgreiche Spinmanipulation der NV-Zentren hin.

---


## Experiment 2: Magnetfeldmessung

### 2.1: Nullfeldmessung

Zeichnen Sie das ODMR-Spektrum ohne den externen Magneten auf, um die Nullfeldaufspaltung zu ermitteln.

### 2.2: Anlegen eines externen Magnetfelds

Installieren Sie den Magnetwürfel in der Anordnung. Der Magnet erzeugt ein externes Magnetfeld, das die ODMR-Resonanzlinien aufspaltet.  

### 2.3: Analyse der Zeeman-Aufspaltung

Beobachten Sie etwaige Intensitätsänderungen, wenn Sie die Position des Magneten verändern. Dies demonstriert die Magnetfeldabhängigkeit der NV-Zentrum-Fluoreszenz.

 Je höher das b-Feld, desto besser ist die Aufspaltung sichtbar. Der folgende Screenshot zeigt das System ohne Magnet – es scheint jedoch bereits eine gewisse Aufspaltung zu geben. Dies kann auf die „schlechte” Qualität (d. h. Ausrichtung/Spannung im Inneren) des Diamanten zurückzuführen sein. Wir verstehen diesen Effekt noch nicht vollständig.

 Positionieren Sie den Magneten in verschiedenen Abständen zum Diamanten und zeichnen Sie auf, wie sich das ODMR-Spektrum verändert.

![](../IMAGES/odmrwithoutmagnet.png)
*Bild ohne Magnet*

Sobald Sie den Magneten einfügen, können Sie sehen, dass die beiden Niveaus weiter voneinander entfernt sind:

![](../IMAGES/odmrwithmagnet.png)
*Bild mit Magnet*


---


## Experiment 3: Fortgeschrittene ODMR-Techniken

### 3.1: Gepulste ODMR-Messungen (in Kürze als Coherent Control verfügbar)

### 3.2: Räumliche Kartierung (in Kürze verfügbar)

### 3.3: Temperaturabhängigkeit (in Kürze verfügbar)

---

**QuantumMiniLabs‑Projekt**
Ein Open‑Source‑Ökosystem für kostengünstige, modulare Quantenexperimente. Ziel: 100 Bildungsstandorte in Deutschland ausstatten.

![](../IMAGES/image16.png)
![](../IMAGES/image17.png)
![](../IMAGES/image18.png)

QuantumMiniLabs bieten die erste erschwingliche DIY‑Plattform für Experimente mit Quantensystemen der zweiten Generation. NV‑Diamanten ermöglichen stabile Experimente bei Raumtemperatur.
