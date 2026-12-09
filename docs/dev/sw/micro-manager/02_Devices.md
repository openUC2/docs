---
title: Devices and properties
sidebar_position: 3
---

# Devices and properties

Properties marked *pre-init* are set in the Hardware Configuration Wizard (or the configuration file) before
the device starts; all others can be changed at any time in the Device Property Browser.

## Hub (`openUC2-Hub`)

| Property | Values | Meaning |
|---|---|---|
| `Port` | *pre-init* | Serial port of the board |
| `FirmwareName`, `FirmwareVersion` | read-only | What the board reported at start-up (expected name: `UC2_Feather`) |
| `EmergencyStop` | read-only: `Active` / `Inactive` | While active, moves and switching lasers on are refused |
| `PositionRefreshMs` | 0 … (default 500) | How often the hub asks for the positions while no axis moves, so joystick moves show up in Micro-Manager; 0 = off |
| `StageSequencing` | `On` / `Off` (default) | Lets the XY and Z stage run position lists as hardware-timed scans; see [Stage sequencing](./03_Stage_Sequencing.md) |
| `Sequence…` | | Timing of the stage scans; see [Stage sequencing](./03_Stage_Sequencing.md#properties) |

Every command waits for the board's answer. If the board reports an error, the command fails with the firmware's
text; a command the firmware doesn't know fails at once with "not supported by this firmware".

## Stages

`openUC2-XYStage` (steppers 1 and 2), `openUC2-ZStage` (stepper 3) and `openUC2-Stage` (stepper 0, the A axis)
share their properties. The XY stage has each property twice, with the suffix `X` and `Y`; the Z stage uses the
suffix `Z`; `openUC2-Stage` has no suffix.

| Property | Default | Meaning |
|---|---|---|
| `StepperId` | 1 / 2 / 3 / 0 | *pre-init.* Firmware stepper: 0 = A, 1 = X, 2 = Y, 3 = Z, up to 9 |
| `StepSizeUm` | 0.3125 | *pre-init.* µm per step. For a rotator on `openUC2-Stage`, use degrees per step: positions then read in degrees |
| `Speed` | 5000 | Steps per second for all moves |
| `Acceleration` | 0 | Steps/s²; 0 = no ramp |
| `SoftLimits` | `Off` | `On` refuses moves outside `SoftLimitMinUm` … `SoftLimitMaxUm` |
| `SoftLimitMinUm`, `SoftLimitMaxUm` | ±100 000 | Soft limits in the board's coordinates (steps × step size) |
| `HomeDirection` | `POS` | Direction towards the endstop |
| `HomePolarity` | `POS` | Endstop switch polarity (`POS` = 1, `NEG` = 0 in the firmware) |
| `HomeSpeed` | 1000 | Steps per second while homing |
| `HomeTimeout` | 20000 | Firmware homing timeout in ms |
| `HardLimit` | read-only | Endstop state: `OK`, `Triggered`, `Disabled` or `Unknown` |

- **XY moves** go to the board as one command, so both axes start together.
- **Position and end of a move:** the board reports the position while moving and when it's done. The adapter
  ends a move when the board says it's done or the axis is at its target; if the board stays silent, it polls the
  position and ends the move once the axis stops, with a timeout as a last resort.
- **Zero / origin:** Micro-Manager's **Zero** (Set origin) sets the board's position counters to 0. **Set adapter
  origin** only shifts the coordinates shown in Micro-Manager.
- **Soft limits** only make sense once the position counter means something. Without homing, the board starts
  counting wherever it was switched on, so switch them on after homing or setting the origin.
- **Homing** homes one axis per command; the XY stage homes X, then Y. Homing that takes longer than
  Micro-Manager's `Core-TimeoutMs` (default 5 s) makes Micro-Manager report a timeout although the stage carries on;
  raise `Core-TimeoutMs` if your stage needs longer.

## Lasers (`openUC2-Laser1` … `Laser4`)

| Property | Meaning |
|---|---|
| `LaserId` | *pre-init.* Firmware laser id. Default: `Laser1` = 0, `Laser2` = 1, `Laser3` = 2, `Laser4` = 3 |
| `UC2LaserPower` | Power while open, 0 … `MaxValue` |
| `PowerPercent` | The same power in percent |
| `MaxValue` | read-only: full scale reported by the firmware (usually 1024) |
| `FirmwarePin` | read-only: the output pin the firmware uses for this laser; -1 = not wired |

Open sets the laser to `UC2LaserPower`, close sets it to 0. At start-up the device takes over the state the board
reports and switches nothing. Many boards don't wire laser id 0; the firmware's `LASER1`–`LASER3` are
`Laser2`–`Laser4`.

## LED matrix (`openUC2-LEDMatrix`)

| Property | Values |
|---|---|
| `Pattern` | `Fill`, `Left`, `Right`, `Top`, `Bottom`, `Rings`, `Circles` |
| `Radius` | Ring or circle radius in LEDs |
| `Red`, `Green`, `Blue` | 0 … 255 |

Open shows the pattern, close switches all LEDs off. Changes while open are shown at once.

## Objective slider (`openUC2-ObjectiveSlider`)

A state device on one stepper. Each position (slot) is an absolute stepper position.

| Property | Meaning |
|---|---|
| `StepperId` | *pre-init.* Default 0 (A axis) |
| `NumberOfPositions` | *pre-init.* 2 … 10 |
| `Position-N-Steps` | Stepper position of slot N (0 … NumberOfPositions-1). All 0 by default, so nothing moves until you set them |
| `State`, `Label` | Current slot; labels default to `Position-1`, `Position-2`, … and can be renamed |
| `Speed`, `Acceleration` | Moves between slots |
| `Home` | Set to `Start` to home the slider (`HomeDirection` default `NEG`, `HomePolarity`, `HomeSpeed`, `HomeTimeout`) |

To set it up: home the slider, move it to each objective with `openUC2-Stage` on the same stepper or with the
firmware, note the positions and enter them as `Position-N-Steps`. Use the slider in a configuration group
(for example "Objective") together with the pixel size of each objective.

The slider uses ordinary motor moves, so it works with any firmware. The firmware's own objective commands
(`/objective_act`) were removed from current firmware and aren't used.
