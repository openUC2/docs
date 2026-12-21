---
title: "Experiment 6: The secret key"
sidebar_label: 6 · The secret key
sidebar_position: 6
description: Alice and Bob make a secret key out of light and notice when someone is listening. A model of the BB84 protocol.
---

# 6 · The secret key

![Alice on the left with phone and filter, Bob on the right with splitter, two filters and two screens](./img/q6_titel.webp)

Alice wants to send Bob a secret message. For this they both need the same key, and nobody else may know it. But someone could be listening. With light you can notice that.

This takes about 45 minutes in groups of three: Alice, Bob and Eve. You don't need the laser.

## What you need

<div className="teile">

- ![Base plate](./img/t_platte.webp) **1 ×** base plate
- ![Filter with one wheel](./img/t_filter.webp) **1 ×** filter, one wheel (Alice)
- ![Filter with two wheels](./img/t_filter2.webp) **2 ×** filter, two wheels (Bob)
- ![Lens cube](./img/t_linse.webp) **1 ×** lens
- ![Beam splitter](./img/t_teiler.webp) **1 ×** beam splitter
- ![Screen with holder](./img/t_schirm.webp) **2 ×** screen with holder
- ![Red filter](./img/t_rotfilter.webp) **2 ×** cube to stand on

</div>

Plus a phone with a torch, two coins, paper and pencil. The laser stays in the box because its light is already polarised. Alice needs light that swings in all directions.

## Build

<div className="schritte">

1. ![The phone leans against the left edge of the plate, filter and lens stand in front of it](./img/q6_1.webp)

   **Alice:** the phone leans against the plate on the left, its lamp at the height of the cubes. In front of it the **filter with one wheel** and the **lens**.

2. ![Splitter, two filter cubes and two screens are added](./img/q6_2.webp)

   **Bob:** the **splitter**, behind each of its two exits a **filter with two wheels**, and then a **screen** on the table.

</div>

Both wheels in a double cube always show the same number.

## Agree on a language

Alice can send a 0 or a 1, in two different ways:

| | **+** setting | **×** setting |
|---|---|---|
| **0** | 0° | 45° |
| **1** | 90° | 135° |

Bob adjusts his filters once so that he can read both. For the **+** setting, Alice sets 0°. Bob turns the filter on the right until its spot is brightest, and the one at the back until its spot is gone, and writes down both numbers. When Alice now sets 90°, it must be exactly the other way round. For the **×** setting you do the same again, with Alice at 45° and 135°.

So for Bob, light on the right is a 0, and light at the back is a 1.

## Send a key

<div className="schritte">

3. ![Alice turns her filter, both screens are equally bright](./img/q6_3.webp)

   Alice tosses two coins: one for 0 or 1, one for + or ×. She sets her filter and says "Now!". Bob tosses one coin for + or ×, sets both filters and looks.

</div>

Repeat this 12 times. Each of you only writes in your own table:

| Round | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| My setting (+ or ×) | | | | | | | | | | | | |
| 0, 1 or "both" | | | | | | | | | | | | |

Then say your settings out loud, but not the numbers. Cross out every round with different settings. What is left is your key.

What does Bob see if the settings are the same, and what if they are different? How many rounds are left on average? Now Eve joins in. In some rounds she holds a second filter between Alice and Bob. How could Alice and Bob notice?

<details>
<summary>Solution</summary>

<div className="paar">

![Same setting: one screen bright, the other one dark](./img/q6_gleich.webp)

![Different settings: both screens half bright](./img/q6_schief.webp)

</div>

*On the left the same setting, on the right different ones.*

With the same setting one screen is bright and the other one dark, and Bob knows the number for sure. With different settings both are half bright, and Bob learns nothing. On average half of the rounds are left.

Eve doesn't know the setting either. If she guesses wrong, her filter turns the light. Then Bob sees the wrong number or both, although his setting was right. So Alice and Bob compare a few numbers of their key. If they differ, someone was listening, and they throw the key away.

</details>

## What it's called

This is the **BB84 protocol**. Charles Bennett and Gilles Brassard came up with it in 1984. The method is called **quantum key distribution**.

The real thing uses single photons. A single photon can't be half here and half there: with the wrong setting it ends up on one of the two sides by pure chance. And it can't be copied. That is what makes the key secure. Your torch sends out very many photons at once, so Eve could secretly take some of them away. With this build you learn the rules, but your key isn't secure.

You can still use it for a message: give every letter five digits and add the key to it. Or play 12 rounds with Eve. In how many of the remaining rounds is the number wrong?

## If it doesn't work

If there is no clear spot on the screen, move the phone until its lamp is exactly at the height of the lens, and darken the room. If it never gets completely dark, check that both wheels in the cube show the same number. A faint glow is normal.

Don't be surprised if 45° and 135° are swapped at the back. The splitter reflects the light like a mirror. That's why Bob sets his filters by looking at the spot, whatever the number says.

Next comes [experiment 7, the diamond that feels magnets](./7-diamond.md). Why Eve can't hide is explained in [What is behind it?](./8-what-is-behind-it.md#key)
