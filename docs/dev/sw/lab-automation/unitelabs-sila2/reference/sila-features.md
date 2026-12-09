---
title: SiLA features of ImSwitch
sidebar_position: 1
description: Every SiLA 2 feature, command, property and error the ImSwitch server offers, the setup keys and the check client's flags.
---

# SiLA features of ImSwitch

*Reference.* Positions are stage µm, the coordinates the ImSwitch UI shows
([stage coordinates](../../../../../usage/pro/frame/explanations/stage-coordinates/README.md)).
The loading position is stored in the setup in the motor (device) frame; the LoadingPosition
property reports it in stage µm like every other position. Times are ms unless noted. An empty
detector or illumination name means the first one of the setup. Observable commands report
progress and return when done.

## Stage Controller

`org.openuc2/microscopy/StageController/v1`

| Element | Kind | Parameters → responses | Errors |
|---|---|---|---|
| Position | property | → Position `{X, Y, Z}` | NotAvailable |
| LivePosition | observable property | → Position, twice per second | NotAvailable |
| TravelLimits | property | → list of `{Axis, Minimum, Maximum}`; axes without limits are not listed | NotAvailable |
| LoadingPosition | property | → Position where hand-over drives the stage | NotAvailable |
| MoveTo | command | X, Y → Position (Z stays) | StageLimitReached, InstrumentBusy, NotAvailable |
| MoveFocusTo | command | Z → Position | StageLimitReached, InstrumentBusy, NotAvailable |
| MoveBy | command | X, Y, Z (relative; 0 = axis stays) → Position | StageLimitReached, InstrumentBusy, NotAvailable |
| MoveToLoadingPosition | command | → Position | InstrumentBusy, NotAvailable |
| TeachLoadingPosition | command | current position becomes the loading position, saved | NotAvailable |
| Home | observable command | → Position; Z first and lifted, then X, Y to the end switches | NotAvailable, InstrumentBusy |
| Stop | command | stops every axis | NotAvailable |

## Imaging Controller

`org.openuc2/microscopy/ImagingController/v1`

| Element | Kind | Parameters → responses | Errors |
|---|---|---|---|
| Detectors | property | → cameras that take images | |
| ExposureTimes | property | → list of `{Detector, ExposureTime}` | |
| IlluminationSources | property | → list of LED / laser names | |
| Illumination | property | → list of `{Source, Enabled, Intensity, MinimumIntensity, MaximumIntensity, Units, Wavelength}` | |
| Objectives | property | → list of `{Slot, Name, Magnification, NumericalAperture, PixelSize}` | NotAvailable |
| CurrentObjective | property | → slot index | NotAvailable |
| SnapImage | command | Detector, MaxSize (px, 0 = full) → Width, Height, Image (JPEG, 8 bit, min–max scaled) | UnknownDevice, NotAvailable |
| SaveImage | command | Detector, Name → FilePath (OME-TIFF at full bit depth in `<data>/SiLA`) | UnknownDevice, NotAvailable |
| SetExposureTime | command | Detector, ExposureTime (ms) | UnknownDevice, NotAvailable |
| SetIllumination | command | Source, Intensity (units and range of the source), Enabled | UnknownDevice, NotAvailable, ValidationError |
| SwitchOffIllumination | command | every source off | |
| Autofocus | observable command | Range (±µm, ≤ 1000), Step (µm) → FocusPosition; refused while a scan runs | NotAvailable, InstrumentBusy |
| MoveToObjective | observable command | Slot → CurrentObjective; the turret moves, Z follows the focus offset | NotAvailable, InstrumentBusy, UnknownDevice |

## Experiment Controller

`org.openuc2/microscopy/ExperimentController/v1`

| Element | Kind | Parameters → responses | Errors |
|---|---|---|---|
| Labware | property | → plate load names the microscope knows | NotAvailable |
| CalibratedLabware | property | → plate types with a placement, also those taught as an origin before December 2026 | |
| ExperimentStatus | property | → idle, running, paused, stopping | NotAvailable |
| LastDataPath | property | → folder of the last experiment | NotAvailable |
| ExperimentSchema | property | → JSON schema of StartExperiment's input | |
| SetPlateOrigin | command | Labware, Well; the stage is centred over that well (usually A1). Sets where the plate lies; its angle stays as measured before, for a new plate type as the ImSwitch plate map draws plates. Moves nothing; saved | UnknownDevice, NotAvailable |
| SetPlateOrientation | command | Labware, Well; the stage is centred over a second well far from the first, e.g. the last one (P24 on a 384-well plate). Fits position and angle to the wells measured for this plate type. Moves nothing; saved | UnknownDevice, PlateNotCalibrated, NotAvailable, ValidationError |
| MoveToWell | command | Labware, Well (one well) → Position; X and Y move, Z stays | UnknownDevice, PlateNotCalibrated, StageLimitReached, InstrumentBusy, NotAvailable |
| ImageWells | observable command | Labware, Wells, Illumination, Intensity, ExposureTime, Autofocus → DataPath. One field at the centre of each well | UnknownDevice, PlateNotCalibrated, InstrumentBusy, NotAvailable, ValidationError |
| ScanWells | observable command | Labware, Wells, FieldsX, FieldsY (1–50 each), Overlap (0–0.9 of a field), Illumination, Intensity, ExposureTime, Autofocus → DataPath. FieldsX × FieldsY fields around the centre of each well, with the field of the objective in the beam; 1 × 1 is the centre | UnknownDevice, PlateNotCalibrated, InstrumentBusy, NotAvailable, ValidationError |
| StartExperiment | command | Experiment (JSON, as ImSwitch's `startWellplateExperiment`) → Name; returns at once | InstrumentBusy, NotAvailable, ValidationError |
| PauseExperiment, ResumeExperiment, StopExperiment | command | | NotAvailable |

The placement is the one the ImSwitch plate map uses (*Place plate*): a plate type placed in
either is taught for both. `Wells` is a list with at least one entry; each entry is a well
(`"B3"`), a range (`"A1:B3"`, the block from A1 to B3), a row (`"C"`), a column (`"12"`) or
`"all"`. ImageWells and ScanWells run one ImSwitch experiment with one region and one OME-Zarr
per well; with Autofocus the software autofocus runs at each well (±50 µm in 5 µm steps). The
light is off afterwards and the stage stays at the last well. How to teach a plate type:
[Connect a FRAME to a workcell](../how-to/connect-frame-to-workcell.md#4-teach-each-plate-type-motion);
the same from the plate map: [Work with a well plate](../../../../../usage/pro/frame/guides/day-2/well-plates/README.md).

## Job Controller

`org.openuc2/microscopy/JobController/v1` — runs jobs saved in the ImSwitch Aufgaben app.

| Element | Kind | Parameters → responses | Errors |
|---|---|---|---|
| Jobs | property | → saved jobs and bundled examples | NotAvailable |
| JobStatus | property | → idle, running, paused, finished, failed, aborted | NotAvailable |
| RunJob | observable command | Name, Parameters (JSON object or empty), Confirmed → DataPath (empty without images) | UnknownDevice, InstrumentBusy, NotConfirmed, JobFailed, NotAvailable, ValidationError |
| AbortJob | command | stops the running job, the stage and the light | NotAvailable |

## Labware Transfer Site Controller

`org.silastandard/instruments.labware.transfer/LabwareTransferSiteController/v1` — the passive
side of the SiLA standard hand-over. One handover position (default `Stage`, sub-position 1),
one internal position.

| Element | Kind | Parameters | Does |
|---|---|---|---|
| AvailableHandoverPositions | property | | `[{Position: "Stage", SubPosition: 1}]` |
| NumberOfInternalPositions | property | | 1 |
| PrepareForInput | observable command | HandoverPosition, InternalPosition, LabwareType, LabwareUniqueID | light off, stage to the loading position; refused while a plate is on the stage |
| LabwareDelivered | command | HandoverPosition | the plate is on the stage |
| PrepareForOutput | observable command | HandoverPosition, InternalPosition | light off, stage to the loading position |
| LabwareRemoved | command | HandoverPosition | the stage is empty |

Out of order: `InvalidCommandSequence`. An unknown handover position or an internal position
other than 1: validation error. Busy: `InstrumentBusy`.

## Lock Controller

`org.silastandard/core/LockController/v2`

| Element | Kind | Parameters | Errors |
|---|---|---|---|
| IsLocked | observable property | | |
| LockServer | command | LockIdentifier, Timeout (s; 0 = until unlocked) | ServerAlreadyLocked |
| UnlockServer | command | LockIdentifier | ServerNotLocked, InvalidLockIdentifier |

While locked, the ImSwitch HTTP API answers *423 Locked* to requests that move, switch light or
start something; reads (`get…`, `is…`, `list…`) and stops (`stop…`, `cancel…`, `abort…`) stay
open. The timeout runs from the workcell's last call. Between SiLA clients the lock is
advisory.

![What the lock allows](../img/workcell-lock.svg)

## Errors

| Error | Meaning |
|---|---|
| StageLimitReached | The target lies outside the stage travel limits |
| InstrumentBusy | Another acquisition, job or calibration runs |
| UnknownDevice | No camera, light, labware, well, objective or job of that name |
| NotAvailable | The setup has no hardware or controller for this |
| PlateNotCalibrated | No placement for this plate type (SetPlateOrigin, or *Place plate* in the plate map); from SetPlateOrientation also when no well was measured yet, as for an origin taught before December 2026 |
| NotConfirmed | The job has ask-first steps; run it with Confirmed |
| JobFailed | The job ended failed or aborted, or asked an operator question |
| InvalidCommandSequence | Hand-over calls out of order |
| ValidationError (SiLA) | Malformed input: bad JSON, an empty well list, FieldsX, FieldsY or Overlap out of range, an intensity out of range, an unknown handover position; from SetPlateOrientation the well SetPlateOrigin was taught at, or two wells more than 5 % farther apart or closer than on the plate (a well named wrong) |

## Setup keys {#setup}

`sila2` block of the setup JSON:

| Key | Default | Meaning |
|---|---|---|
| `enabled` | `true` | Start the server |
| `serverName`, `serverDescription`, `serverVersion`, `vendorUrl` | | Reported to clients |
| `serverHost`, `serverPort` | `0.0.0.0`, `50052` | Bind address |
| `serverUUID` | derived from host name and port | Fixed server UUID |
| `discovery` | `true` | mDNS announcement, with the address of each network interface |
| `tls`, `certificateChain`, `privateKey` | off | TLS |
| `cloudEndpoint`, `cloudPort` | none, 443 | UniteLabs cloud connection; none = local network only |
| `handoverPositionName` | `Stage` | Name of the handover position |
| `plateOrigins` | `{}` | Before December 2026 SetPlateOrigin wrote `[dx, dy]` µm per plate type here. Read as the position of the plate's first well, with the plate map's angle, while the plate type has no placement; no longer written |

The loading position is `sampleLoadingPositionX/Y/Z` in the positioner's `managerProperties`
(device frame). Plate placements are kept in the `experiment` block, shared with the plate map:
`experiment.platePlacements` holds per plate type `a1` (stage µm of the first well),
`angle_deg`, the measured `wells` and when they were measured; `experiment.plateMapRotationDeg`
(0 or 180) turns the plate map and is the angle a plate type gets when it is placed at one well
before its angle was measured.

## HTTP endpoints

| Endpoint | Does |
|---|---|
| `GET SiLa2Controller/getSiLA2Status` | Server state, UUID, address, lock, plate on the stage, plate types with a placement (`calibratedPlates`) |
| `POST SiLa2Controller/releaseWorkcellLock` | Frees a lock left by a crashed workcell |
| `GET PositionerController/getSampleLoadingPosition` | The loading position (device frame) |
| `POST PositionerController/setSampleLoadingPosition` | Teach it (`useCurrent=true`, or `x`, `y`, `z`) |
| `GET ExperimentController/getPlatePlacement?load_name=…` | A plate type's placement: first well, `a1` (stage µm), `angle_deg`, whether it was measured |
| `POST ExperimentController/setPlatePlacement` | Measure it from wells the stage was centred over, `{"load_name": …, "wells": {"A1": [x, y], "P24": [x, y]}}`, or from three points on one well's rim (`rim_well`, `rim_points`); moves nothing |
| `GET ExperimentController/resetPlatePlacement?load_name=…` | Forget it |
| `GET ExperimentController/getPlateWells?load_name=…&wells=A1:B3` | Stage µm of typed wells, where the placement puts them |

## Check client flags

`imswitch-sila-check [--list] [--host H --port P | --discover --name N | --discover --uuid U] [--tls --ca CA.pem] …`

Needs only the `unitelabs-sila` Python package, so it runs on any computer that reaches the
microscope.

| Flag | Adds |
|---|---|
| `--list` | Only lists the SiLA servers announcing themselves on the network |
| (none) | Properties, every feature definition, snaps, exposure, the refusals, the lock; nothing moves, no light |
| `--motion` | Small relative moves, loading position, MoveToWell, the objective, the hand-over |
| `--light` | Illumination at `--intensity` |
| `--motion --light` | Autofocus, ImageWells (A1, A2), ScanWells (A1, 2 × 2 fields), RunJob (`--job`) |
| `--teach` | Overwrites the loading position and the placement of the 96-well plate type: SetPlateOrigin at A1 (the current position), with `--motion` also SetPlateOrientation at A2. The plate map uses the same placement. Toggles the server-initiated connection mode and sets it back |
| `--home` | Homing |
| `--json FILE` | Writes the results |
