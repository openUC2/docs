---
title: miniFRAME - Software
sidebar_label: Software
---

# miniFRAME - Software

The miniFRAME runs the same software as the [FRAME](../frame/README.md): openUC2 OS on a Raspberry Pi, and ImSwitch in the browser.

## 1. Software Philosophy

Modern microscopy requires orchestration. openUC2 relies on **ImSwitch**, an open-source microscopy control framework designed for:

* Modular hardware abstraction
* Time-synchronized workflows
* Automation and long-term experiments

To reduce installation complexity, ImSwitch is bundled into a **fully versioned operating system image** for the Raspberry Pi.

Our goal:
**“Become the Raspberry Pi for optics.”**

---

## 2. openUC2 OS (Forklift-based)

The openUC2 Raspberry Pi image is built using **Forklift**, a GitHub-like system for operating systems.

### Key Advantages

* Fully versioned OS builds
* Reproducible images
* Docker-based ImSwitch services
* CI-built via GitHub Actions
* Tested before release

---

## 3. Downloading the Image

Your miniFRAME comes with the operating system installed. You need the image only for a new SD card or after a damaged one. Ask [info@openuc2.com](mailto:info@openuc2.com) for the current version, or see [openUC2 OS](../../components/os/README.md).

---

## 4. Flashing the SD Card

### Requirements

* Raspberry Pi 4 (≥4 GB RAM recommended)
* microSD card ≥ 64 GB (minimum ~46 GB required)
* Raspberry Pi Imager

### Flashing Steps

1. Download **Raspberry Pi Imager**
2. Select **Custom Image**
3. Choose the downloaded `.img` file
4. Flash to SD card
5. Insert SD card into Raspberry Pi

---

## 5. First Boot and Access

After boot, connect to the WiFi network:

* SSID: `openuc2-<machine name>`
* Password: `youseetoo`

Open a browser and navigate to:

* `http://openuc2.local`
* or `http://192.168.4.1`

---

## 6. Landing Page Dashboard

The landing page provides:

* System status overview
* Network information
* Links to ImSwitch
* Remote access options
* Developer tools

![The landing page of an openUC2 machine](../frame/tutorials/day-1/first-connection/Landing-page-260709.png)

*The landing page. On the miniFRAME it looks the same as on the FRAME shown here.*

---

## 7. ImSwitch Interface

Click **ImSwitch Instance** on the landing page.

Features include:

* Live camera view
* Stage control
* Illumination control
* Experiment orchestration

Configuration is accessed via:

**Settings → Configuration (top right)**

---

## 8. Configuration Files

Currently, experiments are defined using **JSON configuration files**.

* Location:
  `/home/pi/Documents/ImSwitchConfig/config/`

Preconfigured examples exist for:

* HIK cameras
* LED matrices
* UC2 ESP32 stages

> Improving usability and introducing guided configuration tools is an active development goal.

---

## 9. Networking and Internet Access

### Options

* Ethernet (recommended)
* Switch to external WiFi network via landing page
* Standalone hotspot mode

Ethernet provides the most stable setup for updates.

---

## 10. Remote Access (Tailscale)

The system supports **Tailscale** for secure remote access.

* Enable via landing page → Remote
* Allows maintenance, debugging, and remote experiments

Step by step: [How to set up remote access](../../components/os/guides/day-1/connectivity.md#how-to-set-up-remote-access).

---

## 11. Developer Access

### Terminal Access

* Username: `pi`
* Password: `youseetoo`

Access methods:

* Web terminal via landing page
* SSH:

  ```
  ssh pi@openuc2-xxxx.local
  ```

---

## 12. Updates and Recovery

### Updates

* Docker containers can be updated via developer tools
* OS images are versioned and reproducible

### Recovery

If the SD card becomes corrupted:

* Re-flash the image
* Note: experiment data and configs are lost unless backed up

---

## 13. Where Configuration Lives

All ImSwitch-related files:

```
/home/pi/Documents/ImSwitchConfig/
```

Includes:

* Hardware configs
* Experiment definitions
* Scripts
* Logs

---

## 14. DPC and Advanced Imaging

For miniFRAME systems, the **DPC Controller** can be enabled via the ImSwitch App Manager.

It enables time-synchronized acquisitions using:

* Left
* Right
* Top
* Bottom illumination

From these, DPC images are computationally reconstructed.

![The illumination sequence for DPC](./miniFRAME/miniframe_2_2.gif)

More about this: [DPC module](./01_miniFRAME_DPC.md).

---

## 15. Next Steps

* Customize your configuration JSON
* Explore ImSwitch workflows
* Enable remote access
* Integrate additional UC2 modules
