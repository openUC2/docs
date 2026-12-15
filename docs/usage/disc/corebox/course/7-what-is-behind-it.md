---
title: What is behind it?
sidebar_label: What is behind it?
sidebar_position: 7
description: Focal length, imaging, telescope and microscope explained with light rays. For everyone who wants to know exactly.
---

# What is behind it?

You have already seen it all: the window on the paper, the face on the wall, the world upside down. Here you can read why. The yellow lines in the pictures are light rays.

## Focal length

*Belongs to [experiment 1](./1-focal-length.md).*

<div className="paar">

![Three parallel rays meet in one point behind the lens](../kurs/img/v1_licht.webp)

![Three parallel rays spread apart behind the lens](../kurs/img/v1_licht2.webp)

</div>

Light that comes from far away hits the lens almost parallel.

- A **converging lens** (f = 50 mm, f = 100 mm) bends the rays inwards. They meet in one point. Its distance from the lens is the **focal length f**.
- A **diverging lens** (f = −50 mm) bends them outwards. They never meet. That's why the paper stayed empty. The minus in front of the number says exactly that.

The shorter the focal length, the more the lens bends the light.

## Imaging

*Belongs to [experiment 2](./2-projector.md).*

![Rays run from the upper and the lower point of the slide through the lens and meet at the wall](../kurs/img/v2_licht.webp)

Follow the yellow rays: they start at the top of the slide and arrive at the bottom of the wall. With the orange ones it is the other way round. That's why the image is upside down.

You can calculate where the image becomes sharp. *g* is the distance from the slide to the lens, *b* the distance from the lens to the wall:

$$
\frac{1}{f} = \frac{1}{g} + \frac{1}{b}
$$

In the projector f = 50 mm and g = 55.5 mm. This gives b = 505 mm, a little more than half a metre. The magnification is b divided by g:

$$
\frac{b}{g} = \frac{505}{55.5} \approx 9
$$

If you move the slide closer to the lens, the image moves further and further away. If the distance is smaller than the focal length, there is no image on the wall at all any more. Then the lens is a **magnifying glass**, like at the very beginning on the book page.

## Telescopes

*Belongs to [experiment 3](./3-telescope.md).*

<div className="paar">

![Galileo: the rays arrive parallel and leave the telescope closer together](../kurs/img/v3_licht.webp)

![Kepler: the rays cross between the lenses](../kurs/img/v3_licht2.webp)

</div>

The first lens gathers the light, the second one makes it parallel again. This way your eye can look in and stay relaxed.

- **Galileo:** The second lens catches the rays before they cross. The image stays upright. Length: 100 − 50 = **50 mm**.
- **Kepler:** The rays cross between the lenses. The image is upside down. Length: 100 + 50 = **150 mm**.

The magnification is the focal length at the front divided by the focal length at the eye. In both cases that is 100 : 50, so **2 times**.

Now you also see why the telescope makes everything smaller when you turn it around: 50 : 100 is one half.

## Microscope

*Belongs to [experiment 4](./4-microscope.md) and [experiment 5](./5-phone-microscope.md).*

![Rays run from one point of the sample through both lenses to the intermediate image and through the eyepiece into the eye](../kurs/img/v4_licht.webp)

In a microscope the sample lies just outside the focal length of the first lens. This creates an enlarged intermediate image. The eyepiece is a strong magnifying glass that you use to look at it. The two magnifications are multiplied:

| Microscope | Intermediate image | Eyepiece | together |
|---|---|---|---|
| Experiment 4, telescope turned around | 2× | 10× | **20×** |
| Experiment 4 with objective | about 5× | 10× | **about 50×** |
| Experiment 5, looking with the eye | about 6× | 10× | **about 60×** |

The objective says **4/0.10**. The 4 is the magnification in a microscope of standard length. Ours is a little longer, that's why it becomes more than 4 times.

![With the objective: the rays run from the sample through the objective to the eyepiece](../kurs/img/v4b_licht.webp)

*With the objective, only one group of lenses is needed before the eyepiece.*

### Why not 1000 times?

The second number on the objective is more important than the first. **0.10** says how much light the objective collects from the side. This decides how fine the details are that you can tell apart. Ernst Abbe found this out in Jena in 1873. As a formula it looks like this:

$$
d = \frac{\lambda}{2 \cdot NA} = \frac{0.00055\ \text{mm}}{2 \cdot 0.10} \approx 0.003\ \text{mm}
$$

*λ* is the wavelength of green light, *NA* the number on the objective. Two points that are closer together than 0.003 mm merge into one. You can see a cell well with it. You can't see a bacterium (0.001 mm), no matter how far you zoom in with your phone.

Research microscopes have objectives with 1.4. With those you reach 0.0002 mm.

## Even more

With more formulas: [Light rays and lenses](../explanation/light-rays-and-lenses.md) · [How images form](../explanation/how-images-form.md) · [How telescopes work](../explanation/how-telescopes-work.md) · [How a microscope works](../explanation/how-a-microscope-works.md)

**Next:** [Four from Jena](./8-four-from-jena.md)
