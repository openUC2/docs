import React, {useState} from 'react';
import Link from '@docusaurus/Link';
import {useAllDocsData} from '@docusaurus/plugin-content-docs/client';
import map from './map.png';
import cube from './cube.png';
import styles from './styles.module.css';

// Station map of the Discovery boxes. The landscape is a small picture (352 x 224 pixels) made by make_map.py;
// x, y = foot of the station in that picture, w, h = its size. Keep them in step with STATIONS in make_map.py.
const W = 352;
const H = 224;
const STABLE = 'https://docs.openuc2.com/';
const DISC = 'usage/disc/';

const STATIONS = [
  {id: 'core', stop: 1, x: 58, y: 178, w: 50, h: 36, doc: 'corebox/index', name: 'CoreBox', sub: 'start here', text: 'Lenses, telescopes and your first microscope. Every journey to the add-ons starts here.'},
  {id: 'elec', stop: 2, x: 52, y: 112, w: 46, h: 40, doc: 'electronics-addon/README', name: 'Electronics Add-On', short: 'Electronics', sub: 'motors and LEDs', text: 'A motor for the focus, an LED matrix for the light. You need the CoreBox first.'},
  {id: 'inf', stop: 3, x: 60, y: 48, w: 40, h: 34, doc: 'infinity-addon/README', name: 'Infinity Add-On', short: 'Infinity', sub: 'a real camera', text: 'A real microscope objective and a camera. You see things that are transparent.'},
  {id: 'fluo', stop: 4, x: 138, y: 68, w: 48, h: 30, doc: 'fluorescence-addon/README', name: 'Fluorescence Add-On', short: 'Fluorescence', sub: 'cells that glow', text: 'Blue light in, green light out. You make cells glow.'},
  {id: 'light', stop: 5, x: 234, y: 97, w: 34, h: 52, doc: 'lightsheet-addon/README', name: 'Light-Sheet Add-On', short: 'Light-Sheet', sub: 'pictures in 3D', text: 'Light as thin as a sheet of paper scans a sample layer by layer. The end of the long road.'},
  {id: 'galvo', x: 206, y: 36, w: 42, h: 28, doc: 'galvo-addon/README', name: 'Galvo Add-On', short: 'Galvo', sub: 'for the FRAME', text: 'Two fast mirrors scan a laser across the sample. An add-on for the FRAME microscope.'},
  {id: 'qbox', x: 158, y: 150, w: 76, h: 40, doc: 'qbox/README', name: 'qBox', sub: 'lasers and quanta', text: 'Interference, polarisation and a diamond that feels magnets. You can start here without any other box.'},
  {id: 'holo', x: 224, y: 178, w: 36, h: 38, doc: 'holobox/index', name: 'HoloBox', sub: 'holograms', text: 'Take pictures without a lens. You can start here without any other box.'},
  {id: 'xiao', x: 312, y: 53, w: 44, h: 34, doc: 'xiao-microscope/README', name: 'XIAO Microscope', short: 'XIAO', sub: 'ready to use', text: 'A small, finished microscope with WiFi, made together with Seeed Studio.'},
  {id: 'smear', x: 314, y: 151, w: 40, h: 26, doc: 'smearscope/README', name: 'Smearscope', sub: 'preview', text: 'A stage without rails or screws that moves on a circuit board. Still under construction.'},
  {id: 'sign', x: 112, y: 196, w: 24, h: 18, doc: 'kit-explorer', name: 'Which box do I need?', short: 'Which box?', text: 'Not sure where to go? Pick an experiment and see which boxes you need.'},
];

const HELLO = 'Where do you want to go? Pick a station. Follow the numbers for the long road from the first lens to 3D pictures.';
const pc = (v, of) => `${(v / of) * 100}%`;

// doc id -> page; pages that this build leaves out (small variant for the box) live on the main site
function useHref() {
  const docs = Object.values(useAllDocsData())[0]?.versions.flatMap((v) => v.docs) ?? [];
  return (doc) => docs.find((d) => d.id === DISC + doc)?.path ?? STABLE + DISC + doc.replace(/(README|index)$/, '');
}

export default function DiscoveryMap() {
  const href = useHref();
  const [at, setAt] = useState(null);
  const here = STATIONS.find((s) => s.id === at) ?? STATIONS[0];
  const go = (id) => ({onMouseEnter: () => setAt(id), onFocus: () => setAt(id), onMouseLeave: () => setAt(null), onBlur: () => setAt(null)});
  return (
    <nav className={styles.wrap} aria-label="Map of the Discovery boxes">
      <div className={styles.map}>
        <img src={map} alt="" className={styles.land} width={W} height={H} />
        {STATIONS.map((s) => (
          <Link key={s.id} to={href(s.doc)} className={`${styles.station} ${s.stop ? styles.stop : ''}`} aria-label={`${s.name}: ${s.text}`} {...go(s.id)}
                style={{left: pc(s.x - s.w / 2, W), top: pc(s.y - s.h, H), width: pc(s.w, W), height: pc(s.h, H)}}>
            <span className={styles.sign}>
              {s.stop && <b className={styles.number}>{s.stop}</b>}
              <span className={styles.long}>{s.name}</span>
              <span className={styles.short}>{s.short ?? s.name}</span>
              {s.sub && <small className={styles.sub}>{s.sub}</small>}
            </span>
          </Link>
        ))}
        <img src={cube} alt="" className={styles.cube} style={{left: pc(here.x - here.w / 2 - 12, W), top: pc(here.y - 11, H)}} />
      </div>
      <p className={styles.talk} aria-hidden="true">{at ? <><b>{here.name}.</b> {here.text}</> : HELLO}</p>
    </nav>
  );
}
