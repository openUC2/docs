import React from 'react';
import Admonition from '@theme/Admonition';
import Link from '@docusaurus/Link';

// A notice on top of older pages that points to the page of the new course. Nothing has to be changed in the old pages.
// RULES: first match of the file name (below docs/) wins; `null` = no notice. Old page retired? Delete its line.
const CORE = '/usage/disc/corebox/';
const QBOX = '/usage/disc/qbox/course/';

const CORE_TOPICS = {
  start: ['course/', 'Build your own microscope', 'kurs/', 'Bau dir dein eigenes Mikroskop'],
  cubes: ['course/cubes', 'How the cubes work', 'kurs/wuerfel', 'So funktionieren die Würfel'],
  focal: ['course/focal-length', 'Experiment 1 - The window on the paper', 'kurs/brennweite', 'Versuch 1 - Das Fenster auf dem Papier'],
  projector: ['course/projector', 'Experiment 2 - Your face on the wall', 'kurs/projektor', 'Versuch 2 - Dein Gesicht an der Wand'],
  telescope: ['course/telescope', 'Experiment 3 - Two lenses, two telescopes', 'kurs/teleskop', 'Versuch 3 - Zwei Linsen, zwei Teleskope'],
  microscope: ['course/microscope', 'Experiment 4 - Turn your telescope around', 'kurs/mikroskop', 'Versuch 4 - Dreh dein Teleskop um'],
  objective: ['course/microscope#even-stronger-with-a-real-objective', 'Experiment 4 - With a real objective', 'kurs/mikroskop#noch-stärker-mit-einem-echten-objektiv', 'Versuch 4 - Mit einem echten Objektiv'],
  phone: ['course/phone-microscope', 'Experiment 5 - The phone microscope', 'kurs/handy-mikroskop', 'Versuch 5 - Das Handy-Mikroskop'],
  help: ['course/phone-microscope#if-it-doesnt-work', 'Experiment 5 - If it doesn’t work', 'kurs/handy-mikroskop#wenn-es-nicht-klappt', 'Versuch 5 - Wenn es nicht klappt'],
  challenge: ['course/challenge', 'Experiment 6 - The challenge', 'kurs/challenge', 'Versuch 6 - Die Challenge'],
  theory: ['course/what-is-behind-it', 'What is behind it?', 'kurs/was-steckt-dahinter', 'Was steckt dahinter?'],
};
const QBOX_TOPICS = {
  qstart: ['', 'From green stripes to a diamond that feels magnets'],
  michelson: ['michelson', 'Experiment 3 - A ruler made of light'],
  mzi: ['mach-zehnder', 'Experiment 4 - Two ways, two screens'],
  polarisation: ['polarisation', 'Experiment 2 - The filter that makes it brighter'],
  eraser: ['quantum-eraser', 'Experiment 5 - The quantum eraser'],
  odmr: ['diamond', 'Experiment 7 - The diamond that feels magnets'],
};

const RULES = [
  // CoreBox, older pages with photos
  [/^usage\/disc\/corebox\/tutorials\/from-lens/, 'projector'],
  [/^usage\/disc\/corebox\/tutorials\/build-a-telescope/, 'telescope'],
  [/^usage\/disc\/corebox\/tutorials\/your-first/, 'phone'],
  [/^usage\/disc\/corebox\/how-to\/measure-a-focal/, 'focal'],
  [/^usage\/disc\/corebox\/how-to\/open-and/, 'cubes'],
  [/^usage\/disc\/corebox\/how-to\/build-the-finite/, 'objective'],
  [/^usage\/disc\/corebox\/how-to\/prepare/, 'challenge'],
  [/^usage\/disc\/corebox\/how-to\/troubleshoot/, 'help'],
  [/^usage\/disc\/corebox\/how-to\//, 'start'],
  [/^usage\/disc\/corebox\/explanation\//, 'theory'],
  // CoreBox archive and the old miniBOX pages (QR code on the first boxes)
  [/^(usage\/disc\/corebox\/ARCHIVE|archive\/minibox)\/\w+\/02_/, 'focal'],
  [/^(usage\/disc\/corebox\/ARCHIVE|archive\/minibox)\/\w+\/03_/, 'telescope'],
  [/^(usage\/disc\/corebox\/ARCHIVE|archive\/minibox)\/\w+\/04_/, 'microscope'],
  [/^(usage\/disc\/corebox\/ARCHIVE|archive\/minibox)\/\w+\/05_/, 'phone'],
  [/^(usage\/disc\/corebox\/ARCHIVE|archive\/minibox)\/\w+\/06_/, 'help'],
  [/^(usage\/disc\/corebox\/ARCHIVE|archive\/minibox)\//, 'start'],
  // qBox: the course is a first draft, the older pages stay the reference
  [/^usage\/disc\/qbox\/course\//, null],
  [/^usage\/disc\/qbox\/README/, null],
  [/^usage\/disc\/qbox\/02_/, 'michelson'],
  [/^usage\/disc\/qbox\/03_.*\/03_/, 'mzi'],
  [/^usage\/disc\/qbox\/05_/, 'polarisation'],
  [/^usage\/disc\/qbox\/08_/, 'eraser'],
  [/^usage\/disc\/qbox\/09_/, 'odmr'],
];

export default function NewerPage({source}) {
  const file = source?.replace('@site/docs/', '') ?? '';
  const topic = RULES.find(([re]) => re.test(file))?.[1];
  if (!topic) return null;
  if (QBOX_TOPICS[topic]) {
    const [to, title] = QBOX_TOPICS[topic];
    return (
      <Admonition type="tip" title="New: step by step, with a picture for every step">
        <p>The new qBox course covers this topic too: <Link to={QBOX + to}>{title}</Link>. It is a first draft. This page stays online and goes into more detail.</p>
      </Admonition>
    );
  }
  const [en, enTitle, de, deTitle] = CORE_TOPICS[topic];
  if (/\/minibox\/de\//.test(file)) {
    return (
      <Admonition type="info" title="Hier geht es zur neuen Anleitung">
        <p>Diese Seite ist alt und wird nicht mehr gepflegt. Im neuen Kurs gibt es zu jedem Schritt ein Bild: <Link to={CORE + de}><b>{deTitle}</b></Link>. In English: <Link to={CORE + en}>{enTitle}</Link>.</p>
      </Admonition>
    );
  }
  return (
    <Admonition type="info" title="There is a newer version">
      <p>This is an older page. Better go to the new course, it has a clear picture for every step: <Link to={CORE + en}><b>{enTitle}</b></Link>. Auf Deutsch: <Link to={CORE + de}>{deTitle}</Link>.</p>
    </Admonition>
  );
}
