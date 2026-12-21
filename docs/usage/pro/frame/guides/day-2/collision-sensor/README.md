---
sidebar_label: Crash sensor (experimental)
sidebar_position: 55
---

# Crash sensor (experimental)

A pressure sensor in the objective holder notices when the objective is pushed: by the slide or
the stage plate when Z drives too far, or by the side of the stage during X, Y or turret moves.
ImSwitch can then stop every motor at once. The feature is experimental and **off by default**.

![Signal chain: sensor, GPIO board, CAN master, ImSwitch](./IMAGES/signal-chain.svg)

- The sensor is a resistance in a voltage divider, read by the **GPIO board** (a XIAO ESP32-S3 on
  CAN node 60) 50 times per second.
- The board decides on its own whether a reading is a collision and sends an event over CAN on
  every trip and clear. The readings themselves stay on the board; ImSwitch asks for them when it
  needs them.
- ImSwitch keeps the crash latched until you reset it. If the **auto-stop** is armed, a trip also
  cuts the CAN bus power and stops all motors. With firmware from 30 November 2026 the CAN master
  does this itself as soon as the trip arrives, without waiting for ImSwitch; arming the auto-stop
  in ImSwitch arms it on the master too.

## How the board decides

A collision moves the sensor value away from its rest level: up or down, by 200 to 1,700 counts
in the recorded tests, where the noise is 15 to 30 counts. The rest level itself creeps (about
200 counts in a day) and needs about 100 s to settle after the objectives are remounted.

| Mode | Rest level | Trips when |
|---|---|---|
| **AUTO** (default) | a baseline that follows the signal slowly (time constant ≈ 10 s) | the deviation exceeds **6 σ, kept between threshold/2 and threshold**, on `sensitivity` readings in a row (σ = the noise the board learns) |
| **MANUAL** | a fixed reference you calibrate at rest | the deviation exceeds **threshold** on `sensitivity` readings in a row |

In AUTO the **threshold bounds the trip band** on both sides. A deviation as large as the threshold
always counts as a collision, however noisy the signal has been. A quiet sensor never trips below
half of it: moving the turret shakes the objective holder by 40 to 150 counts, which used to trip a
quiet sensor. If turret moves still trip, raise the threshold. Once a deviation passes half the band,
the baseline only follows it 16 times slower and σ stops learning, so a push that builds up over
seconds is not absorbed. Threshold 0 leaves only a floor of 30 counts.

Earlier firmware had no cap: σ grew with the deviation itself, the trip band with it, and slower
collisions after the first one went unseen. The recordings of the collision tests
([firmware PR #137](https://github.com/youseetoo/uc2-esp32/pull/137), `tools/PYTHON/collision`)
replayed through both versions:

![The same recorded test, previous and current AUTO detection](./IMAGES/auto-before-after.png)

Over all recorded tests the current AUTO reports every collision that MANUAL reported, plus
deflections the old AUTO missed. The recording with the turret (A axis) driven back and forth
still reports nothing:

![Turret (A axis) moving back and forth: deviation stays below the trip band](./IMAGES/turret-moves-no-trip.png)

The comparison is a replay of recorded data through a copy of the detector, not yet a test on a
FRAME with the new firmware.

## Settings

*FRAME Settings* app, tab **Collision Detection**. At the top a live graph shows what the board
sees, laid out like the plots above: the signal, its rest level and the deviation against the trip
limit, red while it reports a collision. The sensor is read five times a second while the tab is
open, and not at all otherwise.

- **Mode**: AUTO or MANUAL. Both are stored on the GPIO board and survive a restart.
- **Threshold** (counts): the AUTO cap or the MANUAL band. Take it from the contact probe below.
- **Arm auto-stop**: a collision cuts bus power and stops all motors. The line below the switch
  says whether the CAN master stops on its own as well (it needs the new master firmware).
- **Arm the auto-stop whenever ImSwitch starts** (experimental): kept in the setup file as
  `uc2Config.collisionAutoStopOnStart`.
- **Re-zero sensor**: AUTO starts its baseline again at the current level (MANUAL: the reference
  becomes the current mean). Use it after remounting an objective or after a crash that left the
  sensor at a new rest value. Do it while nothing presses on the objective.

## Contact probe: find the threshold

The probe brings the objective into contact on purpose, slowly, and measures how the sensor
answers. **Put the protective cap on the objective first**, and stay at the microscope.

1. Open *FRAME Settings* → **Collision Detection** → **Contact probe**.
2. Choose the axis and the side of the boundary:
   - **Z, towards +Z** for the slide or stage plate (on a FRAME +Z brings the plate down to the
     objective);
   - **X or Y** for the side of the stage, with the objective raised into the stage opening.
3. Keep the defaults to start: **step 5 µm**, **max travel 500 µm**, **push past contact 10 µm**.
   The probe stops within one step of the contact, so keep the step small.
4. Tick *The objective has its protective cap on* and press **Start probe**.

What happens:

| Phase | What the probe does |
|---|---|
| Rest | reads the sensor for 5 s without moving: rest level and noise |
| Approach | moves one step, waits 0.15 s, reads the sensor three times; repeats |
| Contact | deviation above max(5 × noise, 15 counts) on two steps in a row, or the board trips |
| Push | goes up to *push past contact* further to measure how strongly the sensor answers |
| Back | always returns to the start position, also when you press **Stop** or an error occurs |

The plot shows the deviation over the travel, with the contact level dashed and the contact
marked. The result gives the **contact position** (where the objective first touched, in stage
µm), the sensor's answer in **counts per µm**, and a **recommended threshold**: half the
deviation reached at the end of the push, so the board trips about halfway into such a push, and
never less than 8 × the noise. Press **Apply** to store it on the board.

:::warning The auto-stop cuts the power
If the auto-stop is armed and the board trips during the probe, bus power is cut and the stage
stays at the contact until you reset the alarm. The stage's travel limits apply to the probe; a
refused move ends it.
:::

## After a crash

1. Look at the microscope and clear the obstruction.
2. **Reset the alarm** in the crash dialog or the tab: this restores bus power. No motor moves.
3. **Re-zero the sensor** if its value did not return to the old rest level.
4. Run a safe homing (*Frame Homing & Transport*): after a crash the motor positions cannot be
   trusted.

## For developers

| Endpoint (`/imswitch/api/UC2ConfigController/…`) | Does |
|---|---|
| `getGpioStatus` | the board's readings and settings (mode, filtered, baseline, sigma, deviation, threshold, trip) plus latched/armed |
| `setCollisionMode`, `setCollisionThreshold`, `setCollisionSensitivity` | settings, stored on the board |
| `rezeroCollisionSensor`, `calibrateCollisionReference` | AUTO re-zero / MANUAL reference |
| `armCollisionProtection`, `resetCollisionAlarm`, `confirmSafeHoming` | auto-stop and recovery |
| `startCollisionProbe` (POST), `getCollisionProbeStatus`, `stopCollisionProbe` | the contact probe; moves the stage |
| `getCollisionProtectionOnStart`, `setCollisionProtectionOnStart` | arm at every start |

On the serial line of the CAN master: `{"task":"/gpio_get"}` and
`{"task":"/gpio_act","mode":0,"threshold":200,"calibrate":1}` (all fields optional); a trip or
clear arrives as `{"gpio":{"event":1,"trip":1,...}}`. UC2-REST wraps them in `ESP32.gpio`
(`get_status`, `set_threshold`, `set_mode`, `rezero`, `register_collision_callback`).

The virtual microscope simulates the sensor (contact when the virtual Z passes 300 µm), so the
probe can be tried without hardware.
