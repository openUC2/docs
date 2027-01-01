---
sidebar_label: Calibrate an objective
sidebar_position: 10
---

# Objective calibration

After this calibration the structure that you look at stays centered and in focus when you change the objective, and ImSwitch knows how far each lens may go towards the sample.

## When to do this

Calibrate after any mechanical work on the objective holder, for example after you exchanged an objective. Do it as well when you notice that the structure is no longer centered or in focus after a change of the objective.

There are two ways. The app **FRAME Calibration** measures everything by itself with the calibration slide: positions and focus of both lenses, the pixel size, and the direction in which Z leads to the sample. This page describes the other way, by hand with any slide, and explains the values.

## The page of the objectives {#page}

Open the app **Objective Controller**, or the tab with the same name in **FRAME Settings**.

![The page Objectives with the turret on the left and the live picture with its buttons on the right](./objectives-page.png)

At the top it shows the lens that is in the light path, next to the live picture with buttons for the turret (A) and the focus (Z). Below that is the [Z limit](#z-limit). One card per lens follows, with everything that ImSwitch has stored about it.

![The card of a lens](./objectives-card.png)

Fill in the upper part of the card first when a lens is new. The working distance is printed on the lens as "WD". **Choose from the lens list…** fills in the typical values of common lenses, which you compare with the print on yours. With [stickers on the lenses](../objective-stickers/README.md) the overview camera reads which lens it is. The calibration itself is about the two stored positions below: the height at which the lens is in focus, and the position of the turret that brings it into the light path.

## Calibrate by hand {#by-hand}

Take a slide with a structure that you recognize at every magnification, and put it into one of the places for slides.

1. Change to the lens with the lower magnification with the buttons under the turret. Move to the structure, center it and focus.
2. On the card of this lens press **Use current** next to **In focus at Z**. A window shows the value that will be stored; confirm it.
3. Change to the other lens. ImSwitch moves Z away from the sample, turns the turret and goes to the focus that is stored for this lens. Focus the structure.
4. If the structure is not centered in X, center it by moving **only the turret (A)**, not X or Y.
5. On the card of this lens press **Use current** next to **In focus at Z** and next to **In the beam at A**.
6. Change back and forth once. The structure should stay in focus and centered in X.

If the picture jumps in Y, that is a small mechanical tilt between the X axis and the turret. This procedure cannot remove it. The FRAME calibration measures the shift, and ImSwitch then moves the stage by the same amount at every change of the lens; the card shows it as **Picture shifted against slot 1**.

If Z stops before the picture is sharp in step 3, go on [as described below](#stored-focus).

## The Z limit {#z-limit}

A lens with a high magnification has a working distance of about one millimetre, and Z brings both lenses closer to the sample at the same time. ImSwitch therefore works out one limit for Z from the values on both cards. The lens that would touch the sample first sets it, and its card says so.

![The Z limit with the distance of both lenses to the sample](./objectives-z-limit.png)

Every move is checked before it starts, no matter whether it comes from a button, a scan or a script. A move that would go too far is refused, and the message has a button that leads to this page. A lens may go past its stored focus by half of its working distance, or by 0.3 mm as long as no working distance is entered.

The limit needs a stored focus and the direction of Z that leads to the sample. While one of them is missing, the page says what is missing, and nothing protects the lenses until then.

A new sample can lie higher or lower than the one before. Press **Another sample is in** when you have exchanged it; the button is in the section **The sample** at the bottom of the page. ImSwitch then learns the new height from every autofocus and every focus map. If the sample lies higher than the one before, tell ImSwitch yourself: focus with the lower magnification and press **The sample is in focus here**.

:::warning
ImSwitch knows the sample only from these measurements. A thicker slide that it was not told about can still be touched. The game controller is not limited at all, because it talks to the motors directly.
:::

All the rules, the settings for the sample holder and what the protection cannot do are in [How the lens protection works](../../../explanations/lens-protection/README.md).

## Z stops before the picture is sharp {#stored-focus}

This happens when a sample lies higher than the one before, or after a lens was exchanged: the limit still belongs to the old focus. You do not have to switch the protection off for it.

![The row Stored focus under the live picture](./objectives-stored-focus.png)

Use the row **Stored focus** under the live picture. Each press moves Z by 10 or 100 µm and takes the stored focus of this lens and the Z limit along. Watch the picture and the lens itself while you do that, and press **Use current** as soon as the picture is sharp. The buttons work once Z is within 100 µm of the stored focus, and they stop where the other lens or the sample holder would come too close.

## After switching the microscope on {#home-z}

The motors do not notice when an axis is moved while the power is off. Until Z was homed nobody knows how close the lenses are to the sample. The page shows a yellow note in that case. Z then only moves away from the sample, and the turret does not turn.

Press **Home Z** in this note. Z drives to its home switch, away from the sample, and counts from there again. Make sure that nothing is in its way.

## Related

- [Pixel-size calibration](../calibrate-pixel-size/README.md)
- [Change the objective](../../../tutorials/day-2/reconfigure/change-objective.md)
- [Homing](../homing/README.md)
