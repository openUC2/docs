---
title: First serial command
sidebar_position: 1
description: Open the USB serial port of a UC2 board, read its identity, move a motor and stop it, and understand the answers.
---

# First serial command

*Tutorial, ~10 min. You talk to a UC2 board with plain Python and see exactly what goes over the cable.*

At the end of this page you have asked a board who it is, moved a motor and stopped it, and you know the three kinds of answer. You need a flashed UC2 board (v3, v4 or HAT+) with a motor on X, a USB cable, and Python 3 with `pyserial` (`pip install pyserial`). Close ImSwitch first, because only one program can use the port.

## 1. Find port and speed

| Board | Usual name of the port | Baud |
|---|---|---|
| UC2 v3 or v4 | Linux `/dev/ttyUSB0`, macOS `/dev/cu.SLAB_USBtoUART` or `/dev/cu.wchusbserial*`, Windows `COM3` | 115200 |
| HAT+ (USB-C) | `/dev/ttyUSB0` | 921600 |
| XIAO ESP32-S3 satellites | `/dev/ttyACM0`, `/dev/cu.usbmodem*` | any |

On Linux you may have to add yourself to the group `dialout` once: `sudo usermod -aG dialout $USER`, then log in again.

## 2. Ask the board who it is

Save this as `uc2_serial.py` and set `PORT` and `BAUD`:

```python
import json, time, serial

PORT, BAUD = "/dev/ttyUSB0", 115200
ser = serial.Serial(PORT, BAUD, timeout=0.2)      # this restarts most boards

def send(command):
    ser.write((json.dumps(command) + "\n").encode())

def listen(seconds, until=None):
    """Prints every line of the board, until one has the key `until`."""
    end = time.time() + seconds
    while time.time() < end:
        line = ser.readline()
        if line.startswith(b"{"):
            line = json.loads(line)
            print(line)
            if until in line:
                return line

listen(5, until="event")                          # {"event": "start"}
send({"task": "/state_get", "qid": 1})
listen(2, until="ok")
```

The board starts again when the port is opened and says so. Then it answers:

```json
{"event":"start"}
{"qid":1,"ok":1,"uc2":3,"firmware":"v2026.2.0","image":"esp32_UC2_4_release.bin","board":"UC2_4","role":"standalone","mac":"AA:BB:CC:DD:EE:FF","uptime":3,"heap":186312,"dropped":0}
```

`ok` means that the request was fine, and `qid` is the number that you gave it. `uc2` is the number of the protocol. If you see lines like `++` and `--` instead, the board has older firmware and needs [new one](../how-to/move-to-protocol-3.md).

## 3. Move X to step 1000

Make sure that the axis is free to move. Then append:

```python
send({"task": "/motor_act", "qid": 2,
      "motor": {"steppers": [{"stepperid": 1, "position": 1000, "speed": 5000}]}})
listen(5, until="end")
```

```json
{"qid":2,"ok":1}
{"qid":2,"end":"reached","steppers":[{"stepperid":1,"position":1000,"end":"reached"}]}
```

Now there are two answers with the same number. The first one, the *reply*, comes at once and says that the motor has started. The second one, the *end*, comes when it stands, and says where and why. `position` is always an absolute place, so the same command a second time ends at once: the axis is there already.

On a HAT+ the same line moves the motor behind the CAN bus. You do not notice the difference.

## 4. Stop a motor

Let the motor turn without a target and stop it after a second:

```python
send({"task": "/motor_act", "qid": 3, "motor": {"steppers": [{"stepperid": 1, "isforever": 1, "speed": 2000}]}})
listen(1)
send({"task": "/motor_act", "qid": 4, "motor": {"steppers": [{"stepperid": 1, "isStop": 1}]}})
listen(1)
```

```json
{"qid":3,"ok":1}
{"qid":4,"ok":1,"steppers":[{"stepperid":1,"position":3012}]}
{"qid":3,"end":"stopped","steppers":[{"stepperid":1,"position":3012,"end":"stopped"}]}
```

The Stop has its own reply with the place where the axis stands. The jog with number 3 gets its end too, so nothing stays open.

## 5. Ask for something impossible

```python
send({"task": "/motor_act", "qid": 5, "motor": {"steppers": [{"stepperid": 1, "position": 1000}]}})
listen(1)
```

```json
{"qid":5,"ok":0,"error":"bad_request","message":"axis 1: a move needs a \"position\" and a \"speed\" above 0"}
```

A refusal always has a word for your program and a sentence for you. Nothing has moved.

You now know the three kinds of answer: reply, end, and event, such as the `start` at the beginning. The next step is [Python first steps](./python-first-steps.md), where `uc2rest` does the counting and waiting for you. All commands are in the [reference](../reference/serial-commands.md).
