# Light-Sheet Add-On

With the Light-Sheet Add-On you build a fluorescence microscope that lights only a thin slice of the sample. You record slice by slice and put the images together to a picture in 3D.

A cylindrical lens shapes a laser beam into a thin sheet of light. It enters the sample from the side, at a right angle to the direction in which the objective looks. Only the plane in focus is lit, and everything in front of it and behind it stays dark. The sample is therefore exposed to much less light than in an ordinary fluorescence microscope, it bleaches more slowly, and the image is free of blurred light from other planes. To record a volume, motorised stages move the sample through the sheet in small steps.

## Tutorials

[Build the light-sheet microscope](./01_light_sheet_microscope.md) first. Then [prepare and mount a sample](./04_LightSheetSample.md); it has to be transparent, because light enters from one side and leaves at another. The [calibration](./05_LightsheetCalibration.md) brings the sheet and the focus of the objective to the same place. This step decides how sharp your images become.

## What you need

| Part | What it's for |
|---|---|
| Laser diode, 488 nm | Excites the fluorescence |
| Lens f = 25 mm and cylindrical lens f = 100 mm | Expand the beam and shape the sheet |
| Mirror | Steers the beam into the sample |
| 10× infinity objective, emission filter, camera with tube lens | Record the image |
| 4× objective with RMS mount | Focuses the sheet into the sample |
| Electronic Z stage | Focus of the camera |
| Electronic XYZ stage and sample chamber | Move and hold the sample |
| LED matrix | Bright field for the alignment |
| Main board with USB, PS4 controller | Control the stages and the light |

The cubes and base plates come from the [CoreBox](../corebox/index.md).
