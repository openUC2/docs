---
sidebar_position: 1
sidebar_label: Build it
---

# Build the relay scope

How to print, buy and assemble revision D. What the parts do is explained on the [design page](./README.md).

![All parts of the relay scope, pulled apart and numbered](./img/exploded.webp)

| no. | part | no. | part | no. | part |
| --- | --- | --- | --- | --- | --- |
| 1 | camera | 8 | head | 15 | belt |
| 2 | camera adapter | 9 | slider | 16 | pulley |
| 3 | lens 2 | 10 | slide carrier | 17 | motor |
| 4 | lock ring | 11 | slide and foam pad | 18 | motor sled |
| 5 | tube | 12 | lid | 19 | motor housing |
| 6 | lens 1 | 13 | light valve | 20 | Raspberry Pi |
| 7 | belt ring | 14 | climate sensor and its cover | 21 | Pi pod |

## Before you print

:::warning The tube has a light leak
The newest Inventor file of the tube (`PRT - 9537 - RLYTUBE - V04 - D.ipt`, 9 December) lets light in. Its two channels for
the belt are 25 mm deep, but the motor housing covers only the first 23.5 mm. Two slots of about 7 × 1.5 mm stay open.

Do one of these:

- In Inventor, make the channels at most 21.5 mm deep and export the STL file again.
- Print the STL file of 8 December. Its channels are short enough.
:::

## Print

Print everything in black. The files are in the private repository `openuc2-macroscope`: the tube, the belt ring, the pulley,
the sled and the motor housing in `rev_d/INVENTOR`, all others in `rev_c/INVENTOR/PRINT`.

Try the lens mount first: print the small test ring `PRT - 9542` (folder `INVENTOR`) and turn a lens into it. The head and the
camera adapter have the same mount.

### Filament (FDM)

| | part | file | how to print |
| --- | --- | --- | --- |
| <img src={require('./img/part-tube.webp').default} width="110" style={{minWidth: 70}} alt="Tube" /> | tube | `PRT - 9537 - D` | standing |
| <img src={require('./img/part-lid.webp').default} width="110" style={{minWidth: 70}} alt="Lid" /> | lid | `PRT - 9524 - C` | |
| <img src={require('./img/part-th-cover.webp').default} width="110" style={{minWidth: 70}} alt="Sensor cover" /> | sensor cover | `PRT - 9544` | |
| <img src={require('./img/part-housing.webp').default} width="110" style={{minWidth: 70}} alt="Motor housing" /> | motor housing | `PRT - 9546` | open side down |
| <img src={require('./img/part-pod.webp').default} width="110" style={{minWidth: 70}} alt="Pi pod" /> | Pi pod | `PRT - 9539 - C` | |
| <img src={require('./img/part-stand.webp').default} width="110" style={{minWidth: 70}} alt="Dock" /> | dock, only for standing upright | `PRT - 9526 - B` | |

### Resin (SLA)

| | part | file |
| --- | --- | --- |
| <img src={require('./img/part-head.webp').default} width="110" style={{minWidth: 70}} alt="Head" /> | head | `PRT - 9523 - C` |
| <img src={require('./img/part-carrier.webp').default} width="110" style={{minWidth: 70}} alt="Slide carrier" /> | slide carrier | `PRT - 9538 - C` |
| <img src={require('./img/part-adapter.webp').default} width="110" style={{minWidth: 70}} alt="Camera adapter" /> | camera adapter | `PRT - 9525 - C` |
| <img src={require('./img/part-slider.webp').default} width="110" style={{minWidth: 70}} alt="Slider" /> | slider | `PRT - 9531 - C` |
| <img src={require('./img/part-belt-ring.webp').default} width="110" style={{minWidth: 70}} alt="Belt ring" /> | belt ring | `PRT - 9527 - D` |
| <img src={require('./img/part-pulley.webp').default} width="110" style={{minWidth: 70}} alt="Pulley" /> | pulley | `PRT - 9545` |
| <img src={require('./img/part-sled.webp').default} width="110" style={{minWidth: 70}} alt="Motor sled" /> | motor sled | `PRT - 9547` |
| <img src={require('./img/part-lock-ring.webp').default} width="110" style={{minWidth: 70}} alt="Lock ring" /> | lock ring | `PRT - 9530 - B` |
| <img src={require('./img/part-valve.webp').default} width="110" style={{minWidth: 70}} alt="Light valve" /> | light valve | `PRT - 9541` |

Revision C also has a crown ring (9527-B), a pinion (9528), a knob (9529), a plug (9540) and an older tube (9537-C). You do not
need them any more.

## Buy

### Optics and electronics

| what | count |
| --- | --- |
| 7Artisans 50 mm f/0.95, Sony E mount | 2 |
| ToupTek MTR3CMOS camera with its 12 V supply | 1 |
| Raspberry Pi 5 with Active Cooler and 5 V / 5 A supply | 1 |
| USB 3 cable, about 0.3 m | 1 |
| N20 gear motor with a 3 mm D shaft (GA12-N20), for example 1:298 for 6 V | 1 |
| Motor driver board, for example with a DRV8833 | 1 |
| GT2 belt, closed, 250 mm long and 6 mm wide: [Olimex](https://www.digikey.co.uk/en/products/detail/olimex-ltd/GT2-BELT250-6MM/22078270) or [Gates](https://www.motion.com/products/sku/05694842) | 1 |
| Climate sensor (temperature and humidity): Adafruit STEMMA QT board with an SHT40, SHT45 or AHT20, with cable | 1 |
| LED, 5 mm, with a resistor | 1 |
| Sealed tritium vial, up to 2.5 mm thick and 23 mm long | 1 |

Tritium is radioactive. Buy only a sealed vial, never open it, and check the rules of your country and your lab.

### Screws and small parts

| what | count | where |
| --- | --- | --- |
| M3 × 55 cylinder head screw | 4 | tube to camera |
| M3 × 25 cylinder head screw | 4 | slide carrier and head to tube |
| M3 × 20 cylinder head screw | 4 | hold the head until step 12 |
| M3 × 10 cylinder head screw | 6 | motor housing (4), belt tension, stop of the slider |
| M3 nut | 1 | stop of the slider |
| M3 × 30 cylinder head screw | 4 | Pi pod, see [step 14](#14-mount-the-raspberry-pi) |
| M2.5 × 12 cylinder head screw | 4 | adapter to camera |
| M2 × 5 cylinder head screw | 2 | sensor cover |
| M2 × 4 cylinder head screw | 1 | light valve |
| M2 × 3 grub screw | 5 | belt ring (3), lock ring (2) |
| M3 thread insert, 5.7 mm long | 9 | tube (8), motor sled (1) |
| Magnet, 8 × 3 mm | 4 | lid (2), slide carrier (2) |
| Magnet, 5 × 2 mm | 4 | slider (3), head (1) |
| Rubber foot, 10 × 2.5 mm | 4 | tube |
| Black felt, self-adhesive, 1.5 mm | | slider, motor housing |
| Black foam (EVA), 3 mm | 75 × 25 mm | lid |
| Black silicone, glue | | |

You also need a soldering iron and hex keys. The 2.5 mm key must be at least 100 mm long.

The camera needs M3 threads in the four holes in its corners. We cut them into our camera.

## Assemble

In the pictures, grey parts are already in place. You add the **green** parts (printed) and the **blue** parts (bought).

### 1. Put in the thread inserts

Melt eight M3 inserts into the tube: four at the top, four at the side for the motor housing. Glue one M3 insert into the sled,
because resin does not melt.

<img src={require('./img/step01.webp').default} width="640" alt="Where the thread inserts go" />

### 2. Screw the adapter onto the camera

Take the C-mount plate off the camera. From now on the sensor is open, so keep dust away. Fix the adapter with four M2.5 × 12.

<img src={require('./img/step02.webp').default} width="640" alt="The adapter on the camera" />

### 3. Mount lens 2

Set the lens to f/0.95 and to infinity, and turn it into the adapter until it stops. Push the lock ring over it, onto the focus
ring, about 12 mm above the flange of the lens. Hold the tube over the lens to see where its slot is, and turn the key of the
lock ring there. Then tighten the two grub screws.

<img src={require('./img/step03.webp').default} width="640" alt="Lens 2 and the lock ring" />

### 4. Lower the tube over the lens

The key of the lock ring slides into the slot in the tube. Now lens 2 cannot turn and stays at infinity.

<img src={require('./img/step04.webp').default} width="640" alt="The tube goes over lens 2" />

### 5. Screw the tube to the camera

Drop four M3 × 55 into the holes in the corners and tighten them with the long hex key. They go through the adapter into the
camera.

<img src={require('./img/step05.webp').default} width="640" alt="The four long screws, with the tube cut open" />

### 6. Mount lens 1

Set the lens to f/0.95. Push the belt ring onto its focus ring, so that its edge is 10.6 mm away from the flange of the lens,
and tighten the three grub screws. Then turn the lens into the head until it stops.

<img src={require('./img/step06.webp').default} width="640" alt="Lens 1 with the belt ring goes into the head" />

### 7. Put the head on the tube

Lay the belt around the belt ring, teeth inwards. Lower the head: both sides of the belt slide into the two open channels. Fix
the head for now with four M3 × 20. They come out again in step 12.

<img src={require('./img/step07.webp').default} width="640" alt="The head with lens 1 and the belt goes onto the tube" />

### 8. Put the motor into its housing

Solder two wires to the motor. Push it into the sled from below. Press the pulley onto the shaft, with 0.5 mm of air above the
sled. Slide the sled onto the rails in the housing, lead the wires out through the hole in the floor, and turn the pull screw in
a little.

<img src={require('./img/step08.webp').default} width="640" alt="Motor, sled and pulley go into the housing" />

### 9. Mount the motor housing

Stick the felt onto the rim of the housing. Lay the belt around the pulley and fix the housing with four M3 × 10. Turn the pull
screw until the belt is tight. Close the hole around the wires with black silicone.

<img src={require('./img/step09.webp').default} width="640" alt="The motor housing goes onto the tube" />

### 10. Prepare the slider

Stick felt into the pockets at both ends of the channel. Glue one magnet into the channel and three into the underside of the
plate. Check first that the one in the channel attracts all three. Push the tritium vial into the hole in the long side of the
plate and close the hole with glue.

<img src={require('./img/step10.webp').default} width="640" alt="Felt and magnets of the slider" />

### 11. Push in the slider

Push the plate in from the side opposite the motor, with the marks on top. Then fit the stop screw and its nut, so the plate
cannot come out again.

<img src={require('./img/step11.webp').default} width="640" alt="The slider in the head" />

### 12. Screw on the slide carrier

Stick two felt strips under its edges, where the slider passes. Take the four M3 × 20 out of the head. Put
the carrier on and fix carrier and head together with four M3 × 25. Then glue in two magnets.

<img src={require('./img/step12.webp').default} width="640" alt="The slide carrier on the head" />

### 13. Fill the lid

- **Magnets:** check that they attract the ones in the carrier, then glue them in.
- **Light valve:** push it in and secure it with an M2 × 4. It is open when its slot points at the LED.
- **LED:** push it in until it touches the valve, pull it back by 1 mm so that the valve can turn, and glue it.
- **Climate sensor:** switch off the power LED on its board (cut the jumper or cover the LED), so that it does not light up the
  sample. Screw the cover on with two M2 × 5.
- **Foam:** cut it to 75 × 25 mm with a hole of 22 mm and stick it under the lid.

<img src={require('./img/step13.webp').default} width="640" alt="The parts of the lid" />

### 14. Mount the Raspberry Pi

Set the Pi with its cooler on the four posts, plug in the cables, and fix the pod and the Pi with four screws.

The right screws are still open. The pod and the tube are made for M3 × 30, but the holes in the Pi are only 2.7 mm wide.

<img src={require('./img/step14.webp').default} width="640" alt="The Raspberry Pi and its pod" />

### 15. Add the feet

Stick four rubber feet into the round pockets opposite the Pi. To let the scope stand upright, put its camera end into the dock.

<img src={require('./img/step15.webp').default} width="640" alt="Rubber feet and dock" />

## Test it for light leaks

1. Put the lid on without a sample, close the light valve and set the slider to *bright*.
2. Take a long picture in a bright room.
3. Take the same picture in a dark room.

Both must look the same. If the first one is brighter, cover one joint after the other with black tape until you find the leak.

## Take the head off again

1. Take off the lid.
2. Loosen the pull screw, take off the motor housing and lift the belt off the pulley.
3. Remove the four M3 × 25, take off the slide carrier and lift the head with lens 1.
