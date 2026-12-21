---
title: Style of these docs
sidebar_position: 1
description: How a page of the openUC2 docs looks and reads, with every element you can use.
---

# Style of these docs

All pages share one style. It comes from our [brand guidelines](./brand-guidelines/brand-guidelines.md) and from openuc2.com: Objectivity as typeface, blue for titles and links, green to mark one thing, square edges like our cubes. Everything is set in `src/css/openuc2.css`. You write plain Markdown and don't need any styling of your own.

A page should look like a good printed manual. Text and pictures do the work, thin lines separate things, and loud colour is kept for safety.

## Writing

Write in whole sentences and let them carry the page. At least half of the words should be normal text; only reference pages may have less. Say what the reader does and what happens then, in the order in which it happens.

Start a new section when the subject changes, not every three lines. A section with fewer than about 100 words usually belongs to the one above it.

The first sentence below the title says what the reader gets from the page. Number the steps of a long instruction in the headings: "Step 1: Place focus points".

Use **bold** for words that the reader looks for on the device or on the screen, such as a button, a part or a setting. It is not for emphasis. Leave out emoji, horizontal lines between sections and arrows in links.

## Lists and tables

A list is for things you can count off: parts to collect or steps in a fixed order. Two or three thoughts are a paragraph.

A table is for comparing values. It needs at least three rows and two columns of facts:

| Opening in the FRAME | FR110 | FR120 |
|---|---|---|
| Objective plate | 14 mm | 23 mm |
| Stage base plate | 15 mm | 25 mm |
| Intermediate plate | 20 mm | 32 mm |

Problems and their solutions are not a table. "If the image stays dark, check whether the shutter is open" is easier to read.

## Notes and safety signs

A note is for something beside the main text. One per screen is enough; if everything is a note, nothing is.

:::note

The values are from the CAD model. They have not been measured yet.

:::

The two signs are for safety only. Use `warning` if the device or data can be damaged and `danger` if a person can be hurt. The title names the danger.

:::warning Remove the transport lock first

The stage can be damaged if it moves while the lock is in place.

:::

:::danger Laser

Never look into the beam or its reflection.

:::

## Pictures

Show renderings on white and photos without a frame. Don't mix both in one sequence of steps. A line in italics directly below a picture becomes its caption:

![Phone microscope built from cubes](../../usage/disc/corebox/kurs/img/v5_titel.webp)
*The phone microscope from the CoreBox course.*

Instructions with a picture for every step are a numbered list inside `<div className="schritte">`. A parts list works the same way with `teile`:

<div className="teile">

- ![Plate](../../usage/disc/corebox/kurs/img/t_platte.webp) **3 ×** plate
- ![Lens cube](../../usage/disc/corebox/kurs/img/t_f50.webp) **1 ×** lens f = 50 mm
- ![Paper](../../usage/disc/corebox/kurs/img/t_papier.webp) **1 ×** sheet of paper

</div>

<div className="schritte">

1. ![The cube goes on the first of three plates](../../usage/disc/corebox/kurs/img/v1_2.webp)

   Click three plates together. The cube goes on the first one.

2. ![A sheet of paper behind the cube is moved back and forth](../../usage/disc/corebox/kurs/img/v1_3.webp)

   Hold a sheet of paper behind the cube and move it slowly back and forth.

</div>
