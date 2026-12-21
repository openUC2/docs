---
title: What is behind it?
sidebar_label: What is behind it?
sidebar_position: 8
description: Interference, polarisation, interferometers, the quantum eraser, BB84 and NV centres explained briefly. For everyone who wants to know exactly.
---

# What is behind it?

You have already seen it all: stripes, a spot that comes back, rings that move. Here you can read why.

## Stripes

![Two waves in step add up to a tall wave, two waves out of step cancel each other](./img/h_wellen.webp)

Light is a wave. Where two waves arrive in step, they add up, and it becomes bright. Where one is just going up while the other one is going down, they cancel, and it becomes dark.

Behind the double slit from [experiment 1](./1-slits.md), the two ways to a point on the wall are usually not the same length. If the difference is exactly one wavelength (or two, or three …), the waves are in step again. This gives the distance between two bright stripes:

$$
\Delta y = \frac{\lambda \cdot L}{d}
$$

*λ* is the wavelength (520 nm), *L* the distance to the wall and *d* the distance between the slits. If the stripes are 5.2 mm apart at 1.5 m, the slits are 0.15 mm apart. The closer the slits, the wider the stripes. That's why the dots of the grating are so far apart.

## Filters

![Three filters at 0, 45 and 90 degrees: the arrow turns with every filter and gets shorter](./img/h_polfilter.webp)

Picture the light as an arrow that shows which way it swings. A filter only lets through the part that points in its own direction (green). The rest is gone. Behind the filter the light swings in the direction of the filter. For the brightness this gives **Malus's law**. *α* is the angle between light and filter:

$$
I = I_0 \cdot \cos^2 \alpha
$$

At 0° everything passes, at 90° nothing. At 45° half of the light passes. With the filter in the middle, as in [experiment 2](./2-polarisation.md), this happens twice: ½ · ½ = ¼. Without it, cos² 90° is 0, and it stays dark.

## Rings

<div className="gross">

![Michelson interferometer, opened: yellow to the right mirror, orange to the front mirror, both together to the screen](./img/q3_licht.webp)

</div>

In the Michelson interferometer from [experiment 3](./3-michelson.md) the splitter lets half of the light pass (yellow) and sends the other half to the side (orange). Both come back and go to the screen together.

If one mirror moves by the distance *s*, the light has to go there and back, so its way becomes 2 *s* longer. From bright to bright takes one wavelength. That makes:

$$
s = \frac{\lambda}{2} = \frac{520\ \text{nm}}{2} = 260\ \text{nm}
$$

You see rings because the lens makes the beam spread out. Light at the edge of the spot has gone a slightly different way than light in the middle. If the mirrors are tilted a little against each other, you see a piece from the edge of the rings, and that looks like stripes.

Both mirrors have to stand at the same distance because the light of a simple laser diode only stays in step with itself over a limited length. If the two ways differ by more than that, the stripes disappear.

## Two ways

<div className="gross">

![Mach-Zehnder interferometer, opened: the yellow and the orange way meet at the second splitter](./img/q4_licht.webp)

</div>

At the second splitter of the Mach-Zehnder interferometer from [experiment 4](./4-mach-zehnder.md), the two ways mix and go to two exits. When light is reflected at a splitter, its wave is shifted a little against the light that passes. For one exit the shifts add up differently than for the other one. If the waves are in step at one exit, they are exactly out of step at the other.

This has to be so, because energy doesn't get lost. What is missing on one screen arrives on the other.

## Eraser

Two waves can only cancel each other if they swing in the same direction. In [experiment 5](./5-quantum-eraser.md) you gave one way upright light and the other one sideways light. These two can't cancel: both are there at the same time, and the stripes are gone.

A filter at 45° lets a part of both through, and turns both into the same direction. From then on they can cancel again.

With single photons you say it like this: as long as it is possible in principle to find out which way was taken, there is no interference. The polarisation is such a piece of information, and the third filter destroys it.

## Key

With matching settings in [experiment 6](./6-secret-key.md) the angle between Alice and Bob is 0° or 90°. According to Malus's law everything gets through or nothing. With different settings it is always 45°, so half and half.

If Eve measures every round with a randomly chosen setting, she is wrong in half of them. In half of these cases, Bob then gets the wrong number although his setting was right. So a quarter of the key is wrong. That can't be overlooked.

## Diamond

<div className="gross">

![ODMR build, opened: yellow to the diamond, red through the colour splitter to the sensor](./img/q7_licht.webp)

</div>

In [experiment 7](./7-diamond.md) the laser light (yellow line) goes over the mirror, the colour splitter and the lens to the diamond. The diamond answers with red light. The lens collects it, the colour splitter lets red pass, and the sensor measures how much arrives.

In the NV centre there are electrons that behave like a tiny compass needle: they have a **spin**. It has three states, called 0, +1 and −1. Green light brings the spin into state 0, and in this state the NV centre glows brightly. A microwave of exactly 2.87 GHz tips it into +1 or −1, where it glows a little less. So if you change the frequency and the red light gets weaker, you have hit the right one.

Without a magnet, +1 and −1 need the same frequency. In a magnetic field one becomes easier to reach and the other one harder, and the dip splits in two. This is the **Zeeman effect**. Each dip moves by 28 MHz per millitesla.

## Read more

Our own pages go into more detail on the [Michelson](../02_MichelsonInterferometer/README.md) and the [Mach-Zehnder interferometer](../03_MachZehnderInterferometer/03_mach-zehnder_interferometer.md), on [polarisation](../05_DiscoveryPolarization/Readme.md) and on [ODMR](../09_ODMR/README.md).

In German there are the [instructions by Quantum MiniLabs](https://quantumminilabs.de/anleitungen/) and the [school experiments by O3Q](https://o3q.de/moegliche-experimente/). And if you are curious how low-cost quantum experiments for schools are developed, read [Haverkamp et al., EPJ Quantum Technology 12, 27 (2025)](https://doi.org/10.1140/epjqt/s40507-025-00326-5).
