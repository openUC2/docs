---
sidebar_position: 13
sidebar_label: Resin printer
---

# Resin printer: print through the FRAME's objective

**Status (December 2026):** revision B designed and checked in the CAD model. Not printed or tested yet.

The FRAME can already print small parts with its UV projector. ImSwitch shows one layer after the other through the
objective into a drop of resin on a slide: see
[3D printing with the DMD](../../../usage/pro/frame/guides/day-2/dmd-3d-print/README.md). There the light passes
through the whole drop, so only flat parts work.

This add-on turns the FRAME into a small resin printer that works like a real one. The light comes from below through
a clear film, only a thin layer of resin lies above it, and the part grows upside down on a platform that lifts after
every layer. So the part can have overhangs and hollow spaces.

![The add-on on the FRAME, cut open: the vat sits on the objective mount, the platform hangs from a bar in the stage](./img/hero.webp)

## At a glance

| what | value |
| --- | --- |
| Fits | FRAME revision FR120, with the UV projector (Anycubic Photon Ultra engine) in the drawer |
| Objective | the 4x; the second objective and its holder come out |
| Pixel in the resin | about 2 µm |
| Largest part | one field of the projector, about 2 × 1 mm, and up to about 6 mm tall |
| Resin | about 5 ml in a vat 45 mm wide |
| Floor of the vat | FEP film, 0.127 mm, as in resin printers |
| Build surface | a round coverslip, 15 mm |
| Stage while the vat is in | no homing; X and Y within ±7 mm |
| Printed parts | seven, in PETG or ASA on an FDM printer |

## How it works

![Cross-sections through the add-on. The purple cone is the UV light from the projector](./img/section.webp)

- **Vat and objective on one mount.** The film has to stay in focus while the part moves away from it. On the FRAME
  the objective stays where it is and the sample plate moves. So the vat belongs to the objective, and the platform to
  the plate. A printed foot takes the second objective's place on the kinematic objective mount and carries a dish over
  the 4x. The vat is screwed onto the dish. Vat and objective come out together and go back to the same place.
- **Focus by turning the 4x in its thread.** The film lies about 0.5 mm above the focus of the screwed-in objective:
  three quarters of a turn.
- **A tight, clear floor.** A ring with twelve screws pulls the FEP film tight over a lip of the vat.
- **A platform on ball magnets.** The coverslip is glued under a stamp. The stamp stands on three 5 mm ball magnets,
  glued onto the ends of three M3 screws. Each ball sits in a groove between two steel pins: a kinematic mount that the
  magnets hold down. Three knobs on the screws set the height and the tilt of the coverslip, half a millimetre per
  turn, like levelling the build plate of a resin printer. If the platform presses too hard, it lifts off its balls
  instead of breaking the film.
- **A bar in the well-plate holder's place.** The bar has the outline of the well-plate holder (170 × 130 mm) and goes
  into the same recess of the stage, with four screws. The FRAME's own Z lifts the platform: no motor is added.
- **Resin stays out of the FRAME.** The dish under the vat is closed by a glass window and holds three times the resin
  if the film breaks.

## The parts

![All parts, from the objective mount at the bottom to the knobs at the top](./img/exploded.webp)

| part | what it does |
| --- | --- |
| Foot | takes the second objective's place on the objective mount and carries the dish |
| Dish | glass window over the 4x; catches the resin if the film breaks |
| Vat | the pool for the resin |
| Clamp ring | pulls the film over the vat's lip |
| Bar | sits in the well-plate holder's place and carries the platform |
| Stamp | carries the coverslip and stands on the three ball magnets |
| Knobs (3) | set the height and the tilt of the coverslip |

You also need screws and heat-set inserts, a piece of FEP film, three 5 mm ball magnets, six hardened steel pins (they
must be magnetic, so stainless pins do not work), a glass disc of 15 mm for the window, and coverslips.

## How a print will go

1. Home the FRAME, choose the 4x and take out the sample and the well-plate holder. From here on, until the vat is out
   again: no homing, and X and Y within ±7 mm.
2. Lift the objective mount out. Replace the second objective by the foot, screw on the dish and the vat, and set the
   mount back.
3. Focus: lay a piece of paper, coloured with a yellow highlighter, on the film. Show a picture on the projector and
   turn the 4x until it is sharp in the camera.
4. Screw in the bar and slide in the stamp. Lower Z to 0.2 mm above its lower limit and level the coverslip on the film
   with the knobs.
5. Pour in the resin. Print with *Next layer* set to *Z − dz*: the plate lifts, and the part grows upside down.
6. Lift the stamp off its magnets and pull it out to the front. Wash and cure the part on the coverslip.

:::caution UV light and resin
Never look into the projector, the objective or the beam. Wear gloves and UV glasses, and keep the resin away from the
light of the room.
:::

The *DMD 3D Print* app does not lift the part off the film between two layers yet. That is the next step in the
software.

## Why it looks like this

| choice | reason |
| --- | --- |
| Vat on the objective mount, not on the stage | the film must stay in focus: the objective does not move, the plate does |
| Focus in the objective's thread | no extra mechanism, and the film is square to the objective by construction |
| Ball magnets on steel pins | the platform comes back to the same place, and it gives way instead of breaking the film |
| The well-plate holder's outline | the stage's recess centres the bar; nothing new is needed on the FRAME |
| A coverslip as build surface | flat, cheap and easy to replace; it is clear, so the lamp above still lights the part |

## What we checked

In the CAD model:

- No part touches another where it should not: over the whole Z range, with the stage 7 mm off in X and Y in all four
  directions, while the platform is lifted out, and with the 4x screwed out to its highest focus.
- 82 design checks: clearances, focus range, the cone of light, the tension of the film, screw lengths and stiffness.
  Pressed with 10 N, the vat's support gives about 20 µm.

Estimated, not measured: peeling a layer of 3 × 3 mm off the film takes well under 1 N. The objective mount would
only lift at about 9 N.

## Next steps

- [ ] Measure the length and the thread of the 4x objective before printing the foot.
- [ ] Print and assemble the parts, and test the vat for leaks.
- [ ] Teach the *DMD 3D Print* app to lift the part off the film after each layer (about 1 mm up and back).
- [ ] Measure the forces of the magnets.
- [ ] Find out how long PETG stands the resin and isopropanol.
- [ ] Check whether the resin holds on the coverslip, or whether the glass needs a primer.
- [ ] Print the first parts with overhangs.

## Files

The CAD files, print files and design notes are in the private repository `openuc2-frame-opm`, in the folder
`resin_printer` (assembly `ASS - 9725 - FRMRESPRT - V04 - B`). The pictures on this page come from the same CAD model.

The projector runs on openUC2's
[Photon Ultra DMD driver](https://github.com/openUC2/openUC2-Photon-Ultra-DLP-Driver). Its board and its driver for
the projector's controller come from the open-hardware [openMLA](https://github.com/openMLA) project
([photon-ultra-controller](https://github.com/openMLA/photon-ultra-controller)). The same projector also does
[optical-sectioning structured illumination](../../examples/os-sim/tutorial.md).

Questions or ideas? Write to [support@openuc2.com](mailto:support@openuc2.com).
