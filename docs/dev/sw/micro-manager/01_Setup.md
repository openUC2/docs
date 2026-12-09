---
title: Setup
sidebar_position: 2
---

# Setting up openUC2 in Micro-Manager

## Installing the adapter

1. Install a current **Micro-Manager 2.0 nightly build** from the
   [Micro-Manager download page](https://micro-manager.org/Micro-Manager_Nightly_Builds).
2. Get the adapter, `mmgr_dal_openUC2.dll`:
   - Once the current version is part of Micro-Manager (see [Which version you get](./README.md#which-version-you-get)),
     it is already installed with Micro-Manager and you can skip this step.
   - Until then, take it from the adapter repository: open
     [the build workflow](https://github.com/openUC2/openUc2MicroManagerDeviceAdapter/actions/workflows/build.yml),
     open the latest successful run on `master` and download the artifact `mmgr_dal_openUC2-x64` (you need to be
     signed in to GitHub). It is built against the current Micro-Manager sources, so it matches a current
     nightly build. Or build it yourself: see [Development](./05_Development.md#building).
3. Close Micro-Manager and copy `mmgr_dal_openUC2.dll` into the Micro-Manager folder (for example
   `C:\Program Files\Micro-Manager-2.0`), replacing the file there.

:::warning Device interface version
Micro-Manager only loads adapters built for its own device interface version. If the openUC2 devices are
missing in the Hardware Configuration Wizard, or loading fails with an interface version error, the DLL and
Micro-Manager don't match: update Micro-Manager to a current nightly, or build the adapter against the
Micro-Manager version you have.
:::

## Creating a hardware configuration

1. Connect the board by USB and close everything else that uses its serial port (ImSwitch, a serial monitor,
   the web flasher).
2. Start Micro-Manager with the configuration **(none)**.
3. Open **Devices → Hardware Configuration Wizard**, choose **Create new configuration** and click **Next**.
4. In the device list, open **openUC2**, select **openUC2-Hub** and click **Add**.
5. Select the board's serial port (on Windows, Device Manager → Ports shows it; the board is often
   "USB-SERIAL CH340" or "CP210x").
6. Click **Scan**. Device detection opens the port with the right settings (115200 baud, DTR on) and checks that
   a UC2 firmware answers. If you don't scan, set the port's **BaudRate** to `115200` and **DTR** to `Enable`
   yourself.
7. The hub then offers the devices it found: the XY and Z stage if the firmware has motors, every laser that has
   an output pin, and the LED matrix if there is one. Select the ones you want.
8. Add your camera with its own adapter (for example Daheng Galaxy or a GenICam camera).
9. Finish the wizard and save the configuration file.

:::danger DTR must be Enable
ESP32 boards use the serial port's DTR and RTS lines to reset themselves. With `DTR` = `Disable` (the
Micro-Manager default for serial ports) opening the port holds the board in reset, and many boards disconnect from
USB while rebooting, so the board never answers. The hub's error message points this out.
:::

To add the objective slider or the extra axis, add **openUC2-ObjectiveSlider** or **openUC2-Stage** in the wizard
and choose the stepper in its pre-init properties (default: the A axis, stepper 0).

## Example configuration

A configuration with hub, stages and four lasers, without a camera. Replace `COM5` with your port:

```text
Device,COM5,SerialManager,COM5
Device,openUC2-Hub,openUC2,openUC2-Hub
Device,openUC2-XYStage,openUC2,openUC2-XYStage
Device,openUC2-ZStage,openUC2,openUC2-ZStage
Device,openUC2-Laser1,openUC2,openUC2-Laser1
Device,openUC2-Laser2,openUC2,openUC2-Laser2

Property,openUC2-Hub,Port,COM5
Property,COM5,BaudRate,115200
Property,COM5,DTR,Enable
Property,COM5,Handshaking,Off
Property,COM5,StopBits,1

Parent,openUC2-XYStage,openUC2-Hub
Parent,openUC2-ZStage,openUC2-Hub
Parent,openUC2-Laser1,openUC2-Hub
Parent,openUC2-Laser2,openUC2-Hub

Property,Core,Initialize,1
Property,Core,Focus,openUC2-ZStage
```

Two complete files, with and without a Daheng camera, are in the adapter repository:
`UC2_NoCam_Port5.cfg` and `UC2_Daheng_Port5.cfg`.

Configurations made with the first version of the adapter keep working: the hub, XY and Z stage names are the
same, and the old shutter `openUC2-LED-Laser` loads as laser 1 (the same as `openUC2-Laser2`). Set `DTR` to
`Enable` in old files.

## First steps

- **Stages:** use the stage control window or the XY and Z fields as usual. The default step size is
  0.3125 µm per step; change `StepSizeUmX`/`Y`/`Z` in the configuration if your mechanics differ.
- **Lasers:** pick a laser as the shutter, set its power in the Device Property Browser (`UC2LaserPower` or
  `PowerPercent`) and open the shutter. Switch **Auto shutter** off if you want to switch the laser by hand.
- **Firmware:** the hub shows `FirmwareName`, `FirmwareVersion` and `EmergencyStop` in the Device Property Browser.
- **Homing:** the stages home only when you ask for it (Micro-Manager's Home button). Check
  `HomeDirection` and `HomePolarity` for your endstops first; see [Devices and properties](./02_Devices.md#stages).
