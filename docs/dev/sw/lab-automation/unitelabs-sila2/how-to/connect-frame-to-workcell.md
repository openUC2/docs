---
title: Connect a FRAME to a workcell
sidebar_position: 2
description: Switch on the SiLA 2 server of a FRAME, put it on the workcell network, teach the hand-over position and where each plate type lies, and check it step by step.
---

# Connect a FRAME to a workcell

*How-to.* For a FRAME running ImSwitch that should become a station in a SiLA 2 workcell. The
steps that move the stage or switch light on are marked; do them with the stage free and nobody
looking into the light path.

## 1. Switch the SiLA server on

In the FRAME's setup file (`~/ImSwitchConfig/imcontrol_setups/<your setup>.json`) add `"SiLa2"`
to `availableWidgets` and a `sila2` block, then restart ImSwitch:

```json
"sila2": {
  "serverName": "FRAME 12",
  "serverPort": 50052,
  "discovery": true
}
```

Check it in a browser or with curl:

```bash
curl http://<frame>:8001/imswitch/api/SiLa2Controller/getSiLA2Status
```

`running: true` and the UUID mean the server is up. All keys are in the
[reference](../reference/sila-features.md#setup).

## 2. Network

- The workcell must reach TCP port 50052 (gRPC) on the FRAME.
- Discovery uses mDNS (UDP 5353 multicast). The FRAME announces the address of each of its
  network interfaces (Ethernet, Wi-Fi) on that interface. Guest Wi-Fi, VPNs and separate VLANs
  often block multicast; then give the workcell the FRAME's address and port instead.
- Give the FRAME a fixed host name or address. The server UUID is derived from host name and
  port; set `serverUUID` in the `sila2` block if the host name will change.
- For TLS set `tls: true` with `certificateChain` and `privateKey` (paths or PEM text); the
  client then needs the CA certificate.

## 3. Teach the hand-over position (motion)

The robot puts the plate on the stage at the **loading position**. Teach it once:

1. In the ImSwitch UI, jog the stage until the stage insert sits where the gripper can reach it
   without touching the objective or the condenser. Lower Z if the gripper needs room.
2. Save the position, from the workcell (SiLA `StageController/TeachLoadingPosition`) or over
   HTTP:

```bash
curl -X POST "http://<frame>:8001/imswitch/api/PositionerController/setSampleLoadingPosition?useCurrent=true"
```

It is stored in the setup (`sampleLoadingPositionX/Y/Z` of the positioner, in the motor frame:
teach it again after the corner the stage homes to was changed). From now on
`PrepareForInput` and `PrepareForOutput` switch the light off and drive there.

## 4. Teach each plate type (motion)

So that the workcell can say "well B3", the microscope must know where plates of a type lie on
its stage: the position of the first well and the angle by which the plate is turned, the plate's
*placement*. It is measured once per plate type and kept in the setup
(`experiment.platePlacements`). The ImSwitch plate map uses the same placement: a plate type
placed there with *Place plate* is taught for the workcell too, and the other way round
([Work with a well plate](../../../../../usage/pro/frame/guides/day-2/well-plates/README.md)).
Why the placement is separate from the stage coordinates:
[Stage coordinates, plates and the home corner](../../../../../usage/pro/frame/explanations/stage-coordinates/README.md).

1. Put a plate of the type on the stage. Move the stage in the ImSwitch UI until the first
   well, A1, is centred in the live view.
2. Call `ExperimentController/SetPlateOrigin(Labware, Well)` with the plate's load name (see
   the `Labware` property, e.g. `corning_384_wellplate_112ul_flat`) and `A1`. This sets where
   the plate lies.
3. Move the stage in the ImSwitch UI to a well far from it, best the last one (`P24` on a
   384-well plate, `H12` on a 96-well plate), centre it in the live view and call
   `ExperimentController/SetPlateOrientation(Labware, Well)` with that well. This measures the
   angle.
4. Check with `MoveToWell` at a few wells spread over the plate (motion): each should be
   centred in the live view.

SetPlateOrigin and SetPlateOrientation take the current stage position and move nothing.
SetPlateOrientation is refused (validation error) when the distance between the two wells is
more than 5 % off the plate's, which means a well was named wrong. A well next to the named one
is not caught that way: check step 4.

:::caution Before SetPlateOrientation
Until the angle is measured, the plate is assumed to lie the way the ImSwitch plate map draws
plates. If the plate map does not show plates the way they lie, with A1 at the bottom right
instead of the top left (a FRAME whose stage homes at the front right, see
[the home corner](../../../../../usage/pro/frame/explanations/stage-coordinates/README.md#home-corner)),
every well but the taught one lies on the wrong side: do not call MoveToWell before
SetPlateOrientation, or turn the plate map round first.
:::

`CalibratedLabware` lists the taught plate types. Teach again after you change the stage insert,
after the stage offset was measured again (FRAME Calibration app) and after the corner the stage
homes to was changed. A plate origin taught before December 2026 (`sila2.plateOrigins`) is read
as the position of the plate's first well, with the angle of the plate map. If it was taught at
another well than A1, teach the plate type again; in any case call SetPlateOrigin once more
before SetPlateOrientation, since such an origin has no measured well.

## 5. Check it, in three rounds {#check}

`imswitch-sila-check` calls every SiLA command, the way the workcell will. Run it from any
computer that reaches the FRAME (it needs only `pip install unitelabs-sila` and ImSwitch's
`sila_check.py`). First see whether the FRAME is found on the network, with its LAN address:

```bash
imswitch-sila-check --list
```

```bash
imswitch-sila-check --discover --name "FRAME 12"
```

Or, without discovery:

```bash
imswitch-sila-check --host <frame> --port 50052
```

To click through the same commands by hand, open the FRAME in UniteLabs GroundControl:
[Try the FRAME in GroundControl](./try-in-groundcontrol.md).

Round 1 moves nothing and switches no light. Then, with the stage free:

```bash
imswitch-sila-check --host <frame> --port 50052 --motion --light --intensity 10
```

and only on purpose, because it drives every axis to its end switch:

```bash
imswitch-sila-check --host <frame> --port 50052 --home
```

`--teach` would overwrite the loading position and the placement of the 96-well plate type,
which the ImSwitch plate map uses too; leave it off on a taught instrument. `--json report.json`
writes the results to a file. Every `FAIL` line names the command and the error.

## 6. Hand it to the workcell

Give the workcell team the server name, UUID, address and port, the hand-over position name
(`Stage`) and the taught plate types. Their scheduler locks the microscope for each workflow;
while locked, the ImSwitch UI can watch and stop but not move or light up.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| The UI says *423 Locked* | A workcell holds the lock. Wait for its workflow, or after a crash free it: `curl -X POST http://<frame>:8001/imswitch/api/SiLa2Controller/releaseWorkcellLock` |
| Discovery finds nothing | Multicast blocked; connect by address. Check that `discovery` is `true`. |
| GroundControl lists the FRAME, but every request fails | The FRAME announced `127.0.0.1` (ImSwitch before 27 November 2026); see [GroundControl troubleshooting](./try-in-groundcontrol.md#troubleshooting). |
| `StageLimitReached` | The target lies outside the stage travel limits; the limit is the answer, check the plate placement or the position. |
| `PlateNotCalibrated` | Teach the plate type (step 4). From SetPlateOrientation: call SetPlateOrigin first, also for a plate type taught before December 2026. |
| Validation error from SetPlateOrientation | The two wells are more than 5 % farther apart or closer than on the plate, or it is the well SetPlateOrigin was taught at: check the well name and centre the well again. |
| MoveToWell ends beside the well, the more the farther from A1 | The angle was not measured, or measured at a neighbour of the well named: SetPlateOrientation again (step 4). |
| MoveToWell misses every well by about the same amount | The plate sits differently than when it was taught, or the stage offset was measured again since: SetPlateOrigin again. |
| `InstrumentBusy` | An acquisition, job or calibration runs in ImSwitch; wait or stop it. |
| `NotConfirmed` on RunJob | The job homes or changes the objective; run it with `Confirmed` set. |
| `getSiLA2Status` shows an `error` | The server did not start, e.g. the port is taken; the ImSwitch log has the details. |

## Let an AI agent test it as an outsider

Before handing a FRAME to a workcell team, let a coding agent that has never seen ImSwitch build
its own client, the way an integrator would. Give it only the running server and the
[UniteLabs client tutorial](https://docs.unitelabs.io/connector-development/tutorial/build-a-sila-client/):

> Build a test client that locates the SiLA server "FRAME 12" on the network by discovery,
> connects to it, and tests all of its endpoints, following the tutorial. Treat the server as a
> black box: learn its features from GetFeatureDefinition. Read every property, take a value
> from every observable property, call every command, and provoke every declared error.
> Report coverage, failures, and everything in the feature definitions that made the client
> hard to write.

Do this on the virtual microscope, or on a FRAME with the stage free. The first such run found
eight faults the built-in check had missed (see [Architecture](../explanation/architecture.md#testing-every-command)).
Fold what it finds into `imswitch-sila-check` (`imswitch/sila_check.py`), so the next run of the
check catches it too.
