---
title: Development
sidebar_position: 6
---

# Developing the adapter

Source: [openUC2/openUc2MicroManagerDeviceAdapter](https://github.com/openUC2/openUc2MicroManagerDeviceAdapter)
(C++, MIT licence). Its `Readme.md` has the full details; this page is the overview.

## Building

The adapter builds against a checkout of [micro-manager/mmCoreAndDevices](https://github.com/micro-manager/mmCoreAndDevices),
which provides the device API (`MMDevice`) and the build settings. The DLL has to be built for the same device
interface version as the Micro-Manager you load it into, so use the mmCoreAndDevices commit that matches your
Micro-Manager (for a current nightly build: `main`).

On Windows, with Visual Studio 2022 (C++ workload, v143 toolset):

```powershell
git clone https://github.com/micro-manager/mmCoreAndDevices C:\src\mmCoreAndDevices
```

```powershell
git clone https://github.com/openUC2/openUc2MicroManagerDeviceAdapter C:\src\openUc2MicroManagerDeviceAdapter
```

```powershell
msbuild C:\src\openUc2MicroManagerDeviceAdapter\openUC2.vcxproj /p:Configuration=Release /p:Platform=x64 /p:MMCoreAndDevicesDir=C:\src\mmCoreAndDevices /p:SolutionDir=C:\src\out\
```

The result is `C:\src\out\build\Release\x64\mmgr_dal_openUC2.dll`. Run `msbuild` from a "Developer PowerShell for
VS 2022". On Linux and macOS the adapter builds with the autotools build of mmCoreAndDevices
(`DeviceAdapters/OpenUC2/Makefile.am`).

Settings that rarely change (default stepper ids, step size, speeds, timeouts, the expected firmware name) are in
`UC2Defaults.h`.

## Tests

- **Simulator tests:** `tests/UC2FirmwareSim` is a Micro-Manager serial port device that behaves like the firmware
  (answers with query ids, move and done messages, homing, lasers, LED matrix, stage scans) and can inject faults
  (no answer, missing done messages, old firmware, emergency stop, joystick moves, triggered endstops, unknown
  commands). `tests/test_adapter_sim.py` runs 33 tests with [pymmcore](https://pypi.org/project/pymmcore/), no
  hardware needed.
- **Hardware smoke test:** `tests/test_adapter_hardware.py` runs against a real board: small moves that return to the
  start, a short stage scan, the objective slider, laser and LED status. It never homes and only ever switches
  lights off.
- **CI:** every push builds the adapter on Windows, runs the simulator tests, compiles all sources with gcc on Linux
  and uploads the DLL as an artifact.

## Protocol

The adapter speaks the serial protocol of firmware from before December 2026. The points below describe that
protocol; what protocol 3 has in their place is in
[Move to protocol 3](../interface/how-to/move-to-protocol-3.md).

- Every command carries a query id (`"qid"`), which the firmware sends back in its answers; that's how answers are
  matched to commands. Firmware without query ids still works.
- A move is acknowledged, then the board reports positions and `isDone` per axis and `"state":"done"` for the command.
- Errors come back as `{"return":0,"error":...}`; an unknown command as `{"qid":-1,"success":-1}`.
- Stage scans: `/motor_act` with `stagescan.coordinates` (absolute steps on steppers 1/2/3), `tPre`, `tTrig`,
  `tPost`; the board sends `{"cam":1,"frame":n}` per point and a summary at the end.

## Bringing a new version into Micro-Manager

Micro-Manager builds the adapter from `DeviceAdapters/OpenUC2` in mmCoreAndDevices. New versions get there through
a pull request to [micro-manager/mmCoreAndDevices](https://github.com/micro-manager/mmCoreAndDevices). The script
`tools/sync_to_mmcoreanddevices.py` in the adapter repository copies the adapter into a checkout and checks
the build files (all sources listed in `Makefile.am` and the Visual Studio project, include names with the exact
case for Linux, project GUID unchanged). Tests, example configurations and CI files stay in the adapter repository.

### With the GitHub Action

In the adapter repository, open **Actions → copy to mmCoreAndDevices → Run workflow**. The workflow

- brings `main` of the fork [openUC2/mmCoreAndDevices](https://github.com/openUC2/mmCoreAndDevices) up to date
  with upstream,
- copies the adapter with the script and compiles it with gcc,
- force-pushes one commit to the branch `openuc2-adapter-update` of the fork.

The run summary links to the pull request against `micro-manager/mmCoreAndDevices`. A pull request that is already
open from that branch is updated by the next run. The branch is rewritten on every run, so make changes in the
adapter repository, not on that branch.

The workflow needs the repository secret `MMCAD_FORK_TOKEN` in the adapter repository: a fine-grained personal
access token for `openUC2/mmCoreAndDevices` with **Contents** and **Workflows** read and write. Workflows is
needed because syncing the fork with upstream also brings upstream's own workflow files.

### By hand

1. Fork `micro-manager/mmCoreAndDevices` (or use an existing fork) and clone it. Add the original as `upstream`
   and start a branch from its `main`:

   ```powershell
   git remote add upstream https://github.com/micro-manager/mmCoreAndDevices
   ```

   ```powershell
   git fetch upstream; git switch -c openuc2-update upstream/main
   ```

2. Copy the adapter and stage it (`--stage` records case-only renames correctly on Windows and macOS):

   ```powershell
   python C:\src\openUc2MicroManagerDeviceAdapter\tools\sync_to_mmcoreanddevices.py . --stage
   ```

3. Build `DeviceAdapters\OpenUC2\openUC2.vcxproj` inside the checkout and run the simulator tests against that DLL.
4. Commit, push the branch to your fork and open a pull request against `micro-manager/mmCoreAndDevices` `main`.
   Describe what changed for users, especially changed device or property names.

Once the pull request is merged, the next Micro-Manager nightly build contains the new version.
`python tools/sync_to_mmcoreanddevices.py PATH --check` shows whether a checkout has the current version
(exit code 1 if not).
