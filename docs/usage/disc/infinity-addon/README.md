# Infinity Add-On

The Infinity Add-On turns the CoreBox microscope into an infinity-corrected one, the way modern research microscopes are built. The light between the objective and the tube lens runs parallel, so you can put other elements in between without losing focus.

On this basis you try out computational microscopy. Transparent samples such as cells hardly absorb light and are almost invisible in bright field. In [differential phase contrast (DPC)](./DPC.md) an LED array lights the sample from different sides, one after the other. The computer combines these images and shows how strongly each part of the sample has delayed the light. That gives contrast without any staining, and even numbers for the phase.

The [Abbe experiment](./ABBE.md) shows why the angle of the light decides which details a microscope can resolve.

## What you need

For DPC you need the LED array, an ESP32 module, a HIKrobot camera with USB cable, the tube lens with camera adapter, a 10× objective (NA 0.25), the XYZ stage for the sample and a motorised linear stage. The cubes and base plates come from the [CoreBox](../corebox/index.md).
