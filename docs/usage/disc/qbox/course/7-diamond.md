---
title: "Experiment 7: The diamond that feels magnets"
sidebar_label: 7 - The diamond that feels magnets
sidebar_position: 7
description: A tiny diamond glows red and gets darker at exactly one microwave frequency. A magnet splits it in two. This is ODMR.
---

# 7 - The diamond that feels magnets

![The finished build: laser and mirror at the back, colour splitter, lens and diamond in the middle, control cube at the front right](./img/q7_titel.webp)

On the small green board there are diamonds, smaller than a grain of salt. You shine green light on them and they glow red. Then you switch on a microwave, and they tell you how strong your magnet is.

This takes about 90 minutes and works best in threes. One adjustable mirror has to stand at 45°. You also need a computer or an Android phone.

## What you need

<div className="teile">

- ![Base plate](./img/t_platte.webp) **1 ×** base plate
- ![Laser cube](./img/t_laser.webp) **1 ×** laser
- ![Adjustable mirror](./img/t_spiegel_kin.webp) **1 ×** adjustable mirror, at 45°
- ![Dichroic splitter](./img/t_dichro.webp) **1 ×** colour splitter (dichroic)
- ![Lens cube](./img/t_linse.webp) **1 ×** lens
- ![Stage with diamond](./img/t_diamant.webp) **1 ×** diamond on the stage
- ![Sensor and control cube](./img/t_sensor.webp) **1 ×** light sensor and control cube
- ![Red filter](./img/t_rotfilter.webp) **1 ×** red filter
- ![Magnet cube](./img/t_magnet.webp) **1 ×** magnet

</div>

Plus the thin gold-coloured cable (SMA), the sensor cable and the USB-C cable.

:::danger Laser and magnet

Never look into the beam. Look at the diamond only from above and through the red filter. [All rules](./0-lets-go.md#the-laser)

The magnet is strong. Keep it away from pacemakers and other implants, and also from bank cards and phones. Never swallow magnets.

:::

## Build

<div className="schritte">

1. ![Laser and mirror in the back row](./img/q7_1.webp)

   **Laser** in the back row, third place. The **mirror** next to it sends the light to the front.

2. ![The colour splitter sends the green light to the left](./img/q7_2.webp)

   The **colour splitter** goes into the second row, its red window facing right. The green light must run **to the left**. Does it go to the right? Then turn the cube upside down.

3. ![The lens goes to the left of the colour splitter](./img/q7_3.webp)

   The **lens** to its left. Move a piece of paper to and fro in front of it. Where is the spot smallest? That is where the diamond has to go.

4. ![The stage with the diamond at the front left](./img/q7_4.webp)

   The **stage** at the front left. Its arm holds the board with the diamonds in the light. Turn the knobs until the green spot hits one of the dark dots.

5. ![Sensor to the right of the colour splitter, control cube in front of it, two cables](./img/q7_5.webp)

   The **sensor** to the right of the colour splitter, its lens facing the red window. The **control cube** in front of it. Plug in both cables: sensor cable and gold-coloured cable to the diamond.

</div>

## Find the red glow

Darken the room and switch the laser on. Now look at the diamond from above through the **red filter**. The filter swallows the green light. If something glows red, that is the diamond. Turn the knobs of the stage until it glows as brightly as possible.

## Connect the computer

Connect the control cube to the computer with the USB-C cable. Open the [measuring app](https://youseetoo.github.io/odmr) in Chrome or Edge and click on **Connect device**. On an Android phone, use the **ODMR** tab in [UC2 Control](https://github.com/youseetoo/UC2Control/releases/latest). If there is no device in the list, the control cube needs its [firmware](../09_ODMR/en/04_qBox_ODMR_ENG.md) first.

Then go to **Alignment** and turn the knobs of the stage until the value is as high as possible.

## Measure

Go to **Frequency Sweep** and measure from 2.77 to 2.97 GHz. This takes a while: the app slowly changes the microwave and notes how brightly the diamond glows. Save the curve. Then comes the magnet.

<div className="schritte">

6. ![The magnet cube goes behind the stage](./img/q7_6.webp)

   Put the **magnet** behind the diamond. Measure again. Then push the magnet closer with its slider and measure once more.

</div>

At which frequency does the diamond get darker? What does the magnet do to the curve, and what changes when it comes closer?

<details>
<summary>Solution</summary>

<div className="paar">

![Curve without a magnet: one dip at 2.87 GHz](./img/q7_kurve.webp)

![Curve with a magnet: two dips, one to the left and one to the right of 2.87 GHz](./img/q7_kurve_magnet.webp)

</div>

*On the left without a magnet, on the right with one. These curves are drawn, not measured. Yours will be noisier and may have more dips.*

At 2.87 GHz the red glow becomes a few per cent weaker. With the magnet, two dips appear, one on each side. The closer the magnet, the further apart the dips.

</details>

## How strong is your magnet?

Measure how far apart the two dips are. 56 MHz mean 1 millitesla:

$$
B \approx \frac{\Delta f}{56\ \text{MHz}} \cdot 1\ \text{mT}
$$

If the dips are at 2.835 and 2.905 GHz, for example, they are 70 MHz apart. That makes about 1.25 mT, 25 times the Earth's magnetic field. The formula holds if the field points along the right direction in the crystal. Otherwise the value comes out too small.

Now move the magnet in steps of 2 mm and draw field against distance. What changes if you turn the magnet around? And does the curve notice a screwdriver or a pair of scissors close to the diamond?

## What it's called

The method is called **ODMR**: optically detected magnetic resonance. In the diamond, a nitrogen atom sits where a carbon atom should be, and the place next to it is empty. This is an **NV centre** (nitrogen, vacancy). It behaves like a single atom trapped in the crystal, at room temperature.

You have built a **quantum sensor**. Such sensors are meant to measure the magnetic fields of nerves and find faults in computer chips.

## If it doesn't work

If there is no red glow, the spot doesn't hit a diamond. Try the next dark dot, then change the distance to the lens. If the sensor shows a high value but nothing changes, green light or room light reaches it. Check that the red window of the colour splitter faces the sensor, and darken the room.

If the curve is only noise, first make the red light as bright as possible, then measure more slowly or several times. And if there is no dip at 2.87 GHz, look at the gold-coloured cable: it has to be screwed on firmly at both ends.

The long version with theory, photos and all settings is in the [ODMR experiment](../09_ODMR/en/04_qBox_ODMR_ENG.md) and in the [introduction to NV centres](../09_ODMR/en/03_qBox_ODMR_INTRO_ENG.md), also [in German](../09_ODMR/de/04_qBox_ODMR_GER_neu.md). The short one is in [What is behind it?](./8-what-is-behind-it.md#diamond)
