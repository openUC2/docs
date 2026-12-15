---
title: From lens to projector
sidebar_position: 1
pagination_prev: usage/disc/corebox/index
description: Hold a lens, feel what focal length means, then throw a real, enlarged image of a sample onto the wall — your first optics success.
---

# Tutorial: From lens to projector

*Learning-oriented. Follow along start to finish — by the end you will have projected
a real image onto the wall. About 30 minutes.*

In this tutorial you'll start with the simplest optical instrument there is — a
single lens used as a **magnifying glass** — and end with a working **projector**
that throws an enlarged, upside-down image of a real sample onto the wall.

You don't need to understand the theory first. Just build it and look. (If you get
curious afterwards, [How images form](../explanation/how-images-form.md) explains
what you saw.)

## What you need

From the CoreBox:

- The two **50 mm lens cubes** and the **100 mm lens cube**
- The **−50 mm lens cube** (for one quick experiment)
- The **sample holder cube** with one of the prepared samples
- The **torch** and its holder
- 4 **puzzle base plates**
- Something with small print (this page, a ticket, a coin)

:::note 🖼️ Image placeholder — `projector-parts.jpg`
**TODO (Benedict):** bright flat-lay of exactly these parts, each labelled. Embossed
focal-length numbers on the lens cubes must be readable in the photo.
:::

:::tip Which number is my lens?
Every lens cube has its **focal length printed on the lens holder**: `50`, `100` or
`-50` (millimetres). If you can't see the number, rotate the insert —
[Open and reconfigure a cube](../how-to/open-and-reconfigure-a-cube.md) shows how.
:::

## Step 1 — Use a lens as a magnifying glass

Take one **50 mm lens cube** out of the box. Hold it close to this text and look
through it.

![](../IMAGES/lens.jpg)
*A single lens cube used as a magnifier.*

Now slowly pull the lens away from the page while you keep looking through it.

- Close to the page: the text is **upright and enlarged**. This is the magnifier effect.
- Past about 5 cm (the focal length!): the image gets blurry, then flips **upside-down**.

That flip distance *is* the focal length. You just measured ~50 mm without a ruler.

## Step 2 — Compare the other lenses

Look at the same text through the **100 mm lens** and then the **−50 mm lens**.

![](../IMAGES/lens2.jpg)
*Different focal lengths, different magnification.*

- The 100 mm lens magnifies **less** and flips **further away** — longer focal length.
- The −50 mm lens **never magnifies**: the image is always smaller and upright. A
  diverging lens cannot form a magnified image on its own — but you'll need exactly
  this behaviour later for the [Galilean telescope](./build-a-telescope.md).

## Step 3 — Build the projector

Now we make the image **real** — one you can catch on a wall.

1. Click **two puzzle base plates** together.
2. Put the **sample holder cube** (with a prepared sample, sample centred) on one plate.
   The **clip with the slide faces the torch**, not the lens.
3. Put a **50 mm lens cube** on the other plate.
4. Click two more plates **on top** of the cubes for stability.
5. Point the lens side at a light-coloured wall, **30 to 50 cm away**.

![The finished projector on top of the closed box: torch, sample holder, 50 mm lens, wall](../kurs/img/v2_titel.webp)
*Torch, sample holder, lens, wall. Here the slide carries a hand-drawn face.*

:::tip Which way round does it go?

The **lens** fits either way: both sides have the same shape. The **sample holder** does not.
With the clip towards the torch the slide is about 55 mm from the lens. Turned round it is only
about 45 mm, closer than the focal length, and no image can form on the wall.

:::

## Step 4 — Switch on and focus

Place the torch in its holder directly behind the sample and switch it to its
**brightest constant mode** (press the button repeatedly to skip the blink modes).
Dim the room light if you can.

Now slide the **lens gently back and forth inside its cube** until the image on the
wall snaps into focus. Or leave the lens where it is and move the whole projector: with the
two plates clicked together the image should be sharp at about **50 cm** from the wall, 9× enlarged.

You should see the sample **enlarged, sharp — and upside-down.**

**You did it.** That picture on the wall is a **real image**: actual light rays from
the sample, re-sorted by the lens so they meet again on the wall. A cinema projector
is exactly this, just with a stronger lamp.

## Try this: predict the image with one formula

Measure the distance sample→lens ($g$) and lens→wall ($b$). The lens equation says

$$\frac{1}{f} = \frac{1}{g} + \frac{1}{b}$$

With the 50 mm lens ($f = 50\,\text{mm}$):

| sample→lens $g$ | predicted lens→wall $b$ | magnification $M = b/g$ |
|---|---|---|
| 60 mm | 300 mm | 5× |
| 75 mm | 150 mm | 2× |
| 100 mm | 100 mm | 1× |

Move the setup, refocus, measure again — the numbers really do come out. When the
image is sharp, you have *measured* the lens equation.

## What's next?

- **Why is the image upside-down?** → [How images form](../explanation/how-images-form.md)
- **Measure a focal length properly** → [Measure a focal length](../how-to/measure-a-focal-length.md)
- **Ready for two lenses?** → [Build a telescope](./build-a-telescope.md)
