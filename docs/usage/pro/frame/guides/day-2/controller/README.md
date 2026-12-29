---
sidebar_label: Controller
sidebar_position: 60
---

# Using the game controller to move the stage

This documentation guides you through specifics on "How to pair your controller with your FRAME?" and "How to use the controller?".

## Gamepad Concept

For a description of all buttons and joysticks see the picture below.

![controller-gamepad-description](./controller-gamepad-description.jpeg)  

## Pair the controller

First, make sure that the controller is sufficiently charged. To charge it use the USB3 input and the included cable.

![Controller-charging](./Controller-charging.jpeg)  

Put the controller in pairing mode by first pressing and holding the *Share/Turbo* button and then pressing the *home* button until the light bar starts blinking.

![Bluetooth controller pairing](./controller-bluetooth-pairing.png)

In ImSwitch click the gear icon at the top right, choose **System & connection**, open the tab **Board & firmware**, and scroll to **UC2 Hardware Control**.

Switch *Enable UC2 hardware control* on. The button *Bluetooth Pairing* becomes now available (blue). Click the button and pairing starts.

![ImSwitch-settings-bluetooth-pairing2](./ImSwitch-settings-bluetooth-pairing2.png)

After succesful pairing the light bar of the *game controller* stops blinking and looks like in the below picture.

![controller-paired](./controller-paired.jpeg)

## Use the controller

Use the joystick R3 to move X and Y axis.
Use the joystick R4 to move coarse Z.
Use the L2 and R2 button to move fine Z.

An axis belongs to whoever moves it at the moment. While ImSwitch moves an axis, the controller cannot take it over, and during a scan the controller is locked completely, so nobody can shift the stage by accident. It works again as soon as the scan is paused, stopped or over. If you hold a stick at the moment when ImSwitch starts a move, the move of ImSwitch replaces yours; let go of the stick once, and it works again.

:::warning
The [Z limit](../calibrate-objective/README.md#z-limit) that keeps the lenses off the sample does not hold for the controller, because it talks to the motors directly. Watch the objective when you move Z with it.
:::
