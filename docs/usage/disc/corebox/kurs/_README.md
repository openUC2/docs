# CoreBox-Kurs bearbeiten

Diese Datei ist nur für das Team. Sie erscheint nicht auf der Webseite.

**Die Markdown-Seiten in diesem Ordner sind die einzige Quelle.** Die Webseite und die PDF-Hefte entstehen beide daraus.

## Text ändern

1. Seite öffnen, zum Beispiel `1-brennweite.md`, und den Text ändern. Das geht auch direkt auf GitHub.
2. Webseite ansehen: `npm start`, dann <http://localhost:3000/usage/disc/corebox/kurs/>.
3. Hefte neu drucken:

   ```sh
   uv run tools/kurs_hefte.py        # alle
   uv run tools/kurs_hefte.py 1 5    # nur Heft 1 und 5, L = Lehrkräfte
   ```

   Das braucht [uv](https://docs.astral.sh/uv/), Microsoft Edge oder Chrome und einmal `npm install`. Die PDFs landen in `hefte/`.

Bitte immer beides zusammen einchecken: die Seite und ihr Heft.

## So ist eine Versuchsseite aufgebaut

Erst das Phänomen, dann der Begriff, die Theorie nur verlinkt:

1. Titel, Bild, zwei Sätze, die neugierig machen, Eckdaten. *Daraus wird im Heft die Titelseite.*
2. **Das brauchst du**
3. **Probier es aus** oder **Bauen**: pro Schritt ein Bild und höchstens drei kurze Sätze.
4. **Was siehst du?** mit einer zugeklappten **Auflösung**. *Im Heft stehen unter den Fragen Schreiblinien, die Lösung steht auf dem Kopf.*
5. **So heißt das**: ein Begriff.
6. **Probier weiter**, **Es klappt nicht?**, **Weiter**

Formeln und Strahlengänge stehen nur in `7-was-steckt-dahinter.md`.

## Die Blöcke

Alles ist normales Markdown. Ein `<div>` mit einer Klasse macht aus einer Liste Karten. Die Leerzeilen nach `<div …>` und vor `</div>` müssen bleiben.

| Klasse | Macht daraus | Inhalt |
|---|---|---|
| `teile` | Teileliste | Liste: Bild, **Anzahl ×**, Name |
| `schritte` | nummerierte Bauschritte | nummerierte Liste: Bild, Leerzeile, Text (eingerückt) |
| `umbau` | vorher → nachher | Liste: zwei Bilder, Leerzeile, Text (eingerückt) |
| `karten` | Karten mit Link | Liste: Bild mit Link, Leerzeile, Text (eingerückt) |
| `paar` | zwei Dinge nebeneinander | zwei Absätze |
| `gross` | ein großes Bild | ein Bild |
| `eckdaten` (an einem `<p>`) | Zeit, Gruppe, Umbau | Text mit ` · ` getrennt |

Beispiel:

```md
<div className="schritte">

1. ![Was auf dem Bild zu sehen ist](./img/v1_2.webp)

   Steck drei Platten zusammen.

</div>
```

Außerdem:

- `---` in einer Seite beginnt im Heft eine neue Seite.
- Eine Tabellenzelle mit `&nbsp;` wird im Heft zu einem Feld zum Ausfüllen.
- Eine Frage, die mit „Zeichne“ beginnt, bekommt im Heft einen Kreis zum Zeichnen.

Die Gestaltung steht in `src/css/kurs.css` (Webseite) und oben in `tools/kurs_hefte.py` (Hefte). Farben und Schrift folgen den Brand Guidelines. Objectivity (freie Lizenz, `static/fonts/objectivity`) ersetzt dort Stolzl.

## Bilder

Die Aufbau-Bilder kommen aus dem CAD, nicht aus der Hand. Die Skripte liegen im Repo `openUC2-CAD-new` unter `_generators/coreboxkurs`, dort steht auch, wie man ein Bild ändert. Im selben Ordner liegen unter `bilder_frei/` alle Bilder als PNG ohne Hintergrund, etwa für Folien.

| Name | Was |
|---|---|
| `t_…` | Teile für die Teilelisten |
| `v1_…` bis `v5_…` | Versuche: `_titel`, Schritte `_1`, `_2` …, `_licht` (mit Strahlen), `_sehen` (was man sieht) |
| `v4b_…` | Versuch 4 mit dem echten Objektiv |
| `p_…_vor`, `p_…_nach` | Würfel umbauen: vorher und nachher |
| `k_…` | Comic |
| `c_…`, `zellen`, `stengel`, `foto_…`, `haeckel` | Challenge, Fotos, Tafel 85 von Haeckel (gemeinfrei) |
