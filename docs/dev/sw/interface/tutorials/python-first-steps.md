---
title: Python first steps (uc2rest)
sidebar_position: 2
description: Connect to a UC2 board with uc2rest, move axes, stop them, switch laser and LED, home, and follow a move.
---

# Python first steps (`uc2rest`)

*Tutorial, ~15 min. The same board as in [First serial command](./first-serial-command.md), now with the Python client.*

At the end of this page you can move the axes of a board in µm, follow a move, stop it from another thread, and switch its lights. You need a UC2 board on a USB cable with a motor on X; a laser and an LED array are optional. Without a board, write `serialport="mock"` in the first step and use a simulated one.

## 1. Install and connect

```bash
pip install uc2-rest
```

```python
import uc2rest

esp = uc2rest.UC2Client()                          # HAT+: UC2Client(baudrate=921600)
state = esp.state.get_state()
print(state["board"], state["firmware"], state["role"])
```

Without a port the client looks for the first UC2 board on USB. It returns when the board has answered, after up to 5 s. If there is none, or if its firmware does not fit, it raises an exception that says so.

## 2. Move

```python
esp.motor.setup_motor("X", stepSize=0.3125)        # µm per step of your stage
move = esp.motor.move({"X": 1000}, speed=5000)     # to 1000 µm, 5000 steps per second
print(move.end, move.positions["X"])               # reached 1000.0
print(esp.motor.state("X")["X"].position)          # 1000.0
```

`move` waits until the axis stands. Its result says how the move has ended: `reached` is what you want, `limit` means that an end switch was in the way. Several axes go in one call, and `absolute=False` moves by a distance:

```python
esp.motor.move({"X": 0, "Y": 0}, speed=5000)
esp.motor.move({"X": -50}, absolute=False)
```

## 3. Follow a move and stop it

```python
import time

move = esp.motor.move({"X": 20000}, speed=5000, wait=False)
for _ in range(10):
    print(esp.motor.state("X")["X"])
    time.sleep(0.1)
print(esp.motor.stop())                            # where the axes stand now
print(move.end)                                    # stopped
```

With `wait=False` the call returns as soon as the motor has started. `stop()` works from any thread and at any time, also while another part of your program waits for a move.

## 4. Light

```python
esp.laser.set_laser(channel=1, value=512)          # 0 to 1024
esp.laser.set_laser(channel=1, value=0)

esp.led.send_LEDMatrix_full((255, 255, 255))
esp.led.send_LEDMatrix_halves("left", (0, 0, 255))
esp.led.send_LEDMatrix_off()
```

:::warning
Wear the glasses that belong to your laser, or block the beam, before you switch it on.
:::

## 5. Home X

Do this only if the axis has an end switch and the way to it is free:

```python
move = esp.motor.home("X", speed=5000, direction=-1, timeout=20)
print(move.end)                                    # reached, or timeout if there was no switch
```

The axis drives to its switch, and that place is 0 from now on. `direction` is the side of the switch. `timeout` is in seconds.

## 6. Say what the board refuses

```python
try:
    esp.motor.move({"X": 1000, "Y": 0}, speed=5000)
except uc2rest.Refused as e:
    print(e.error, "-", e)                         # for example: unreachable - axis 2: node 12 does not answer
esp.close()
```

If one axis of a move is refused, none of them starts. That way a stage never stands half way.

You can now move, stop, light and home, and you know that every call either did its job or tells you why not. The [reference of uc2rest](../reference/python-uc2rest.md) has everything else, among it scans that the board runs by itself. If something behaves strangely, [test the board](../how-to/test-a-board.md).
