---
title: Serial commands
sidebar_position: 2
description: All commands of the UC2 firmware with keys, defaults, examples and replies (protocol 3).
---

# Serial commands

*Reference. What a reply, an end and an event are: [Serial protocol](./serial-protocol.md). Which board does what: [Boards, roles & node IDs](./boards-and-node-ids.md).*

A command is the same on every board. If the motor, the laser or the LED array sits on another board of the CAN bus, the main board passes the command on; see [Native, CANopen and hybrid operation](../explanation/operating-modes.md). The examples leave out the `qid` where it adds nothing, but send one with every request. A plain success, `{"qid":4,"ok":1}`, is not repeated below.

## All commands {#endpoints}

| Command | Does | On |
|---|---|---|
| [`/state_get`](#state_get), [`/state_act`](#state_act), `/modules_get` | who the board is; restart, bus power | every board |
| [`/motor_act`](#motor_act), [`/motor_get`](#motor_get) | move, jog, stop, scan, settings; where the axes are | boards that move motors |
| [`/home_act`](#home_act) | homing | the same |
| [`/laser_act`](#laser_act), `/laser_get` | lasers and other lights with one channel | boards with lasers, HAT+ |
| [`/ledarr_act`](#ledarr_act), `/ledarr_get` | LED array | boards with LEDs, HAT+ |
| [`/galvo_act`](#galvo_act), `/galvo_get` | galvo scanner | galvo board, HAT+ |
| [`/tmc_act`](#tmc_act), `/tmc_get` | motor drivers | boards with TMC2209, HAT+ |
| [`/config_get`](#config), `/config_set`, `/config_reset` | settings that survive a restart | every board |
| [`/can_get`](#can_get), [`/can_act`](#can_act) | state of the CAN bus, bus scan, node ids | boards with CAN |
| [`/route_get`](#route), `/route_set` | which board has which device | every board |
| [`/ota_start`](#ota_start) | update of a board over the CAN bus | HAT+ |
| [`/digitalout_act`](#digital-io), `/digitalin_get`, `/gpio_act`, `/gpio_get`, `/i2c_act`, `/i2c_get` | inputs, outputs, crash sensor, I²C | GPIO board, HAT+, UC2 v3 and v4 |
| [`/display_act`](#display), `/display_get` | status display | HAT+, LED panel |
| [others](#misc) | buzzer, status light, fan, temperature, heater, DAC, Bluetooth | depends on the board |

Every other name is refused with `unknown_task`. That includes commands of older firmware such as `/qid_state`, `/home_get` and `/b`.

## Motors

### `/motor_act` {#motor_act}

```json
{"task":"/motor_act","qid":5,"motor":{"steppers":[
  {"stepperid":1,"position":1000,"speed":20000,"acceleration":100000}]}}
{"task":"/motor_act","qid":6,"motor":{"steppers":[{"stepperid":2,"isforever":1,"speed":-5000}]}}
{"task":"/motor_act","qid":7,"motor":{"steppers":[{"stepperid":2,"isStop":1}]}}
```

The first request moves to a position, the second one jogs until it is stopped, the third one stops.

| Key of an axis | Meaning |
|---|---|
| `stepperid` | 0 = A, 1 = X, 2 = Y, 3 = Z. Always needed |
| `position` | the target in steps. It is always absolute; for a relative move add it to the position that you know |
| `speed` | steps per second, above 0. For a jog its sign is the direction |
| `acceleration` | steps per second². Without it the last value of this axis applies, after a start 40000 |
| `isforever` | 1 = jog |
| `isStop` | 1 = stop |
| `axismode`, `axisreset`, `calibrate`, `closedloop` | closed loop, only on boards for axes with a linear encoder |

Several axes in one request start together. A Stop and a move do not fit into one request, and an axis can be named only once. The reply to a Stop comes when the axes stand and has their positions, for example `"steppers":[{"stepperid":2,"position":-812}]`. If something refuses one axis, none of them starts.

A long move is paused with a Stop and goes on when you send the same move again, because its target is absolute.

#### Settings {#motor-settings}

These keys stand beside `task`, not inside `motor`:

| Key | Sets |
|---|---|
| `"isen":1` | all motor drivers on or off |
| `"isenauto":1` | drivers off while the motor stands |
| `"hardlimits":{"steppers":[{"stepperid":1,"enabled":1,"polarity":1}]}` | end switches; `polarity` is the level of the pressed switch |
| `"hardlimits":{"steppers":[{"stepperid":1,"clear":1}]}` | frees a direction that an end switch has locked |
| `"joysticklock":1` | the gamepad moves nothing until you send 0 or the board restarts |
| `"joystickdir":{"steppers":[{"stepperid":1,"inverted":1}]}` | direction of the gamepad |
| `"speedmult":{"steppers":[{"stepperid":1,"multiplier":75}]}` | speed of the gamepad |
| `"setpos":{"steppers":[{"stepperid":1,"posval":0}]}` | the number of the present position |
| `"setdir":{"steppers":[{"stepperid":1,"dir":1}]}` | turns the axis round, also after a restart |

`setpos` and `setdir` work only at the USB port of the board that has the motor. A HAT+ refuses them and names the node.

#### Stage scan {#stagescan}

The board goes from place to place by itself, switches the lights and triggers the camera. It needs no computer between two pictures:

```json
{"task":"/motor_act","qid":9,"stagescan":{"xStart":0,"yStart":0,"xStep":500,"yStep":500,"nX":10,"nY":10,
 "speed":20000,"acceleration":1000000,"tPre":50,"tTrig":1,"tPost":50,"illumination":[0,100,0,0,0],"led":0}}
{"qid":9,"ok":1}
{"event":"cam","frame":0}
{"qid":9,"end":"reached","frames":100,"steppers":[{"stepperid":1,"position":4500},{"stepperid":2,"position":4500}]}
```

| Key | Default | Meaning |
|---|---|---|
| `xStart`, `yStart`, `zStart` | where the axis stands | first position; 0 is the position 0 |
| `xStep`, `yStep`, `zStep`, `nX`, `nY`, `nZ` | 0, 1 | the grid. `nZ` and `zStep` alone make a focus stack |
| `coordinates` | | places instead of a grid: `[{"x":100,"y":200},{"x":300,"y":400,"z":10}]` |
| `speed`, `acceleration` | 20000, 1000000 | of all moves |
| `tPre`, `tTrig`, `tPost` | 0, 1, 0 | ms from light on to the trigger, length of the trigger pulse, exposure |
| `illumination`, `led` | all 0 | brightness of lasers 0 to 4 and of the LED array; one picture for each that is not 0 |
| `zicZac` | 1 | 0 = every row in the same direction |
| `nonstop` | 0 | 1 = triggers on the way instead of stopping at each place |
| `hostTrigger` | 0 | 1 = the computer triggers the camera, see below |

| While it runs | Does |
|---|---|
| `{"stagescan":{"paused":1}}`, `{"paused":0}` | waits before the next move with the lights off, and goes on |
| `{"stagescan":{"stopped":1}}` | ends it; a Stop for one of its axes does the same |
| `{"stagescan":{"triggered":17}}` | with `hostTrigger`: the picture for the event `cam` with frame 17 has been triggered |

One scan runs at a time. Meanwhile everything that would move an axis is refused with `busy`. The scan ends at the first move that does not arrive and at a light that does not switch. Its end then has the reason, and `frames` says how many pictures were triggered.

#### Strobed sweep {#strobesweep}

One axis moves at constant speed, and the camera is triggered at fixed intervals. A laser can flash for some microseconds in each picture, so that the image stays sharp:

```json
{"task":"/motor_act","qid":10,"strobesweep":{"axis":1,"target":50000,"speed":20000,"periodUs":33333,"trigUs":100,
 "laser":4,"delayUs":1200,"widthUs":20}}
{"task":"/motor_act","strobesweep":{"stopped":1}}
```

| Key | Default | Range |
|---|---|---|
| `axis`, `target`, `speed` | 1, 0, 20000 | axis 0 to 3; target in steps, speed in steps per second |
| `periodUs` | 33333 | 2000 to 10,000,000, and at least `trigUs` + 500 |
| `trigUs` | 100 | 1 to 10,000 |
| `laser`, `delayUs`, `widthUs` | −1 = none | laser 0 to 9; start and length of the flash after the trigger |
| `latch`, `report` | 1, 16 | 1 = the position of each picture is sent, `report` of them per event (1 to 64) |
| `maxFrames` | 0 = no limit | number of pictures |

The event `sweep` brings the numbers `n` and the positions `x` of the pictures. The end has `frames`, `camera` (trigger pulses), `flashes`, `positions`, `latch` and `strobe`.

### `/motor_get` {#motor_get}

```json
{"task":"/motor_get","qid":11}
{"qid":11,"ok":1,"scan":0,"steppers":[{"stepperid":1,"position":123456,"moving":0,"homed":1,"limit":0,"fresh":1}]}
```

The reply has one entry for each axis that this board can move. There is nothing to select.

| Field | Meaning |
|---|---|
| `position` | steps; `null` until the motor board has reported once |
| `moving` | 1 = the motor turns, or a command is still open |
| `homed` | 1 = homed since the motor board has started |
| `limit` | the side that an end switch locks: −1, 1, or 0 for none |
| `fresh` | 0 = the motor board has not reported for 2 s |
| `scan` | 1 = a stage scan or a sweep runs |

### `/home_act` {#home_act}

```json
{"task":"/home_act","qid":12,"home":{"steppers":[{"stepperid":1,"speed":15000,"direction":-1,"timeout":20000}]}}
{"qid":12,"ok":1}
{"qid":12,"end":"reached","steppers":[{"stepperid":1,"position":0,"end":"reached"}]}
```

The axis drives to its end switch, goes off it again and calls that place 0.

| Key | Meaning |
|---|---|
| `speed` | steps per second, above 0. Needed |
| `direction` | −1 or 1, the side of the switch. Needed |
| `timeout` | ms until it gives up with the end `timeout`. Needed |
| `endstoppolarity` | level of the pressed switch, 0 or 1; without it the stored one |
| `endoffset` | steps to go after homing; must point away from the switch |
| `hardhome` | 1 = first squares up an axis with two motors at its mechanical stop |

## Lasers {#laser_act}

```json
{"task":"/laser_act","LASERid":1,"LASERval":512}
{"task":"/laser_act","LASERid":4,"strobe":{"enable":1,"delayUs":1200,"widthUs":20}}
```

| Key | Meaning |
|---|---|
| `LASERid` | 0 to 4. Needed |
| `LASERval` | brightness, 0 = off. 1024 is fully on at the usual resolution of 10 bits; `/laser_get` returns this value as `LASERmax` |
| `LASERFreq`, `LASERRes` | PWM frequency in Hz and resolution in bits; only for a laser on this board |
| `LASERdespeckle`, `LASERdespecklePeriod` | amplitude and period of the despeckling; only for a laser on this board |
| `servo` | 1 = the channel drives a servo, `LASERval` is its angle; only for a laser on this board |
| `strobe` | one flash per picture of a strobed sweep; one laser at a time |

With `"ok":1` the board that has the light has taken the value. `unreachable` means that it has not confirmed it, so the light can have any state. `/laser_get` lists all lasers with `LASERval` and, for those on the CAN bus, `node`, `LASERmax`, `LASERRes` and `LASERFreq`, or `error` for a node that does not answer.

## LED array {#ledarr_act}

```json
{"task":"/ledarr_act","led":{"action":"fill","r":255,"g":255,"b":255}}
{"task":"/ledarr_act","led":{"action":"single","ledIndex":12,"r":0,"g":0,"b":255}}
{"task":"/ledarr_act","led":{"action":"halves","region":"left","r":255,"g":0,"b":0}}
{"task":"/ledarr_act","led":{"action":"rings","radius":3,"r":0,"g":255,"b":0}}
{"task":"/ledarr_act","led":{"action":"off"}}
```

| `action` | More keys |
|---|---|
| `off`, `fill`, `on` | `r`, `g`, `b`, 0 to 255 |
| `single` | `ledIndex`, `r`, `g`, `b` |
| `halves` | `region`: `left`, `right`, `top` or `bottom` |
| `rings`, `circles` | `radius` |
| `status` | `status`: `idle`, `busy`, `warn`, `error`, `success`, `rainbow`, `on`, `off`. Only for an array on this board |
| any, on a board of the CAN bus | `brightness`, `patternId`, `patternSpeed`, `led_array` with `[{"r":1,"g":2,"b":3}, …]` |

`"node":31` sends the command to that LED board instead of the usual one. `/ledarr_get` returns `{"led":{"isOn":true,"count":64}}` for an array on this board; one on another board cannot be read.

## Galvo {#galvo_act}

```json
{"task":"/galvo_act","config":{"nx":256,"ny":256,"x_min":500,"x_max":3500,"y_min":500,"y_max":3500,
 "sample_period_us":1,"pre_samples":4,"fly_samples":16,"line_settle_samples":0,"enable_trigger":1,"bidirectional":false}}
{"task":"/galvo_act","galvo":{"x":2048,"y":2048}}
{"task":"/galvo_act","points":[{"x":1024,"y":2048,"dwell_us":1000}],"laser_trigger":"AUTO"}
{"task":"/galvo_act","stop":true}
```

The first request starts a scan, the second one goes to a place, the third one visits a list of up to 256 places, and the last one stops. `"circle":{"r":300,"freq_hz":250}` draws a circle, with `cx`, `cy`, `rx`, `ry`, `points`, `turns`, `trigger_every` and `phase_deg` if you need them. Positions are values of the converter from 0 to 4095. At the USB port of the galvo board itself `config` also takes `trig_delay_us`, `trig_width_us`, `frame_count`, `apply_x_lut`, `x_lut`, `overscan_samples` and `laser_blanking`. `/galvo_get` returns the present position and whether a scan runs.

## Motor drivers {#tmc_act}

```json
{"task":"/tmc_act","axis":1,"msteps":16,"rms_current":600,"sgthrs":100,"semin":5,"semax":2,"blank_time":24,"toff":4}
{"task":"/tmc_get","axis":1}
```

The settings of the TMC2209 of one axis: micro-steps, current in mA, and thresholds of the driver. They are stored on the board that has the driver. A value that is missing or 0 stays as it is. At the USB port of that board there are more keys: `stall_value`, `sedn`, `tcoolthrs`, `tpwmthrs_sps`, `en_spreadcycle`, `hstrt`, `hend`, `hold_mult_pct`, `reset` and `calibrate`. `/tmc_get` works only there; a HAT+ refuses it.

## State and settings

### `/state_get` {#state_get}

| Field | Meaning |
|---|---|
| `uc2` | number of the protocol, here 3 |
| `firmware`, `image`, `board` | version, name of the image, name of the board |
| `role` | `standalone`, `master` (main board of a CAN bus) or `node` |
| `node`, `node_default` | id on the CAN bus, and the id that the image has by itself |
| `mac` | address of the chip, the same for the whole life of the board |
| `uptime`, `heap` | seconds since the start, free memory in bytes |
| `dropped` | lines since the start that were no JSON object |
| `power` | HAT+: 1 = the CAN bus has power |
| `estop` | boards with an emergency stop: `active`, `polarity`, and `raw`, the level of the pin |

### `/state_act` {#state_act}

| Key | Does |
|---|---|
| `"restart":1` | restarts the board after the reply. With `"busrestart":1` it cuts the power of the CAN bus first, so that all boards restart |
| `"restart":1,"nodeId":11` | restarts that board of the CAN bus |
| `"power":0` | power of the CAN bus off, or on with 1 (HAT+) |
| `"estopPolarity":1` | level of the pressed emergency stop |
| `"resetPrefs":1` | forgets the stored settings of the board and restarts |

`/modules_get` lists what the image contains, for example `{"modules":{"motor":1,"laser":1,"strobesweep":1}}`.

### `/config_get`, `/config_set`, `/config_reset` {#config}

| Request | Does |
|---|---|
| `{"task":"/config_get"}` | returns which parts of the image are in use, `canRole` (0 without CAN, 1 main board, 2 node), `canNodeId` and `canMotorAxis` |
| `{"task":"/config_set","canRole":2,"canNodeId":14}` | stores the named values; they apply from the next start on |
| `{"task":"/config_reset"}` | forgets the stored values and restarts |

Stored values win over those of the image. They survive an update over the CAN bus and one over USB with an app image. A merged image, written from address 0x0, erases them.

## CAN bus

### `/can_get` {#can_get}

```json
{"qid":13,"ok":1,"nodeId":1,"canRole":1,"nmtState":5,"nmtStateStr":"OPERATIONAL",
 "bus":{"txErr":0,"rxErr":0,"txFailed":0,"busOffCount":0,"state":"running"}}
```

The error counters stay at 0 on a healthy bus. Rising numbers point to a missing terminating resistor or a loose cable.

### `/can_act` {#can_act}

| Request | Does |
|---|---|
| `{"scan":true}` | lists every board on the bus |
| `{"scan":true,"probeRange":false}` | lists only the boards that a route names |
| `{"restart":11}` | restarts node 11; 0 is this board |
| `{"setRemoteNodeId":12,"target":11}` | gives node 11 the id 12. With `"expectMac":"AA:…"` only if the address fits |
| `{"setRemoteNodeId":12,"byMac":"AA:BB:CC:DD:EE:FF"}` | gives the board with this address the id 12 |
| `{"nodeId":11}` | gives **this** board another id |
| `{"sdo":{"node":11,"index":8193,"sub":2,"op":"r","type":"i32"}}` | reads (`r`) or writes (`w`, with `value`) an entry of the [object dictionary](./canopen-object-dictionary.md). `index` is decimal; `type` is `u8`, `u16`, `u32` or `i32` |

A scan takes about a second. It returns this board as `master` and one entry per node:

```json
{"qid":14,"ok":1,"master":{"canId":1,"fwVersion":"v2026.2.0","fwImage":"esp32_UC2_canopen_master_release.bin","mac":"AA:BB:CC:DD:EE:FF","uc2":3},
 "scan":[{"canId":11,"deviceTypeStr":"motor","status":0,"statusStr":"idle","fwVersion":"v2026.2.0","fwImage":"esp32_seeed_xiao_esp32s3_can_slave_motor_release.bin","mac":"…","uc2":3},
         {"canId":20,"deviceTypeStr":"laser","status":1,"statusStr":"unreachable"}],"count":2}
```

`uc2` is the protocol of the node. If it is not 3, that board needs new firmware: the main board refuses its motors until then.

### `/route_get`, `/route_set` {#route}

A route says where a device is: on this board, on a node of the CAN bus, or nowhere.

```json
{"task":"/route_get"}
{"task":"/route_set","type":"MOTOR","id":0,"where":"REMOTE","nodeId":14,"subAxis":0,"persist":1}
{"task":"/route_set","reset":1}
```

| Key | Meaning |
|---|---|
| `type` | `MOTOR`, `LASER`, `LED`, `GALVO`, `HOME` or `TMC`. `MOTOR` also sets the routes for homing and driver of that axis |
| `id` | the `stepperid` or `LASERid` |
| `where` | `LOCAL`, `REMOTE` or `OFF` |
| `nodeId`, `subAxis` | for `REMOTE`: the node, 1 to 127, and the axis or channel on it, 0 to 3 |
| `persist` | 1 = keep it after a restart |
| `reset` | 1 = forget all stored routes |

Both commands return the whole table: `"routes":[{"type":"motor","id":0,"where":"remote","nodeId":14,"subAxis":0,"saved":true}, …]`. An example is [Standalone v4 as CAN satellite](../how-to/standalone-v4-as-satellite.md).

### `/ota_start` {#ota_start}

```json
{"task":"/ota_start","qid":15,"ota":{"nodeId":11,"size":1048576,"crc32":"0x1A2B3C4D"}}
```

This starts the update of a node with the new image in raw bytes after it. Use a [tool](../how-to/update-firmware-over-can.md) for it; how the exchange goes is in [Firmware updates](../explanation/firmware-update.md).

## Inputs, outputs and the GPIO board {#digital-io}

`"node":60` names the GPIO board on the CAN bus. A HAT+ needs it for the digital inputs and outputs; the crash sensor and the I²C bus it finds there without it. On a UC2 v3 or v4 leave `node` out to use the board's own pins.

| Request | Reply |
|---|---|
| `{"task":"/digitalout_act","digitaloutid":1,"digitaloutval":1}` | the same two values. −1 makes a short pulse |
| `{"task":"/digitalin_get","digitalinid":1}` | `{"digitalin":{"digitalinid":1,"digitalinval":0}}`, from a node without the outer `digitalin` |
| `{"task":"/gpio_get","node":60}` | `{"gpio":{"mode":0,"mean":1801,"sigma":3,"filtered":1802,"threshold":200,"trip":0,"estop":0, …}}` |
| `{"task":"/gpio_act","node":60,"threshold":200,"sensitivity":3,"mode":"auto"}` | settings of the crash sensor; also `reference` and `calibrate` |
| `{"task":"/i2c_act","node":60,"addr":68,"write":[36,0],"read":6,"delay":10}` | `{"status":2,"data":[ … ]}`; at most 35 bytes to write and 40 to read |

A change of an input comes as the event `gpio`, the emergency stop of the board that you talk to as the event `estop`.

## Status display {#display}

```json
{"task":"/display_act","display":{"name":"openuc2-metal-slope-23501","status":"Scanning 12/340","progress":3}}
```

| Key in `display` | Meaning | After a restart |
|---|---|---|
| `name` | upper line; `""` brings back `openuc2` | stays |
| `status` | line for messages; `""` clears it | empty |
| `progress` | bar from 0 to 100; −1 hides it | hidden |
| `on`, `flip`, `contrast` | panel on or off, picture upside down, 0 to 255 | stays |
| `splash` | 1 shows the firmware version again | |

A HAT+ finds an SSD1306 panel with 128 × 32 pixels at address 0x3C or 0x3D by itself. `/display_get` returns the same keys, and `"present":0` when there is none. With `"node":32` the command goes to the LED panel, which has more keys. Wiring and faults: [Status display (OLED)](../how-to/status-display.md).

## Others {#misc}

| Command | Keys |
|---|---|
| `/buzzer_act` | `{"buzzer":{"freq":2000,"duration":100,"beeps":3,"gap":80}}`, `{"buzzer":{"preset":"error"}}`, `{"buzzer":{"stop":true}}` |
| `/signal_act`, `/signal_get` | the status light: `{"signal":{"status":"idle","brightness":64}}` |
| `/fan_act`, `/fan_get` | `{"fan":{"mode":"auto"}}`, `{"fan":{"mode":"manual","wiper":48}}`, `{"fan":{"curve":[[35,127],[55,48],[75,0]]}}` |
| `/temp_get` | temperatures of the board in °C, `null` without a sensor |
| `/heat_act`, `/heat_get`, `/ds18b20_get` | heater: `active`, `target`, `Kp`, `Ki`, `Kd`, `timeout` |
| `/dac_act` | `dac_channel`, `frequency`, `offset`, `amplitude`, `divider`, `phase`, `invert`, `dac_value` |
| `/message_act` | `{"message":{"key":1,"value":0}}` makes the board send the event of a gamepad button |
| `/bt_scan`, `/bt_connect`, `/bt_disconnect` | gamepad over Bluetooth: `mac`, `psx` |
| `/joystick_act`, `/joystick_get`, `/ptz_act`, `/ptz_get` | only at the USB port of the gamepad or PTZ board itself |
