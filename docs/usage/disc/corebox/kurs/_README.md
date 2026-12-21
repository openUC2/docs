# CoreBox-Kurs bearbeiten

Diese Datei ist nur für das Team. Sie erscheint nicht auf der Webseite.

**Die Markdown-Seiten in diesem Ordner sind die einzige Quelle.** Die Webseite und die PDF-Hefte entstehen beide daraus.

**Der Kurs ist zweisprachig.** Deutsch liegt hier in `kurs/`, Englisch in `course/`, Seite für Seite gleich aufgebaut. Wer eine Seite ändert, ändert bitte auch ihr Gegenstück. Die Bilder liegen nur hier in `kurs/img`, beide Sprachen benutzen sie.

## Text ändern

1. Seite öffnen, zum Beispiel `1-brennweite.md`, und den Text ändern. Das geht auch direkt auf GitHub.
2. Webseite ansehen: `npm start`, dann <http://localhost:3000/usage/disc/corebox/kurs/>.
3. Hefte neu drucken:

   ```sh
   uv run tools/kurs_hefte.py           # alle, deutsch und englisch
   uv run tools/kurs_hefte.py de 1 5    # nur die deutschen Hefte 1 und 5 (en = Englisch, L = Lehrkräfte)
   ```

   Das braucht [uv](https://docs.astral.sh/uv/), Microsoft Edge oder Chrome und einmal `npm install`. Die PDFs landen in `kurs/hefte/` und `course/booklets/`.

Bitte immer alles zusammen einchecken: die Seite, ihr Gegenstück und die Hefte.

Das Skript sucht einige Wörter in den Seiten, zum Beispiel „Auflösung“ und „Quellen“, auf Englisch „Solution“ und „Sources“. Sie stehen oben im Skript unter `LANG`.

## So ist eine Versuchsseite aufgebaut

Erst das Phänomen, dann der Begriff, die Theorie nur verlinkt:

1. Titel, Bild, zwei Sätze, die neugierig machen, dann Dauer und Gruppengröße in einem Satz. *Daraus wird im Heft die Titelseite.*
2. **Das brauchst du**
3. **Probier es aus**: pro Schritt ein Bild und höchstens drei kurze Sätze. Darunter die Fragen als Absatz und eine zugeklappte **Auflösung**. *Im Heft stehen davor Schreiblinien, und die Lösung steht auf dem Kopf.*
4. **So heißt das**: ein Begriff, danach etwas zum Weiterprobieren.
5. **Wenn es nicht klappt**: die häufigsten Fehler in ganzen Sätzen, am Ende der Link zum nächsten Versuch.

Wie wir schreiben, steht in [Style of these docs](../../../../dev/design/docs-style.md): ganze Sätze, wenige Listen, Tabellen nur zum Vergleichen.

Formeln und Strahlengänge stehen nur in `7-was-steckt-dahinter.md`.

## Die Blöcke

Alles ist normales Markdown. Ein `<div>` mit einer Klasse gestaltet die Liste darin. Die Leerzeilen nach `<div …>` und vor `</div>` müssen bleiben.

| Klasse | Macht daraus | Inhalt |
|---|---|---|
| `teile` | Teileliste | Liste: Bild, **Anzahl ×**, Name |
| `schritte` | nummerierte Bauschritte | nummerierte Liste: Bild, Leerzeile, Text (eingerückt) |
| `umbau` | vorher → nachher | Liste: zwei Bilder, Leerzeile, Text (eingerückt) |
| `karten` | Übersicht mit Bild und Link | Liste: Bild mit Link, Leerzeile, Text (eingerückt) |
| `paar` | zwei Dinge nebeneinander | zwei Absätze |
| `gross` | ein großes Bild | ein Bild |

Beispiel:

```md
<div className="schritte">

1. ![Was auf dem Bild zu sehen ist](./img/v1_2.webp)

   Steck drei Platten zusammen.

</div>
```

Außerdem:

- Eine Tabellenzelle mit `&nbsp;` wird im Heft zu einem Feld zum Ausfüllen.

Die Gestaltung steht in `src/css/openuc2.css` (Webseite) und oben in `tools/kurs_hefte.py` (Hefte). Farben und Schrift folgen den Brand Guidelines. Objectivity (freie Lizenz, `static/fonts/objectivity`) ersetzt dort Stolzl.

## Bilder

Die Aufbau-Bilder kommen aus dem CAD, nicht aus der Hand. Die Skripte liegen im Repo `openUC2-CAD-new` unter `_generators/coreboxkurs`, dort steht auch, wie man ein Bild ändert. Im selben Ordner liegen unter `bilder_frei/` alle Bilder als PNG ohne Hintergrund, etwa für Folien.

| Name | Was |
|---|---|
| `t_…` | Teile für die Teilelisten |
| `v1_…` bis `v5_…` | Versuche: `_titel`, Schritte `_1`, `_2` …, `_licht` (mit Strahlen), `_sehen` (was man sieht) |
| `v4b_…` | Versuch 4 mit dem echten Objektiv |
| `p_…_vor`, `p_…_nach` | Würfel umbauen: vorher und nachher |
| `k_…` | Comic, gezeichnet von Jessica Flessa. `k_lampe` enthält Wörter, für Englisch gibt es `k_lampe_en` |
| `c_…`, `zellen`, `stengel`, `foto_…`, `haeckel` | Challenge, Fotos, Tafel 85 von Haeckel (gemeinfrei) |
