---
title: XIAO Microscope
---

# openUC2 XIAO Microscope

The XIAO Microscope is a small automated microscope that we developed together with Seeed Studio. It fits into a backpack, works without a computer and can do more than an ordinary USB microscope. Makers, biologists in the field and school classes use it.

Its camera sits on a Seeed XIAO ESP32-S3 with an OV2560 sensor and streams the image over Wi-Fi or USB. The focus has a metal mechanism that moves the objective precisely, and with a motor it can focus by itself or record a stack of images. You can change the objective, because every RMS objective fits.

Because the microscope is a small computer itself, it can run on its own: it takes an image at fixed intervals, focuses and stores the result on the SD card, for example to watch a plant grow for days. It is powered over USB-C, also from a battery pack. If you want to change how it behaves, program it with Arduino or CircuitPython.

## Where to go from here

The [overview](./04_1_seeedmicroscope.md) introduces the microscope and shows first experiments. The [electronics page](./04_2_seeedmicroscopepcb.md) explains the circuit board, and [Repair](./04_3_seeedmicroscoperepair.md) helps if something doesn't work. [Apps](./04_4_seeedmicroscopeapp.md) describes how to write your own software for it.

Before you start, [flash the latest firmware](https://matchboxscope.github.io/firmware/FLASH.html) in the browser. Questions are welcome in the [openUC2 forum](https://openuc2.discourse.group).
