---
sidebar_position: 1
sidebar_label: Build it
---

# Build the calibration turret

How to print, assemble and install the turret. What the parts do is explained on the [design page](./README.md).

We have not tested these steps yet: they come from the CAD model. If something does not work as described, please
[tell us](mailto:support@openuc2.com).

![All parts of the calibration turret, pulled apart and numbered](./img/exploded.webp)

| no. | part | no. | part |
| --- | --- | --- | --- |
| 1 | body | 7 | thread inserts (4) |
| 2 | lid | 8 | grub screw |
| 3 | paddle | 9 | lid screws (3) |
| 4 | cartridge | 10 | screw for the foot |
| 5 | vial with tritium | 11 | T-nut |
| 6 | gear motor | | |

## Before you print

:::warning Three holes are too shallow
In the newest files (12 November), the three holes for the lid's thread inserts are only 2.8 mm deep. The inserts are 4 mm
long, so they do not fit.

Do one of these:

- In Inventor, make the holes in the body (`PRT - 9454`) 5.5 mm deep and export the STL file again.
- Drill the holes after printing: 4 mm wide, 5.5 mm deep.
:::

The pocket for the motor also comes from a CAD model. Compare your motor with these numbers first:

- 12 mm wide, 10 mm high and up to 35 mm long
- shaft 3 mm thick and 7.4 mm long, its middle 4 mm from the end of the gearbox

## Print

Print everything in black resin (SLA). The slits in the cartridge are only 0.8 mm wide, and no light may get through the walls.

The files are in the folder `calibration_turret/INVENTOR` of the private repository `openuc2-frame-opm`. Use the STL files of
12 November. The STEP files of the body, the lid and the assembly are older and show a different design.

| | part | file |
| --- | --- | --- |
| <img src={require('./img/part-body.webp').default} width="110" style={{minWidth: 70}} alt="Body" /> | body | `PRT - 9454 - CALTURBAS` |
| <img src={require('./img/part-lid.webp').default} width="110" style={{minWidth: 70}} alt="Lid" /> | lid | `PRT - 9455 - CALTURLID` |
| <img src={require('./img/part-paddle.webp').default} width="110" style={{minWidth: 70}} alt="Paddle" /> | paddle | `PRT - 9456 - CALTURPAD` |
| <img src={require('./img/part-cartridge.webp').default} width="110" style={{minWidth: 70}} alt="Cartridge" /> | cartridge | `PRT - 9457 - CALTURBET` |

After washing, check that both slits of the cartridge are open.

## Buy

| what | count | where |
| --- | --- | --- |
| Sealed vial with tritium, 2 mm thick and 6 mm long | 1 | cartridge |
| Gear motor with a worm gear and its shaft at 90°, 3 mm shaft, best 30 turns per minute or slower | 1 | body |
| M3 thread insert, 4 mm long (Ruthex RX-M3Sx4.0) | 4 | body (3), paddle (1) |
| M3 × 8 countersunk screw | 3 | lid |
| M3 × 6 grub screw | 1 | paddle |
| M3 × 10 cylinder head screw | 1 | foot |
| T-nut with M3 thread for item profiles, groove 5; it has to go in from the side | 1 | foot |
| Two thin wires, small cable tie | | motor |
| Epoxy glue, silicone | | |

Tritium is radioactive. Buy only a sealed vial, never open it, and check the rules of your country and your lab.

You also need a soldering iron, hex keys (1.5, 2 and 2.5 mm, the last one angled) and a power supply that can limit the
current.

## Assemble

In the pictures, grey parts are already in place. You add the **green** parts (printed) and the **blue** parts (bought).

### 1. Glue in the thread inserts

Resin does not melt, so glue the inserts in with epoxy: three into the body and one into the paddle. Keep glue out of the
threads.

<img src={require('./img/step01.webp').default} width="640" alt="Where the thread inserts go" />

### 2. Put in the motor

Solder two wires to the motor. Turn the body over and push the motor into its pocket, with the shaft first. Lay the wires into
the groove and hold them with the cable tie. They can leave at the end of the arm or through the second groove.

<img src={require('./img/step02.webp').default} width="640" alt="The motor goes into the body from below" />

### 3. Put on the paddle

1. Turn the body back over. Hold the motor, because it is loose until the paddle is on.
2. Run the motor until the flat side of its shaft faces the hole in the side of the body.
3. Turn the grub screw a little way into the paddle and push the paddle onto the shaft.
4. Turn the paddle clockwise until it touches the stop.
5. Tighten the grub screw through the hole. Leave a little air under the paddle, so that it does not rub.

<img src={require('./img/step03.webp').default} width="640" alt="The paddle goes onto the motor shaft" />

### 4. Put in the vial

Push the vial into the small hole in the side of the cartridge. A drop of silicone keeps it there. Then push the cartridge
into the paddle. It fits only one way, because of its key.

<img src={require('./img/step04.webp').default} width="640" alt="The vial goes into the cartridge, the cartridge into the paddle" />

### 5. Close the lid

Fix the lid with three M3 × 8.

<img src={require('./img/step05.webp').default} width="640" alt="The lid goes onto the body" />

## Test it on the table

Connect the motor to the power supply and set a low current limit. Run it in both directions, until the paddle touches each
stop.

1. *Open*: nothing of the paddle reaches into the opening.
2. *Dark*: hold the turret in front of a bright lamp. No light comes through.
3. Look at both sides of the turret in a dark room. You should see the glow only from below, and only in *beta light*.

## Put it into the FRAME

It is easiest while a FRAME is being built, before its lower cover goes on.

### 6. Lower the cover

Switch the FRAME off and unplug it. The lower cover is the metal sheet around the gap under the stage. Take out its eight
countersunk screws, unplug the two USB cables at its front right corner, and lower it by about 4 cm.

We have not tried this yet. In the CAD model, one thing is in the way: the end of a threaded rod at the front, behind a plastic
cap.

<img src={require('./img/step06.webp').default} width="640" alt="The lower cover, lowered, opens the gap under the stage" />

### 7. Slide in the turret

Seen from the front, where the camera is, slide the turret in from the left. It lies flat on the plate, and its opening goes
over the hole in the plate.

<img src={require('./img/step07.webp').default} width="640" alt="The turret slides in on the plate. The stage is hidden in this picture" />

### 8. Fasten the foot

Put the T-nut into the groove of the profile. Push the foot against the profile and fix it with the M3 × 10.

Then lead the wires out and put the cover back on. The cover has no hole for the wires on this side yet, so make sure it does
not pinch them.

<img src={require('./img/step08.webp').default} width="640" alt="The foot and the profile, cut open and seen from above" />

## Test it in the microscope

1. *Open*: the picture looks the same as before.
2. *Dark*: take one picture with the lamp on and one with the lamp off. Both look the same.
3. *Beta light*: switch off all lights and take a picture with a long exposure time. You see a smooth ramp from dark to bright.

Now you can [calibrate the camera](./README.md#calibrate-a-camera).
