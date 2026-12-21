# Electronics Add-On

The Electronics Add-On connects optics with control. A microcontroller moves the focus and switches the light, and your microscope becomes a small machine that you can program.

You motorise the Z stage of the microscope, so that the focus can be set precisely and repeated. An LED array takes the place of the torch. Each LED can be switched on its own, and light from different directions makes details visible that you can't see in normal bright field. Because everything runs through an ESP32 board, you can let the microscope work by itself, for example to take an image every few minutes.

## Tutorials

Begin with the [tutorial](./00_automation_intro.md). It leads you from the cabling to a motorised microscope that you control from the browser. The [Quickstart](./01_Quickstart.md) is the short version for the electronics alone. Later you may need [how to replace a board or a motor driver](./02_Hardware.md) and [how to connect your own devices and program the ESP32](./03_Connect_to_Hardware.md).

## What you need

The add-on contains the openUC2 board with the ESP32, the motorised Z stage (NEMA 11 stepper motor), the LED array, a PlayStation-style controller and a 12 V power supply. The cubes and base plates come from the [CoreBox](../corebox/index.md).
