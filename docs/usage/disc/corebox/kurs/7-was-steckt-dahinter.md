---
title: Was steckt dahinter?
sidebar_label: Was steckt dahinter?
sidebar_position: 7
description: Brennweite, Abbildung, Teleskop und Mikroskop mit Lichtstrahlen erklärt. Für alle, die es genau wissen wollen.
---

# Was steckt dahinter?

Du hast alles schon gesehen: das Fenster auf dem Papier, das Gesicht an der Wand, die Welt auf dem Kopf. Hier steht, warum das so ist. Die gelben Linien in den Bildern sind Lichtstrahlen.

## Brennweite

<div className="paar">

![Drei parallele Strahlen treffen sich hinter der Linse in einem Punkt](./img/v1_licht.webp)

![Drei parallele Strahlen laufen hinter der Linse auseinander](./img/v1_licht2.webp)

</div>

In [Versuch 1](./1-brennweite.md) kam das Licht von weit her. Solches Licht trifft fast parallel auf die Linse.

Eine **Sammellinse** (f = 50 mm oder f = 100 mm) knickt die Strahlen nach innen, und sie treffen sich in einem Punkt. Der Abstand dieses Punktes von der Linse ist die **Brennweite** *f*. Je kürzer sie ist, desto stärker knickt die Linse das Licht.

Eine **Zerstreuungslinse** (f = −50 mm) knickt die Strahlen nach außen, und sie treffen sich nie. Darum blieb das Papier leer. Das Minus vor der Zahl sagt genau das.

## Abbildung

![Vom oberen und unteren Punkt des Glases laufen Strahlen durch die Linse und treffen sich an der Wand](./img/v2_licht.webp)

Das ist der Projektor aus [Versuch 2](./2-projektor.md). Verfolge die gelben Strahlen: Sie starten oben auf dem Glas und kommen unten an der Wand an. Bei den orangen ist es umgekehrt. Darum steht das Bild auf dem Kopf.

Wo das Bild scharf wird, kannst du ausrechnen. *g* ist der Abstand vom Glas zur Linse, *b* der Abstand von der Linse zur Wand:

$$
\frac{1}{f} = \frac{1}{g} + \frac{1}{b}
$$

Im Projektor ist f = 50 mm und g = 55,5 mm. Daraus folgt b = 505 mm, also gut ein halber Meter. Die Vergrößerung ist b geteilt durch g:

$$
\frac{b}{g} = \frac{505}{55{,}5} \approx 9
$$

Rückst du das Glas näher an die Linse, rutscht das Bild immer weiter weg. Ist der Abstand kleiner als die Brennweite, gibt es gar kein Bild an der Wand mehr. Dann ist die Linse eine **Lupe**, wie ganz am Anfang auf der Buchseite.

## Teleskope

<div className="paar">

![Galilei: Die Strahlen kommen parallel an und verlassen das Teleskop enger zusammen](./img/v3_licht.webp)

![Kepler: Die Strahlen kreuzen sich zwischen den Linsen](./img/v3_licht2.webp)

</div>

In beiden Teleskopen aus [Versuch 3](./3-teleskop.md) bündelt die erste Linse das Licht, und die zweite macht es wieder parallel. So kann dein Auge entspannt hineinschauen.

Bei Galilei fängt die zweite Linse die Strahlen ab, bevor sie sich kreuzen, und das Bild bleibt aufrecht. Die Linsen stehen 100 − 50 = 50 mm auseinander. Bei Kepler kreuzen sich die Strahlen zwischen den Linsen, und das Bild steht auf dem Kopf. Hier ist der Abstand 100 + 50 = 150 mm.

Die Vergrößerung ist die Brennweite vorne geteilt durch die Brennweite am Auge. In beiden Fällen ist das 100 : 50, also 2-mal. Jetzt siehst du auch, warum das umgedrehte Teleskop alles kleiner macht: 50 : 100 ist ein halb.

## Mikroskop

![Von einem Punkt der Probe laufen Strahlen durch beide Linsen zum Zwischenbild und durch das Okular ins Auge](./img/v4_licht.webp)

Im Mikroskop liegt die Probe etwas weiter von der ersten Linse entfernt als deren Brennweite. So entsteht ein vergrößertes Zwischenbild, und das Okular ist eine starke Lupe, mit der du es anschaust. Die beiden Vergrößerungen werden malgenommen. Für deine Aufbauten aus [Versuch 4](./4-mikroskop.md) und [Versuch 5](./5-handy-mikroskop.md) ergibt das:

| Mikroskop | Zwischenbild | Okular | zusammen |
|---|---|---|---|
| Versuch 4, umgedrehtes Teleskop | 2× | 10× | **20×** |
| Versuch 4 mit Objektiv | etwa 5× | 10× | **etwa 50×** |
| Versuch 5, Blick mit dem Auge | etwa 6× | 10× | **etwa 60×** |

Auf dem Objektiv steht **4/0.10**. Die 4 ist die Vergrößerung in einem Mikroskop mit genormter Länge. Unseres ist etwas länger, deshalb wird es mehr als 4-mal.

![Mit dem Objektiv: Die Strahlen laufen von der Probe durch das Objektiv bis zum Okular](./img/v4b_licht.webp)
*Mit dem Objektiv braucht es nur noch eine Linsengruppe vor dem Okular.*

### Warum nicht 1000-mal?

Die zweite Zahl auf dem Objektiv ist wichtiger als die erste. 0.10 sagt, wie viel Licht das Objektiv von der Seite einfängt. Das entscheidet, wie feine Dinge du trennen kannst. Ernst Abbe hat das 1873 in Jena herausgefunden. Als Formel sieht es so aus:

$$
d = \frac{\lambda}{2 \cdot NA} = \frac{0{,}00055\ \text{mm}}{2 \cdot 0{,}10} \approx 0{,}003\ \text{mm}
$$

*λ* ist die Wellenlänge von grünem Licht, *NA* die Zahl auf dem Objektiv. Zwei Punkte, die enger beieinander liegen als 0,003 mm, verschmelzen zu einem. Eine Zelle siehst du damit gut. Ein Bakterium (0,001 mm) siehst du nicht, egal wie weit du mit dem Handy hineinzoomst. Forschungsmikroskope haben Objektive mit 1.4. Damit schafft man 0,0002 mm.

Mit mehr Formeln geht es auf Englisch weiter: [Light rays and lenses](../explanation/light-rays-and-lenses.md), [How images form](../explanation/how-images-form.md), [How telescopes work](../explanation/how-telescopes-work.md) und [How a microscope works](../explanation/how-a-microscope-works.md). Wer Abbe war, erfährst du in [Vier aus Jena](./8-vier-aus-jena.md).
