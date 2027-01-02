---
title: Update firmware over CAN
sidebar_position: 2
description: Flash a CAN satellite in place, either through the HAT+ master over serial or directly from a Pi/PC with python-canopen.
---

# Update firmware over CAN

*How-to. Satellites (XIAO ESP32-S3) take a new image over the bus, without a USB cable. The main board and the UC2 v4 cannot be updated this way.*

On a microscope use ImSwitch: the page **Board & firmware** updates all boards in one go, the satellites over the bus and the main board over USB. This page is for a bench without ImSwitch. What happens during an update, and why it leaves no dead board behind, is in [Firmware updates](../explanation/firmware-update.md).

Take the image of the program alone, `esp32_<env>.bin` from the FRAME firmware server or `firmware.bin` from `pio run -e <env>`, at most 1.25 MB. The merged images of the web flasher also contain the boot loader and cannot go over the bus. The image must be the one for this board: the motor board of Y needs `…_motY.bin`. The main board refuses any other with `wrong_image`.

## Option A: through the HAT+ master (serial)

Needs `UC2_canopen_master` on the HAT+ (921600 Bd).

```python
import uc2rest

esp = uc2rest.UC2Client(serialport="/dev/ttyUSB0", baudrate=921600)
ok = esp.canota.start_can_streaming_ota_blocking(
    can_id=12,
    firmware_path="esp32_UC2_canopen_slave_motor_release_motY.bin",
    progress_callback=lambda chunk, total, sent, speed: print(f"{chunk}/{total}"),
)
print("success" if ok else "failed")
```

The call returns after about 50 seconds. The port is busy for the whole time, and the main board refuses every motion with `busy`.

To bring all boards of a FRAME to one version, the firmware repository has `tools/flash_frame.py`. It flashes the main board over USB and then each satellite over the bus.

## Option B: directly from the Pi or a PC (python-canopen)

Uses the firmware repo's tool, which supports block transfer:

```bash
pip install canopen python-can
python uc2-esp32/tools/canopen/uc2_ota_can.py --node 12 \
    --binary esp32_UC2_canopen_slave_motor_release_motY.bin \
    --interface socketcan --channel can0 --bitrate 500000
```

This way nobody compares the name of the image with the board, so check it twice. `uc2canopen` cannot do an update; it supports expedited SDO only.

## Check the result

The node restarts about 2 s after the transfer. Then ask for a bus scan:

```json
{"task":"/can_act","qid":1,"scan":true}
```

The entry of node 12 shows the new version in `fwVersion`, and `uc2` has the number of the main board. If the old version is back, the new image did not get onto the bus within 30 s and the board has returned to the one before. After a transfer that failed, object `0x2F05` says why: 1 no partition, 2 begin, 3 write, 4 CRC, 5 commit, 6 size 0, 7 too large.

:::warning
Keep the bus quiet during the update: no motion commands through the master, no `uc2canopen` traffic to the same node. A transfer idle for 30 s is aborted; the old firmware keeps running.
:::
