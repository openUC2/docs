---
title: Python – uc2rest (serial)
sidebar_position: 5
description: The Python client for the serial port – connecting, exceptions, moves, scans and all other devices of a UC2 board.
---

# Python – `uc2rest` (serial)

*Reference. Repo: [openUC2/UC2-REST](https://github.com/openUC2/UC2-REST). It sends the [serial commands](./serial-commands.md) and turns the replies into Python values.*

With `uc2rest` 0.3 a call returns after the board has answered, a move tells how it ended, and a refusal is an exception that says why. This version needs firmware with protocol 3. Programs for older versions have to change a few calls; [Move to protocol 3](../how-to/move-to-protocol-3.md) lists them.

```bash
pip install uc2-rest          # import name: uc2rest
```

## Connecting {#client}

```python
import uc2rest
esp = uc2rest.UC2Client(serialport="/dev/ttyUSB0", baudrate=921600)
```

| Argument | Default | Meaning |
|---|---|---|
| `serialport` | `None` | name of the port. `None` or `"auto"` takes the first port with a UC2 board, `"mock"` a simulated board |
| `baudrate` | 115200 | 921600 for the HAT+, 115200 for the UC2 v3 and v4 |
| `device_id` | `None` | only the board whose USB serial number contains this text |
| `requireMaster` | `False` | only the main board of a CAN bus |
| `NLeds` | 64 | number of LEDs in `esp.led` |
| `DEBUG` | `False` | writes every line to the logger `uc2rest` |

The client is connected when the constructor returns; that takes up to 5 s, because opening the port restarts most boards. A port that you name is never replaced by another one. `esp.is_connected` tells whether the board is there at this moment, `esp.connect()` connects again, and `esp.close()` lets go of the port. On the main board of a CAN bus, `esp.outdated_nodes` lists the boards whose firmware does not fit.

Without hardware, `UC2Client(serialport="mock")` gives you a board that answers like a real one. The tests of UC2-REST use it.

## Exceptions {#exceptions}

| Exception | Raised when |
|---|---|
| `NoAnswer` | there is no board, or it did not answer in time. What you asked for may have happened all the same |
| `Refused` | the board did not do it. `.error` is one of the [words of the protocol](./serial-protocol.md#refusals), for example `busy` or `limit`, and `.reply` the whole answer |
| `FirmwareMismatch` | the firmware speaks another protocol. The text says what is on the board and how to flash the right one |

All three are kinds of `uc2rest.UC2Error`:

```python
try:
    esp.motor.move({"X": 1000}, speed=20000)
except uc2rest.Refused as e:
    print(e.error, e)          # limit   axis 1 stands on the end switch of its plus side
```

## Motors {#motor}

Axes are called by name or `stepperid`: `"A"` or 0, `"X"` or 1, `"Y"` or 2, `"Z"` or 3. `esp.motor.set_axis_ids({"T": 0})` gives an axis another name. Positions are steps until you call `setup_motor`, then they are in your unit:

```python
esp.motor.setup_motor("X", stepSize=0.3125)          # µm per step
move = esp.motor.move({"X": 1000, "Y": 500}, speed=20000, wait=False)
print(esp.motor.state("X")["X"])                     # AxisState(position=412.5, moving=True, homed=True, limit=0, fresh=True)
print(move.wait(), move.positions)                   # reached {1: 1000.0, 2: 500.0}
```

| Call | Does |
|---|---|
| `move(targets, speed=20000, acceleration=None, absolute=True, wait=True, timeout=None, on_end=None)` | moves axes together, `{axis: position}`. Speeds are steps/s, one for all or `{axis: value}` |
| `jog(speeds)` | turns axes until they are stopped, `{axis: speed}` |
| `stop(axes=None)` | stops these axes or all, from any thread, and returns where they stand |
| `home(axes, speed, direction, timeout=20, polarity=None, offset=0, hard=False, wait=True)` | drives to the end switch and calls it 0. `timeout` in seconds |
| `state(axes=None)` | asks the board: an `AxisState` per axis with `position`, `moving`, `homed`, `limit`, `fresh` |
| `position`, `moving`, `homed` | the same as last reported, without asking. The board reports 20 times a second while an axis moves |
| `scan(xstart, xstep, nx, …, coordinates=None, illumination=(), led=0, tsettle=5, tExposure=50, wait=False)` | [stage scan](./serial-commands.md#stagescan) on the board |
| `pause_scan(True)`, `pause_scan(False)`, `stop_scan()` | waits, goes on, ends it |
| `sweep(axis, target, speed, period_us, laser=None, delay_us=None, width_us=None, on_frames=None)` | [strobed sweep](./serial-commands.md#strobesweep) |
| `setup_motor(axis, stepSize, direction=None)` | units per step; −1 turns the axis round |
| `set_motor_enable(enable, enableauto)`, `set_hard_limits(axis, enabled, polarity)`, `clear_hard_limit(axis)` | drivers and end switches |
| `lock_joystick(True)`, `set_joystick_direction(axis, inverted)`, `set_speed_multiplier(axis, multiplier)` | the gamepad |
| `set_tmc_parameters(axis, msteps, rms_current, …)` | motor driver |
| `set_position(axis, position)`, `get_tmc_parameters(axis)` | only at the USB port of the board with the motor |

`move`, `jog`, `home`, `scan` and `sweep` return a `Move`. Its `end` is `None` while it runs and then one of `reached`, `stopped`, `limit`, `replaced`, `timeout` or `error`. `positions` says where the axes stand, `result` is all that the board said at the end, and `wait(timeout)` waits for it. A move that ends early raises nothing, so look at `end`.

## All other devices {#devices}

| Object | Calls |
|---|---|
| `laser` | `set_laser(channel, value, is_blocking=False)`: channel 0 to 4 or `"R"`, `"G"`, `"B"`; with `is_blocking=True` a refusal raises `Refused`, else it goes to the log; `get_laser()`, `get_laser_max(channel)`, `set_strobe(channel, enable, delay_us, width_us)`, `set_servo(channel, value)` |
| `led` | `send_LEDMatrix_full((r, g, b))`, `_off()`, `_single(index, (r, g, b))`, `_halves(region, (r, g, b))`, `_rings(radius, …)`, `_circles(radius, …)`, `_array(pattern)`, `_status(status)`. `esp.get_led(31, Nx=41, Ny=1)` is another LED board |
| `galvo` | `set_galvo_scan(nx, ny, x_min, …)`, `set_circle(r, freq_hz, …)`, `set_position(x, y)`, `set_arbitrary_points(points)`, `stop_galvo_scan()`, `get_galvo_status()` |
| `state` | `get_state()` → the [reply of `/state_get`](./serial-commands.md#state_get), `espRestart()`, `set_power(1)`, `get_power()`, `get_estop()`, `is_emergency_active()` |
| `digitalin`, `digitalout` | `get_digitalin(id)`, `set_digitalout(id, value)`, `sendTrigger(id)`: pins of this board |
| `gpio`, `i2c` | crash sensor and I²C of the GPIO board: `get_status()`, `set_threshold(200)`, `calibrate()`; `transaction(addr, write, read)` |
| `display` | `set_name(text)`, `set_status(text, progress)`, `clear_status()`, `off()`, `set_contrast(143)`; `panel(node=32)` is the LED panel |
| `fan`, `temperature` | `get_fan()`, `set_mode("manual", 48)`; temperatures |
| `can` | `scan()` → list of the boards on the bus, also in `can.scanResults`; `reboot_remote(11)`, `set_remote_node_id(12, target=11)`, `assign_node_id_by_mac(mac, 12)` |
| `canota` | `start_can_streaming_ota_blocking(can_id, path, progress_callback)`: update over the CAN bus |

For a command without a method of its own there is `esp.post_json("/can_get")`. It returns the reply as a dictionary.

## Callbacks {#push-callbacks}

The board sends events when something happens that your program did not ask for. All callbacks run one after the other in a thread of their own, so a slow one delays the others but not the replies.

| Register | Called with |
|---|---|
| `motor.register_callback("me", fn)` | `fn(positions)` whenever the board has reported new positions, 20 times a second while an axis moves |
| `move(…, on_end=fn)` | `fn(move)` when this move is over |
| `camera_trigger.register_callback("me", fn)` | `fn(info)` for each picture of a stage scan, with `info["frame"]` |
| `message.register_callback(1, fn)` | `fn(data)` for a button of the gamepad: 1 triangle, 2 cross, 3 circle, 4 square |
| `laser.register_callback(1, fn)` | when the gamepad switches this laser |
| `state.register_emergency_callback(fn)` | emergency stop pressed or released |
| `gpio.register_collision_callback(fn)` | crash sensor |
| `esp.serial.register_callback(fn, "start")` | `fn(event)` for any [event](./serial-protocol.md#events), here the start of the board |

`uc2rest.aio.AsyncUC2Client` offers the same for programs with `asyncio`:

```python
from uc2rest.aio import AsyncUC2Client

async with await AsyncUC2Client.create(serialport="mock") as esp:
    await esp.move_axis("X", 1000)
    print(await esp.get_positions())
```
