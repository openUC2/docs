import React from 'react';
import Link from '@docusaurus/Link';
import styles from '../ElectronicsOverview/styles.module.css';

// The standalone board from the computer down to the pins: computer -> USB serial -> ESP32 -> GPIO -> what you plug in.
// The monospace line of each row is the address newswitch's device file gives it (`mapping:` of the controller).
// Geometry is in viewBox units (740 x 640); styles are ElectronicsOverview's.
const PAGE = '/dev/hw/electronics/uc2-standalone-board';
const board = require('@site/docs/dev/hw/electronics/uc2-standalone-board/img/mainboard-iso.webp').default;

const TRUNK_X = 330;
const rows = [
  {y: 70, to: 'stepper-drivers', title: 'Stepper slots A · X · Y · Z', sub: 'step on GPIO 15 · 16 · 14 · 0, TMC2209', node: 'motor id 0 · 1 · 2 · 3   serial-motor'},
  {y: 170, to: 'star-led-drivers', title: 'Star-LED drivers 1 · 2 · 3', sub: 'PWM 1–3 on GPIO 12 · 4 · 2, ZXLD1360', node: 'laser id 1 · 2 · 3   serial-laser'},
  {y: 270, to: 'laser-header', title: 'Laser header', sub: 'same pins as the LED drivers, plus laser 4 (GPIO 17)', node: 'laser id 1 · 2 · 3   serial-laser'},
  {y: 370, to: 'esp32-pinout', title: 'NeoPixel matrix', sub: 'GPIO 13', node: 'LED array   serial-led-matrix, id 0'},
  {y: 470, to: 'endstops', title: 'Endstops X · Y · Z, I2C', sub: 'XL9535 expander 0x27 on GPIO 21 / 22', node: 'read by the firmware when homing'},
  {y: 570, to: 'can', title: 'CAN jack → satellites', sub: 'SN65HVD230 on GPIO 32 / 33, 12 V + CAN', node: 'laser 4, LED array → node 30'},
];

function Row({y, to, title, sub, node}) {
  return (
    <Link to={`${PAGE}/#${to}`} className={styles.board} aria-label={title}>
      <rect x={TRUNK_X + 34} y={y - 30} width={366} height={78} rx="8" className={styles.hit} />
      <text x={TRUNK_X + 48} y={y - 6} className={styles.title}>{title}</text>
      <text x={TRUNK_X + 48} y={y + 13} className={styles.sub}>{sub}</text>
      <text x={TRUNK_X + 48} y={y + 31} className={styles.node}>{node}</text>
    </Link>
  );
}

export default function StandaloneOverview() {
  return (
    <figure className={styles.wrap}>
      <svg viewBox="0 0 740 640" className={styles.svg} role="group"
           aria-label="How the standalone board is connected, from the computer to each output. Every row is a link to its section.">
        {/* the computer: not one of our boards, drawn as a plain box */}
        <rect x="20" y="30" width="200" height="74" rx="8" className={styles.box} />
        <text x="120" y="62" textAnchor="middle" className={styles.title}>Computer</text>
        <text x="120" y="82" textAnchor="middle" className={styles.sub}>newswitch or ImSwitch</text>

        {/* computer <-> board */}
        <line x1="120" y1="104" x2="120" y2="180" className={styles.wire} />
        <text x="130" y="128" className={styles.note}>USB-C, CP2102, 115200 baud</text>
        <text x="130" y="144" className={styles.note}>uc2-rest JSON: /motor_act, /laser_act</text>

        <Link to={`${PAGE}/#firmware`} className={styles.board} aria-label="Standalone board">
          <rect x="14" y="174" width="212" height="172" rx="8" className={styles.hit} />
          <image href={board} x="20" y="180" width="200" height="160" preserveAspectRatio="xMidYMid meet" />
          <text x="20" y="366" className={styles.title}>Standalone board v4</text>
          <text x="20" y="385" className={styles.sub}>one ESP32-WROOM-32</text>
          <text x="20" y="403" className={styles.node}>controller, CAN master node 1</text>
        </Link>

        {/* ESP32 -> its GPIO -> each output */}
        <path d={`M226 260 H${TRUNK_X} M${TRUNK_X} 70 V570`} className={styles.bus} />
        {rows.map((r) => (
          <path key={r.to} d={`M${TRUNK_X} ${r.y} H${TRUNK_X + 30}`} className={styles.bus} />
        ))}
        <text x="278" y="249" textAnchor="middle" className={styles.busLabel}>GPIO</text>

        {rows.map((r) => <Row key={r.to} {...r} />)}

        <text x="20" y="470" className={styles.note}>The ESP32 drives everything</text>
        <text x="20" y="486" className={styles.note}>on the board itself. The CAN jack</text>
        <text x="20" y="502" className={styles.note}>adds FRAME satellites: mixed</text>
        <text x="20" y="518" className={styles.note}>operation, one serial port.</text>
      </svg>
      <figcaption className={styles.caption}>
        The standalone board, from the computer down to the pins. Click a row to open its section. The monospace line is
        the address of that output in newswitch's device file (the controller's <code>mapping</code>). Laser id 0 has
        no pin of its own on this board. The firmware is described in Diederich et al., <i>UC2-ESP: A general-purpose
        framework for open-source microscopy control</i>, J. Microsc. 303 (2026) 249–262,{' '}
        <a href="https://doi.org/10.1111/jmi.70147">doi:10.1111/jmi.70147</a>.
      </figcaption>
    </figure>
  );
}
