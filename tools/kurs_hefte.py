# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown-it-py", "mdit-py-plugins", "beautifulsoup4", "pillow", "pypdf"]
# ///
"""Print the CoreBox course pages as small A4 booklets (PDF).

    uv run tools/kurs_hefte.py            all booklets, German and English
    uv run tools/kurs_hefte.py en 1 5     only the English booklets 1 and 5 (de = German, L = teachers)

The Markdown pages in docs/usage/disc/corebox/kurs (German) and .../course (English) are the only source:
change a page, run this again.
Needs Microsoft Edge (or Chrome) and the katex package of this repo (npm install).
Layout after docs/dev/design/brand-guidelines: blue leads, green is the accent, Objectivity instead of Stolzl.
"""
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from mdit_py_plugins.tasklists import tasklists_plugin
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
COREBOX = ROOT / "docs/usage/disc/corebox"
IMG = COREBOX / "kurs/img"                                          # one set of pictures for both languages
ONLINE = "https://docs.openuc2.com/usage/disc/corebox/"
LOGO = ROOT / "docs/dev/design/brand-guidelines/images/logo-primary.png"
FONTS = ROOT / "static/fonts/objectivity"
BROWSER = next((p for p in map(Path, (
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe", "/usr/bin/microsoft-edge", "/usr/bin/google-chrome", "/usr/bin/chromium",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")) if p.exists()), None)

# Pages of a booklet. Without title/image/hook the cover is made from everything above the first "##" of the page.
# fill = what goes on the last page if the number of pages is odd: a circle to draw in, or lines.
# If the last page is there anyway but half empty, it gets lines for notes.
DE = {
    "0": dict(pdf="CoreBox_Heft_0_Los_gehts", md=["0-warum-mikroskope.md", "0-wuerfel.md"], title="Los geht’s", image="zellen.webp", full=True,
              hook="Was man mit Mikroskopen sieht. Und wie die Würfel funktionieren.", fill="notes"),
    "1": dict(pdf="CoreBox_Heft_1_Brennweite", md=["1-brennweite.md"], fill="notes"),
    "2": dict(pdf="CoreBox_Heft_2_Projektor", md=["2-projektor.md"], fill="notes"),
    "3": dict(pdf="CoreBox_Heft_3_Teleskop", md=["3-teleskop.md"], fill="notes"),
    "4": dict(pdf="CoreBox_Heft_4_Mikroskop", md=["4-mikroskop.md"], fill="draw"),
    "5": dict(pdf="CoreBox_Heft_5_Handy-Mikroskop", md=["5-handy-mikroskop.md"], fill="draw"),
    "6": dict(pdf="CoreBox_Heft_6_Challenge", md=["6-challenge.md"], image="c_proben.webp", fill="draw"),
    "7": dict(pdf="CoreBox_Heft_7_Hintergrund", md=["7-was-steckt-dahinter.md", "8-vier-aus-jena.md"], title="Was steckt dahinter?", image="v3_licht2.webp",
              hook="Lichtstrahlen, Brennweiten und vier Leute aus Jena. Für alle, die es genau wissen wollen.", fill="notes"),
    "L": dict(pdf="CoreBox_Lehrkraefte", md=["9-lehrkraefte.md"], title="Für Lehrkräfte", image="v4b_titel.webp",
              hook="Ablauf, Zeiten, Vorbereitung, typische Fehler, Sicherheit und Bezug zum Lehrplan.", fill="notes"),
}
EN = {
    "0": dict(pdf="CoreBox_Booklet_0_Lets_go", md=["0-why-microscopes.md", "0-cubes.md"], title="Let’s go", image="zellen.webp", full=True,
              hook="What you can see with microscopes. And how the cubes work.", fill="notes"),
    "1": dict(pdf="CoreBox_Booklet_1_Focal_length", md=["1-focal-length.md"], fill="notes"),
    "2": dict(pdf="CoreBox_Booklet_2_Projector", md=["2-projector.md"], fill="notes"),
    "3": dict(pdf="CoreBox_Booklet_3_Telescope", md=["3-telescope.md"], fill="notes"),
    "4": dict(pdf="CoreBox_Booklet_4_Microscope", md=["4-microscope.md"], fill="draw"),
    "5": dict(pdf="CoreBox_Booklet_5_Phone_microscope", md=["5-phone-microscope.md"], fill="draw"),
    "6": dict(pdf="CoreBox_Booklet_6_Challenge", md=["6-challenge.md"], image="c_proben.webp", fill="draw"),
    "7": dict(pdf="CoreBox_Booklet_7_Background", md=["7-what-is-behind-it.md", "8-four-from-jena.md"], title="What is behind it?", image="v3_licht2.webp",
              hook="Light rays, focal lengths and four people from Jena. For everyone who wants to know exactly.", fill="notes"),
    "L": dict(pdf="CoreBox_Teachers", md=["9-teachers.md"], title="For teachers", image="v4b_titel.webp",
              hook="Structure, times, preparation, typical mistakes, safety and links to the curriculum.", fill="notes"),
}
# The words the script looks for in the pages (next, solution, sources, see, draw, experiment, forum) and the ones it writes itself.
LANG = {
    "de": dict(lang="de", kurs=COREBOX / "kurs", out="hefte", hefte=DE, series="CoreBox-Kurs", booklet="Heft", teachers="Heft für Lehrkräfte",
               next="Weiter:", solution="Auflösung", sources="Quellen", see="Was siehst du", draw="Zeichne", experiment="Versuch", forum="openUC2-Forum",
               draw_title="Zeichne, was du siehst", draw_rows=("Was ist es?", "Wie oft vergrößert?"), notes="Deine Notizen", notes_teachers="Ihre Notizen"),
    "en": dict(lang="en", kurs=COREBOX / "course", out="booklets", hefte=EN, series="CoreBox course", booklet="Booklet", teachers="Booklet for teachers",
               next="Next:", solution="Solution", sources="Sources", see="What do you see", draw="Draw", experiment="Experiment", forum="openUC2 forum",
               draw_title="Draw what you see", draw_rows=("What is it?", "How many times larger?"), notes="Your notes", notes_teachers="Your notes"),
}
W = LANG["de"]                                                      # the language being printed
HEFT_OF = {md: nr for hefte in (DE, EN) for nr, h in hefte.items() for md in h["md"]}

CSS = """
@font-face{font-family:Objectivity;font-weight:300;src:url('FONTS/Objectivity-Light.woff2')}
@font-face{font-family:Objectivity;font-weight:400;src:url('FONTS/Objectivity-Regular.woff2')}
@font-face{font-family:Objectivity;font-weight:500 700;src:url('FONTS/Objectivity-Medium.woff2')}
:root{--blau:#023773;--gruen:#85b918;--grau:#faf9f9;--linie:#d5dde6;--text:#1c2733}
@page{size:A4;margin:13mm 15mm 17mm;
  @bottom-left{width:75mm;content:"FOOTER";font:400 8.5pt Objectivity;color:#023773;vertical-align:top;padding-top:5mm}
  @bottom-center{width:30mm;content:"docs.openuc2.com";font:300 8.5pt Objectivity;color:#5b6b7c;vertical-align:top;padding-top:5mm}
  @bottom-right{width:75mm;content:counter(page);font:400 10pt Objectivity;color:#023773;vertical-align:top;padding-top:5mm}}
@page titel{margin:0;@bottom-left{content:none}@bottom-center{content:none}@bottom-right{content:none}}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{margin:0}
body{font:400 11.2pt/1.55 Objectivity,sans-serif;color:var(--text);hyphens:manual}
strong,b,th{font-weight:500}
a{color:inherit;text-decoration:none}
h1,h2,h3{font-weight:400;color:var(--blau);line-height:1.2;break-after:avoid;text-wrap:balance}
h1{font-size:26pt;margin:0 0 6mm}
h2{font-size:18pt;margin:7.5mm 0 3mm}
h3{font-size:13.5pt;margin:6mm 0 2mm}
p{margin:0 0 3mm;orphans:3;widows:3}
ul,ol{margin:0 0 3.5mm;padding-left:5.5mm}
li{margin:0 0 1.6mm}
img{display:block;max-width:100%;height:auto}
main>h2:first-child,main>h1:first-child,main>.block:first-child>h2{margin-top:0}
.neu{break-before:page;margin-top:0}
.bleib{break-after:avoid}
.block{break-inside:avoid}

/* cover: white with the picture above, brand blue below */
.titel{page:titel;width:210mm;height:296.8mm;display:flex;flex-direction:column;overflow:hidden;break-after:page}
.titel header{display:flex;justify-content:space-between;align-items:center;padding:13mm 15mm 0}
.titel .logo{height:15mm;width:auto}
.titel .reihe{font-weight:300;font-size:11.5pt;letter-spacing:.16em;text-transform:uppercase;color:var(--blau)}
.titel .bild{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:6mm 12mm}
.titel .bild img{max-width:100%;max-height:100%;object-fit:contain}
.titel .bild.voll{padding:13mm 0 0}
.titel .bild.voll img{width:100%;height:100%;object-fit:cover}
.titel .blau{background:var(--blau);color:#fff;padding:14mm 15mm 15mm;display:grid;grid-template-columns:auto 1fr;column-gap:11mm;align-items:start;min-height:108mm}
.titel .nr{font-weight:300;font-size:118pt;line-height:.82;color:var(--gruen);padding-top:2mm}
.titel h1{color:#fff;font-size:32pt;line-height:1.14;margin:0 0 5mm}
.titel .hook{font-size:13.5pt;line-height:1.5}
.titel .hook p{margin:0 0 3mm}
.titel .eckdaten{margin:6mm 0 0;padding:0;border:0;font-size:10.5pt;font-weight:400;color:#fff}
.titel .eckdaten b{display:inline-block;font-weight:400;border:.35mm solid var(--gruen);border-radius:4mm;padding:.9mm 3.2mm .6mm;margin:0 1.6mm 1.8mm 0}

/* steps */
.schritte>ol{list-style:none;margin:0 0 5mm;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:4.4mm 5mm}
.schritte li{position:relative;margin:0;border:.3mm solid var(--linie);border-radius:3mm;overflow:hidden;break-inside:avoid}
.schritte li::before{content:counter(list-item);position:absolute;top:2.4mm;left:2.4mm;width:9mm;height:9mm;border-radius:50%;background:var(--blau);color:#fff;font-size:13pt;font-weight:500;line-height:9.5mm;text-align:center}
.schritte li p{margin:0;padding:0 4mm 2.8mm;font-size:10.6pt;line-height:1.44}
.schritte li p:first-child{padding:0}
.schritte li img{width:100%}
.schritte li img[src*='/k_']{padding:3mm 3mm 1.5mm 11mm}
.schritte>ol:has(>li:nth-child(3):last-child){grid-template-columns:repeat(3,1fr);gap:4mm}
.schritte>ol:has(>li:nth-child(3):last-child) li p:not(:first-child){padding:0 3mm 3mm;font-size:10pt}
.schritte>ol:has(>li:nth-child(3):last-child) li::before{top:1.8mm;left:1.8mm;width:7mm;height:7mm;font-size:10.5pt;line-height:7.4mm}
.schritte>ol:has(>li:nth-child(3):last-child) li img:not([src*='/k_']){padding-top:7mm}
.schritte>ol:has(>li:nth-child(3):last-child) li img[src*='/k_']{padding-left:9mm}

/* parts */
.teile>ul{list-style:none;margin:0 0 4mm;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:3mm}
.teile li{margin:0;border:.3mm solid var(--linie);border-radius:3mm;padding:1.5mm 1.5mm 2.4mm;text-align:center;font-size:9.4pt;line-height:1.35;break-inside:avoid}
.teile li img{width:27mm;margin:0 auto .5mm}
.teile li strong{color:var(--blau)}

/* before and after */
.umbau>ul{list-style:none;margin:0 0 5mm;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:5mm}
.umbau li{margin:0;border:.3mm solid var(--linie);border-radius:3mm;overflow:hidden;break-inside:avoid}
.umbau li p{margin:0;padding:0 4mm 3.6mm;font-size:10.6pt;line-height:1.48}
.umbau li p:first-child{padding:0;display:grid;grid-template-columns:1fr 8mm 1fr;align-items:center}
.umbau li p:first-child::before{content:'';order:1;width:6mm;height:6mm;margin:auto;background:var(--blau);clip-path:polygon(0 38%,55% 38%,55% 8%,100% 50%,55% 92%,55% 62%,0 62%)}
.umbau li p:first-child img:last-child{order:2}

.paar{display:grid;grid-template-columns:1fr 1fr;gap:5mm;align-items:center;margin:0 0 4mm;break-inside:avoid}
.paar>p,.paar>ul{margin:0}
.paar img,.gross img{width:100%;border-radius:3mm}
.gross{margin:0 0 3mm;break-inside:avoid}
.gross img{height:112mm;object-fit:cover}
.gross img[src*='haeckel']{width:auto;height:128mm;margin:auto}
.paar img[src*='k_hund']{width:52mm;margin:auto}
main>p>img{margin:0 auto 2mm;max-height:72mm;width:auto}
main>p>img[src*='v4b_titel']{max-height:56mm}

table{width:100%;border-collapse:collapse;margin:0 0 5mm;font-size:10pt;line-height:1.42}
th{text-align:left;color:var(--blau);border-bottom:.5mm solid var(--blau);vertical-align:bottom}
th,td{padding:2mm 3mm 1.8mm 0}
td{border-bottom:.25mm solid var(--linie);vertical-align:top}
tr{break-inside:avoid}
tr.leer td{height:13mm}
table.leer{table-layout:fixed}
.kasten{border-radius:3mm;padding:4mm 5mm 3.4mm;margin:4mm 0 5mm;background:var(--grau);border:.3mm solid var(--linie);break-inside:avoid}
.kasten p:last-child,.kasten ul:last-child{margin-bottom:0}
.kasten.danger{background:var(--blau);border:0;color:#fff}
.kasten .kopf{font-size:12.5pt;font-weight:500;margin-bottom:1mm}
.eckdaten{border-left:1.4mm solid var(--gruen);padding:.6mm 0 .3mm 3.5mm;font-weight:500;color:var(--blau)}

/* lines to write on, solution upside down */
.kreis{width:74mm;height:74mm;border:.4mm solid var(--blau);border-radius:50%;margin:2mm auto 0}
.zeile{display:block;height:8.5mm;border-bottom:.25mm dotted #8a99a8}
.frage{margin-bottom:5mm;break-inside:avoid}
.loesung{transform:rotate(180deg);background:#fff;border:.3mm solid var(--linie);border-radius:3mm;padding:4mm 5mm 2.5mm;margin:5mm 0;font-size:9.8pt;line-height:1.45;break-inside:avoid}
.loesung h3{margin:0 0 1.5mm;font-size:12pt}
.loesung .paar{grid-template-columns:54mm 34mm;margin-bottom:2mm}
.loesung>p>img{max-height:34mm;width:auto}
.mehr{background:var(--grau);border:.3mm solid var(--linie);border-radius:3mm;padding:4mm 5mm 2mm;margin:4mm 0;break-inside:avoid}
.mehr h3{margin:0 0 1.5mm}
.quellen{font-size:8.6pt;line-height:1.45;color:#46566a;margin-top:6mm;break-inside:avoid}
.quellen h3{font-size:10pt;margin:0 0 1mm}
.quellen .url{overflow-wrap:anywhere}
.weiter{margin-top:7mm;padding-top:3mm;border-top:.5mm solid var(--gruen);color:var(--blau);break-inside:avoid}
.haken{list-style:none;padding-left:0}
.haken li{padding-left:8mm;position:relative}
.haken li::before{content:'';position:absolute;left:0;top:.6mm;width:4.2mm;height:4.2mm;border:.4mm solid var(--blau);border-radius:.8mm}
.haken input{display:none}
.katex{font-size:1.12em}
.katex-display{margin:3mm 0 4mm;break-inside:avoid}

/* last page to fill in */
.zeichnen .kreis{width:165mm;height:165mm;border:.5mm solid var(--blau);border-radius:50%;margin:4mm auto 8mm}
.zeichnen .feld{display:grid;grid-template-columns:auto 1fr;gap:3mm;margin:0 0 1mm;color:var(--blau)}
"""


def mathml(formulas):
    """LaTeX -> HTML with the KaTeX version of the docs site."""
    if not formulas:
        return []
    js = ("const k=require('katex');const f=JSON.parse(require('fs').readFileSync(0,'utf8'));"
          "process.stdout.write(JSON.stringify(f.map(([t,d])=>k.renderToString(t,{displayMode:d}))))")
    r = subprocess.run(["node", "-e", js], cwd=ROOT, input=json.dumps(formulas), capture_output=True, text=True, encoding="utf8", check=True)
    return json.loads(r.stdout)


def page_html(name):
    """One course page as a BeautifulSoup tree, without the things that only make sense on the web."""
    s = (W["kurs"] / name).read_text(encoding="utf8")
    s = re.sub(r"\A---\n.*?\n---\n", "", s, flags=re.S).replace("className=", "class=")
    s = re.sub(r"^:::(\w+)(?: +|\[)?([^\]\n]*)\]?\n(.*?)^:::[ ]*$",
               lambda m: f'<div class="kasten {m[1]}">\n\n<p class="kopf">{html.escape(m[2])}</p>\n\n{m[3]}\n</div>\n', s, flags=re.S | re.M)
    formulas = []
    def keep(tex, display):
        formulas.append([tex.strip(), display])
        return f"@@F{len(formulas) - 1}@@"
    s = re.sub(r"\$\$(.+?)\$\$", lambda m: keep(m[1], True), s, flags=re.S)
    s = re.sub(r"(?<![\\$])\$([^$\n]+)\$", lambda m: keep(m[1], False), s)
    out = MarkdownIt("commonmark", {"html": True, "typographer": False}).enable("table").use(tasklists_plugin).render(s)
    for i, f in enumerate(mathml(formulas)):
        out = out.replace(f"@@F{i}@@", f)
    return BeautifulSoup(out, "html.parser")


def for_print(doc, tmp):
    """Links, pictures, solutions, writing space."""
    new = doc.new_tag
    for d in doc.find_all("details"):
        head = d.find("summary"); text = head.get_text(strip=True); head.extract()
        d.name = "div"; d.attrs = {"class": {W["solution"]: "loesung", W["sources"]: "quellen"}.get(text, "mehr")}
        h = new("h3"); h.string = text; d.insert(0, h)
    for a in doc.find_all("a"):
        href = a["href"]; page = href.split("#")[0].removeprefix("./")
        para = a.find_parent(["p", "li", "td"]); nxt = para is not None and para.get_text().startswith(W["next"])
        if href.startswith("http"):
            if a.find_parent(class_="quellen") or a.get_text() == W["forum"]:
                u = new("span", attrs={"class": "url"}); u.string = f" ({href.split('://')[1].rstrip('/')})"; a.insert_after(u)
        elif page in HEFT_OF:
            nr = HEFT_OF[page]; label = W["teachers"] if nr == "L" else f"{W['booklet']} {nr}"
            if nxt:
                prev = a.find_previous_sibling("a"); same = prev is not None and HEFT_OF.get(prev.get("data-md")) == nr
                a.string = ("" if same else label + ": ") + re.sub(rf"^{W['experiment']} \d · ", "", a.get_text()); a["data-md"] = page; a["href"] = "#"
                continue
            elif not a.find_parent("td") and not a.find_parent("em") and nr not in doc.heft:
                a.insert_after(f" ({label})")
            a.unwrap()
        elif href.startswith("../"):
            a["href"] = ONLINE + href.removeprefix("../").removesuffix(".md")
        else:
            a.unwrap()
    for p in doc.find_all("p"):
        if p.get_text().startswith(W["next"]):
            p["class"] = "weiter"
            if {HEFT_OF[a["data-md"]] for a in p.find_all("a")} <= doc.heft:
                p.extract()                                         # the next page is in the same booklet
            for a in p.find_all("a"):
                a.unwrap()
    for t in doc.find_all(string=re.compile(r"\d (mm|cm|min|×)")):         # keep number and unit on one line
        t.replace_with(re.sub(r"(\d) (mm|cm|min|×)", "\\1\xa0\\2", re.sub(r"f = (−?\d)", "f\xa0=\xa0\\1", t)))
    for i in doc.find_all("img"):
        i["src"] = picture(i["src"], tmp)
    for u in doc.find_all(class_="contains-task-list"):
        u["class"] = "haken"
    for tr in doc.find_all("tr"):                                   # empty cells = room to write
        if any(c.get_text() == "\xa0" for c in tr.find_all("td")):
            tr["class"] = "leer"; tr.find_parent("table")["class"] = "leer"
    for h in doc.find_all("h2"):
        if h.get_text().startswith(W["see"]):
            for el in h.find_next_siblings():
                if el.name in ("h2", "hr"):
                    break
                if el.name == "ul":
                    for li in el.find_all("li", recursive=False):
                        li["class"] = "frage"
                        if li.get_text().startswith(W["draw"]):
                            li.append(new("div", attrs={"class": "kreis"}))
                        for _ in range(0 if li.find(class_="kreis") else 2):
                            li.append(new("span", attrs={"class": "zeile"}))
    for el in doc.find_all(class_=["schritte", "umbau", "teile", "paar", "gross"]) + [i.parent for i in doc.find_all("img") if i.parent.parent is doc]:
        b = el.find_previous_sibling()
        while b is not None and b.name in ("p", "h2", "h3") and not b.find("img"):   # the text above stays with the pictures
            b["class"] = [*(b.get("class") or []), "bleib"]; b = b.find_previous_sibling() if b.name == "p" else None
    for h in doc.find_all("h2"):                                    # short sections are not torn apart
        sec = [h]
        for el in h.find_next_siblings():
            if el.name in ("h2", "hr") or "weiter" in (el.get("class") or []) or "quellen" in (el.get("class") or []):
                break
            sec.append(el)
        if sum(len(e.get_text()) for e in sec) < 900 and not any(e.find(class_="frage") or e.find("img") or "schritte" in (e.get("class") or []) or "umbau" in (e.get("class") or []) for e in sec):
            box = new("section", attrs={"class": "block"}); h.insert_before(box)
            for e in sec:
                box.append(e.extract())
    for hr in doc.find_all("hr"):                                   # a line in the page = new page in print
        n = hr.find_next_sibling()
        if n:
            n["class"] = "neu"
        hr.extract()


def picture(src, tmp):
    """webp -> JPEG: the browser puts JPEG into the PDF as it is, everything else gets ten times larger."""
    p = IMG / Path(src).name; out = tmp / (p.stem + ".jpg")
    if not out.exists():
        im = Image.open(p).convert("RGB"); im.thumbnail((1500, 1500), Image.LANCZOS); im.save(out, quality=88, subsampling=0, optimize=True)
    return out.as_uri()


def cover(nr, title, hook, facts, image, full):
    facts = "".join(f"<b>{html.escape(x)}</b>" for x in facts)
    number = f'<div class="nr">{nr}</div>' if nr != "L" else "<div></div>"
    return (f'<section class="titel"><header><img class="logo" src="{LOGO.as_uri()}" alt="openUC2"><span class="reihe">{W["series"]}</span></header>'
            f'<div class="bild{" voll" if full else ""}"><img src="{image}" alt=""></div>'
            f'<div class="blau">{number}<div><h1>{html.escape(title)}</h1><div class="hook">{hook}</div><div class="eckdaten">{facts}</div></div></div></section>')


def fill(kind):
    if kind == "draw":
        rows = "".join(f'<div class="feld"><span>{t}</span><span class="zeile"></span></div>' for t in W["draw_rows"])
        return f'<section class="zeichnen neu"><h2 class="neu">{W["draw_title"]}</h2><div class="kreis"></div>{rows}</section>'
    return notes(26, W["notes"], "neu")


def notes(lines, title, where):
    return f'<section class="{where}"><h2 class="{where}">{title}</h2>' + '<span class="zeile"></span>' * lines + "</section>"


def free_mm(pdf):
    """Empty height at the bottom of the last page (below the last text, above the footer)."""
    foot, ys = 17 / 25.4 * 72, []
    def see(text, cm, tm, font, size):
        y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
        if text.strip() and y > foot and cm[0] > 0:                  # not the solution, it stands upside down
            ys.append(y)
    PdfReader(pdf).pages[-1].extract_text(visitor_text=see)
    return (min(ys) - foot) / 72 * 25.4 if ys else 0


def booklet(nr, tmp):
    h = W["hefte"][nr]; title, hook, facts, image, body = h.get("title"), h.get("hook"), [], h.get("image"), ""
    for k, name in enumerate(h["md"]):
        doc = page_html(name); doc.heft = {nr}
        if not title:                                               # cover from the top of the page
            h1 = doc.find("h1"); title = re.sub(r"^\d · ", "", h1.get_text()); hook = ""
            for el in list(h1.find_next_siblings()):
                if el.name == "h2":
                    break
                img = el.find("img")
                if img:
                    image = image or img["src"]
                elif "eckdaten" in (el.get("class") or []):
                    facts = el.get_text().split(" · ")
                else:
                    hook += str(el)
                el.extract()
            h1.extract()
        elif k == 0 and len(h["md"]) == 1:
            doc.find("h1").extract()                                # the title stands on the cover
        elif k:
            doc.find("h1")["class"] = "neu"
        for_print(doc, tmp)
        body += str(doc)
    label = title if nr == "L" else f"{W['booklet']} {nr} · {title}"
    css = CSS.replace("FONTS", FONTS.as_uri()).replace("FOOTER", label.replace('"', "'"))
    katex = (ROOT / "node_modules/katex/dist/katex.min.css").as_uri()
    top = cover(nr, title, hook if hook.startswith("<") else f"<p>{html.escape(hook)}</p>", facts, picture(image, tmp), h.get("full"))
    page = lambda extra: (f'<!doctype html><html lang="{W["lang"]}"><head><meta charset="utf-8"><title>{W["series"]} · {html.escape(label)}</title>'
                          f'<link rel="stylesheet" href="{katex}"><style>{css}</style></head><body>{top}<main>{body}</main>{extra}</body></html>')
    out = W["kurs"] / W["out"] / (h["pdf"] + ".pdf"); out.parent.mkdir(exist_ok=True)
    pages = to_pdf(page(""), out, tmp, nr)
    if pages % 2:                                                   # even number of pages for printing on both sides
        pages = to_pdf(page(fill(h["fill"])), out, tmp, nr)
    else:
        lines = int((free_mm(out) - 23) / 8.5)                      # 23 mm = heading and some air
        if lines >= 5:
            before = pages; pages = to_pdf(page(notes(lines, W["notes_teachers" if nr == "L" else "notes"], "block")), out, tmp, nr)
            assert pages == before, f"{out.name}: the lines for notes do not fit on the last page"
    print(f"{out.name:40} {pages} pages  {out.stat().st_size / 1e6:.1f} MB")


def to_pdf(text, out, tmp, nr):
    src, pdf = tmp / f"heft_{nr}.html", tmp / f"heft_{nr}.pdf"
    src.write_text(text, encoding="utf8"); pdf.unlink(missing_ok=True)
    subprocess.run([str(BROWSER), "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check", f"--user-data-dir={tmp / 'profile'}",
                    "--allow-file-access-from-files", "--no-pdf-header-footer", "--virtual-time-budget=8000", f"--print-to-pdf={pdf}", src.as_uri()],
                   check=True, timeout=180, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    size = -1                                                       # Edge may come back before the file is written
    for _ in range(120):
        now = pdf.stat().st_size if pdf.exists() else -1
        if now > 0 and now == size:
            break
        size = now; time.sleep(0.5)
    shutil.copyfile(pdf, out)
    return len(PdfReader(out).pages)


if __name__ == "__main__":
    if not BROWSER:
        sys.exit("Microsoft Edge or Chrome is needed to print the booklets.")
    args = [a.lower() for a in sys.argv[1:]]
    languages = [a for a in args if a in LANG] or list(LANG)
    want = [a.upper() for a in args if a not in LANG] or list(DE)
    with tempfile.TemporaryDirectory(prefix="kurs_hefte_", ignore_cleanup_errors=True) as t:
        for W in (LANG[k] for k in languages):
            for nr in want:
                booklet(nr, Path(t).resolve())
