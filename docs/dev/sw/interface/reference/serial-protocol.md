---
title: Serial protocol
sidebar_position: 1
description: How a program talks to a UC2 board over its serial port – lines, replies, ends, events and refusals of protocol 3.
---

# Serial protocol

*Reference. Every UC2 board speaks this protocol on its USB port: a single board, the main board of a CAN bus and each satellite.*

This page describes protocol 3. A program that follows it always knows whether the board has taken a command, how a move has ended, and why something was refused. UC2-REST and ImSwitch speak the protocol for you, so you need this page only for a program of your own or to read what goes over the cable. A board with older firmware answers with lines like `++` and `--`; [Move to protocol 3](../how-to/move-to-protocol-3.md) tells what to do then.

Six drawings on this page show who sends what: [the first request](#first-request), [a move](#acknowledgements), [a Stop](#stop), [a refusal](#refusals), [a scan](#scan) and [an event](#events). To print them, take [the sheet with all six](../img/serial-protocol.svg).

## Lines {#lines}

In both directions one line is one JSON object, without line breaks inside. A release image sends nothing else on the port. A debug image also prints log lines, which do not start with `{`, so skip those.

| Item | Value |
|---|---|
| Port | USB serial converter of the board (CP2102, CH340), or the native USB port of an ESP32-S3 (XIAO) |
| Speed | 921600 baud on the HAT+ (`UC2_canopen_master`), 115200 on the UC2 v3 and v4; without meaning on a native USB port |
| Longest line | 8191 bytes |
| Waiting requests | 16; one more is refused with `busy` |

Opening the port restarts most ESP32 boards. The board sends `{"event":"start"}` when it is ready, after 2 to 5 s. If your program connects to a board that was already running, this line does not come, so ask with `/state_get` until an answer arrives. Release the reset lines properly: a program that sets DTR and RTS one by one can hold the board in reset. pyserial's defaults are right.

Every request has a `task`, the name of the command, and a `qid`, a positive number that you count up and do not use twice:

```json
{"task":"/state_get","qid":1}
```

A request without a `qid` runs too, but its reply has `"qid":0`, and a move without one never tells you that it has ended. A line that is no JSON object is dropped. The board cannot answer it, because it does not know the `qid`, so it counts such lines in `dropped` of `/state_get`.

## Reply, end and event {#acknowledgements}

The board sends three kinds of line, and one key tells them apart.

| Kind | Has | Comes |
|---|---|---|
| reply | `qid` and `ok` | exactly once per request, as soon as it is checked |
| end | `qid` and `end` | exactly once per accepted move, jog, homing or scan, when it is over |
| event | `event`, no `qid` | when something happens that you did not ask for |

A move therefore looks like this. The reply says that the move has started, the end where it stopped and why:

```json
{"task":"/motor_act","qid":5,"motor":{"steppers":[{"stepperid":1,"position":1000,"speed":20000}]}}
{"qid":5,"ok":1}
{"qid":5,"end":"reached","steppers":[{"stepperid":1,"position":1000,"end":"reached"}]}
```

<div className="gross">

![A move: request, reply when it has started, a question for the position on the way, and the end when the axis is at its target](../img/serial-move.svg)

</div>

The reply always comes before the end, and neither is ever dropped. The end can follow at once, for example when the axis stands at its target already. Requests are answered one after the other, in the order in which they came. Only the bus scan, which takes about a second, lets later requests pass, so that a Stop does not have to wait.

| `end` | Means |
|---|---|
| `reached` | the axis is at its target, or homed |
| `stopped` | a Stop ended it |
| `limit` | an end switch closed; the axis can now go away from it, but not on |
| `replaced` | a newer command took the axis over |
| `timeout` | homing found no end switch in the time you gave |
| `error` | the axis did not get there, or its motor board has not answered for 3 s |

With several axes in one request, the request ends when all of them are over. Its `end` is `reached` if all arrived, else the word of the first axis that did not.

### A Stop {#stop}

A Stop has a reply of its own, which comes when the axis stands and says where. The move that it has ended gets its end as well, with the word `stopped`. Which of the two lines comes first is open, so do not rely on an order.

<div className="gross">

![A Stop: the reply comes when the axis stands, and the stopped move gets its end](../img/serial-stop.svg)

</div>

## Refusals {#refusals}

With `"ok":0` the board has done nothing. `error` is one word for your program and `message` a sentence for people:

```json
{"qid":6,"ok":0,"error":"limit","message":"axis 1 stands on the end switch of its minus side"}
```

<div className="gross">

![A refused request: the reply has ok 0 and one word for the reason, and nothing goes to the motor](../img/serial-refused.svg)

</div>

| `error` | Means |
|---|---|
| `bad_request` | the request makes no sense as it is, for example a move without a speed |
| `unknown_task` | this image has no such command |
| `busy` | not now: a scan or an update runs, or too many requests wait |
| `limit` | an end switch locks this direction |
| `unreachable` | the board on the CAN bus that does this did not answer, or its firmware does not fit |
| `estop` | the emergency stop is pressed |

A Stop is never refused for one of these reasons. If a motor board does not confirm it within half a second, the reply is `unreachable`, and you must assume that the motor still turns. `/ota_start` has words of its own, because it is followed by raw bytes instead of lines; see [Firmware updates](../explanation/firmware-update.md).

## The first request {#first-request}

Ask `/state_get` first, and go on only if `uc2` is the number your program was written for:

<div className="gross">

![Connecting: the program asks who the board is, and UC2-REST compares the protocol number](../img/serial-connect.svg)

</div>

```json
{"task":"/state_get","qid":1}
{"qid":1,"ok":1,"uc2":3,"firmware":"v2026.2.0","image":"esp32_UC2_canopen_master_release.bin","board":"UC2_canopen_master","role":"master","node":1,"node_default":1,"mac":"AA:BB:CC:DD:EE:FF","uptime":12,"heap":132328,"dropped":0}
```

`uc2` is the number of the protocol. It goes up with every change that an older program, or an older board on the bus, would get wrong. The main board and all boards on its CAN bus must have the same number: a main board does not move the motor of a node with another one, but it can update it. The bus scan names the number of every node.

## A scan {#scan}

The main board can run a whole [stage scan](./serial-commands.md#stagescan) alone: it moves the axes, switches the light and triggers the camera. The scan has one reply and one end like a move, and in between the event `cam` says for every picture that the camera was triggered. If no trigger cable leads to the camera, `"hostTrigger":1` turns this round: the event then asks the computer to trigger, and the board waits until the computer reports that it has done so.

<div className="gross">

![A stage scan: for every picture the board moves, switches the light on, triggers and switches the light off](../img/serial-scan.svg)

</div>

## Events {#events}

Events come without a request. If your program reads too slowly, the board drops events, never replies or ends, and the next event then has `lost`, the number of events that are missing before it.

<div className="gross">

![An event: the gamepad has moved X, and the board says where the axis stands now](../img/serial-event.svg)

</div>

| `event` | Fields | Comes when |
|---|---|---|
| `start` | | the board has started and takes requests |
| `position` | `steppers`: `stepperid`, `position`, `moving` | axes have moved since the last one, whoever moves them: 20 times a second on the way, and once when they stand; also the first report of an axis after a start |
| `estop` | `active` | the emergency stop was pressed or released |
| `gpio` | `node`, `estop`, `trip`, … | an input of the GPIO node changed |
| `cam` | `frame` | a stage scan has triggered the camera, or the host should do it now |
| `sweep` | `n`, `x` | a strobed sweep: numbers of its pictures and the position of each |
| `axis` | `axis`, `fault`, `posErrSteps`, … | an axis with an encoder has a fault; over CAN also the `node` |
| `encoder`, `calibration`, `encoder_table` | | answers of the closed loop, when asked for |
| `laser`, `led` | `LASERid`, `LASERval`; `state` | the gamepad has switched a light |
| `message` | `key`, `data` | a button of the gamepad: 1 triangle, 2 cross, 3 circle, 4 square |
| `ptz`, `ptz_raw`, `ptz_frame` | | the PTZ keyboard |
| `temperature` | `what`, `state`, `meanC`, `maxC` | the illumination board gets hot, or is cool again |

So you can follow a move, a scan or the gamepad without asking, as with the automatic position report of G-code controllers. `/motor_get` tells the positions at any other time, for example when your program starts.
