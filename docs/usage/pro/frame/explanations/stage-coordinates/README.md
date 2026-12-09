---
sidebar_label: Stage coordinates
sidebar_position: 22
---

# Stage coordinates, plates and the home corner

When you click well B3 on the plate map, ImSwitch turns "B3" into a stage position in µm, and the stage turns that into motor steps. Three levels of coordinates take part, and each is set by its own step: homing, the FRAME calibration and the placement of the plate. This page explains the three levels, what changes which of them, and what has to be measured again when the corner the stage homes to is changed. The steps for a plate are in the guide [Work with a well plate](../../guides/day-2/well-plates/README.md).

![The three levels: motor 0, 0 at the home corner, stage 0, 0 at the A1 corner of a plate in the holder, and a plate placed by its A1 and its angle](./IMAGES/coordinate-levels.svg)

All three levels are about X and Y. A position is where the objective looks on the stage; the stage itself moves the other way.

## Three levels

| Level | What it counts | Its zero | Set by | Kept in |
|---|---|---|---|---|
| Motor position (device frame) | each motor's steps times the step size, in µm | the end switches where homing stops: the home corner | homing | the motor controller |
| Stage µm | motor position minus the stage offset: what ImSwitch shows and moves to | the A1 corner of a plate in the holder | the stage offset, measured by the FRAME Calibration app | the setup file (`stageOffsets` of the positioner) |
| Plate | where a plate type lies: the stage µm of its first well and its angle | the centre of well A1 | *Place plate* in the Wellplate app, or SiLA `SetPlateOrigin` and `SetPlateOrientation`; scans, SiLA and Aufgaben jobs read it | the setup file (`experiment.platePlacements`), one per plate type |

### Motor position

Each motor counts steps. ImSwitch multiplies the count by the step size of the axis (`stepsizeX`, `stepsizeY`: 0.3125 µm per step on a FRAME, with a sign that sets which way the count grows) and calls the result the device frame. Homing drives an axis to its end switch and sets the count to zero there. The count survives a restart of ImSwitch. After the FRAME was switched on, after a crash or when the stage has lost steps, home the stage again ([homing](../../guides/day-2/homing/README.md)).

Three settings are kept in this frame because they belong to the machine, not to a sample: the travel limits, which refuse moves beyond the ends of travel, the loading position, where a lab robot puts a plate on the stage, and the transport position, where the stage is parked to bolt on the locking blocks. (ImSwitch before December 2026 saved the transport position in stage µm but drove to it as a motor position, so the stage stopped one stage offset away; save it once more with a newer ImSwitch.)

### Stage µm

Everything you see and type in ImSwitch is in stage µm: the position in *Live View*, the position list, scan areas, focus maps, the plate map and the positions of the SiLA server.

*stage µm = motor position − stage offset*

The stage offset is one pair of numbers, X and Y, per FRAME. The FRAME Calibration app measures it. The [calibration plate](../../../../../dev/hw/electronics/optical-targets/README.md#calibration-plate) lies in the holder with its A1 corner in the corner the stage homes to. The app finds the hole in the middle of the plate and sets the offset so that the hole reads its position on the plate, X 63.91 mm, Y 42.03 mm. From then on stage 0, 0 is the A1 corner of a plate in the holder, X runs along the plate's long side and Y towards row P. With the 4-slide insert and pinhole slides as target, the middle pinhole of the slide in slot 1 takes the place of the hole.

That is why the holder layouts of the plate map (*4 Slide Heidstar*, *Ropod*, …) can have fixed stage positions, and why a plate that is not measured yet already lies near its real place.

When the offset changes, every position stored in stage µm names a different place on the stage. Positions kept in the device frame (travel limits, loading and transport position) stay where they are. In the ImSwitch UI two things change the offset: the FRAME Calibration app, and on a holder layout the plate map's right-click *We are here (shift stage coordinates)*, after a confirmation. Over HTTP, `PositionerController/setStageOffsetAxis` and `resetStageOffsetAxis` change it.

### Plate

A labware definition lists where each well lies on the plate, taken from the plate's drawing. The placement puts the plate on the stage with two values: the stage position of A1's centre, and the angle by which the plate is turned. Every other well follows from its distance to A1 on the plate, turned by that angle.

- One centred well gives the position. The angle stays as measured before; for a plate type never measured it is the plate map's (0°, or 180° on a turned map).
- Two wells far apart also give the angle. A1 and P24 of a 384-well plate are 123.6 mm apart, so missing a well centre by 20 µm turns the plate by 0.01°.
- Three points on a well's rim give its centre, for wells larger than the camera field.
- The fit shifts and turns the plate but does not stretch it: stage µm are already calibrated. Two wells whose distance is more than 5 % off the plate's are refused as a well named wrong.

Placing a plate never moves the stage and never changes stage µm. It is a layer on top. Plates of the same type sit a little differently from plate to plate, and different plate types sit differently in the holder; with the placement as its own layer, one plate type can be measured again without moving anything else that is stored in stage µm. Before December 2026 the plate map's right-click *We are here* changed the stage offset on plates too, so correcting one plate shifted every stored position; on a plate it now places only the plate.

## What changes what

| You do | Motor position | Stage µm | Plate placements | Positions you stored |
|---|---|---|---|---|
| Home the stage | zero again at the end switches | unchanged | still right | still right |
| Run the FRAME Calibration app (new offset) | homed again | shifted | measure again | name another place |
| *We are here (shift stage coordinates)* on a holder layout | unchanged | shifted | measure again | name another place |
| *Place plate*, right-click on a well, SiLA `SetPlateOrigin` or `SetPlateOrientation` | unchanged | unchanged | that plate type is placed again | unchanged; wells added before keep their old coordinates |
| Turn the plate map | unchanged | unchanged | measured plates unchanged | unchanged |
| Change the home corner | new zero, X and Y reversed | measure the offset again | measure again | add again |

## The home corner {#home-corner}

X and Y home to end switches at one corner of their travel: the home corner, motor position 0, 0. Which corner is set in the FRAME's setup file, for each axis by `homeDirectionX` and `homeDirectionY` (towards which end switch homing drives) and by the sign of `stepsizeX` and `stepsizeY` (which way the count grows).

![The home corner at the back left and at the front right, seen from the front](./IMAGES/home-corner.svg)

| Home corner, seen from the front | Setup | X grows towards | Y grows towards | Plate map |
|---|---|---|---|---|
| Back left, where a plate's A1 lies | `homeDirectionX/Y: -1`, `stepsizeX/Y: 0.3125` | the right | the front | shows plates as they lie |
| Front right | `homeDirectionX/Y: 1`, `stepsizeX/Y: -0.3125` | the left | the back | shows plates turned by 180°, unless the map is turned round |

The plate map draws stage X to the right and stage Y down. With the home corner at the back left that is the FRAME seen from the front, with the back at the top.

## Changing the home corner {#change-home-corner}

To move the home corner from the front right to the back left, both settings change on both axes: `homeDirectionX` and `homeDirectionY` from `1` to `-1`, `stepsizeX` and `stepsizeY` from `-0.3125` to `0.3125`. The first homing after the change drives X and Y to the end switches at the other end of their travel: watch it.

Everything measured with the old corner is then turned by 180° and has to be done again:

| What | Why | Done again with |
|---|---|---|
| Stage offset | measured from the old zero | FRAME Calibration app |
| Travel limits | kept in the device frame, so they now lie at the wrong ends | FRAME Calibration app, step *Travel range X/Y*, which ignores the old limits |
| Camera calibration of every objective | the stage now moves the image the other way: both image flips change, and with the old calibration every tile of a stitched scan is upside down | FRAME Calibration app, which calibrates each objective; or *FRAME Settings* → *Automatic Pixel Calibration* for each objective |
| Plate placements | stage µm from the old frame | *Place plate* for each plate type, or SiLA |
| Saved positions | position lists, focus maps and saved experiments are stage µm from the old frame | add them again |
| Transport position | kept in the device frame, so it now lies at the wrong end; the safe homing in *Frame Homing & Transport* ends at its X and Y | *FRAME Settings* → *Frame Homing & Transport* → *Save Current as Transport Position* |
| Loading position (lab automation) | kept in the device frame | SiLA `TeachLoadingPosition`, see [Connect a FRAME to a workcell](../../../../../dev/sw/lab-automation/unitelabs-sila2/how-to/connect-frame-to-workcell.md#3-teach-the-hand-over-position-motion) |
| Turned map | only needed for the old corner | *Layers*: untick *Turned round* |

The FRAME Calibration app does the first three in one run; it also measures the offset between the objectives and the overview camera. ImSwitch versions before December 2026 stored the camera's scale without its sign, so a camera turned by 180° against the stage kept no flip: calibrate with a newer one. (Negating the stored calibration matrices in the setup file turns both flips as well.)

## The turned plate map {#turned-map}

A FRAME that keeps its home corner at the front right can turn the plate map instead: *Layers* → *Turned round: stage origin at the bottom right*. The map then draws the stage turned by 180°, so plates look the way they lie.

- Only the drawing turns. Stage coordinates, the offset, the travel limits and every stored position stay as they are. A click on the map is turned back, so it still goes where you click, and labels stay upright.
- The setting belongs to the FRAME (setup file, `experiment.plateMapRotationDeg`, 0 or 180), so every browser shows the same. The *Stage Map* app shows the stage turned the same way.
- It also gives the angle of a plate before that is measured at two wells: a plate not measured yet is drawn turned with the map, and a plate placed at one well, with no angle measured before, takes the map's angle. A plate measured at two wells keeps its own angle.

## Related

- [Work with a well plate](../../guides/day-2/well-plates/README.md)
- [Homing](../../guides/day-2/homing/README.md)
- [Coordinates and axes](../../reference/coordinates-and-axes/README.md)
- [How scanning works](../how-scanning-works/README.md)
- [PCB targets: the calibration plate](../../../../../dev/hw/electronics/optical-targets/README.md#calibration-plate)
- [Connect a FRAME to a workcell (SiLA 2)](../../../../../dev/sw/lab-automation/unitelabs-sila2/how-to/connect-frame-to-workcell.md)
