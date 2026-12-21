# ImSwitch Advanced Documentation

These pages go beyond the [Quickstart](../01_Quickstart.mdx). Do the Quickstart first, so that you know that your installation works before you change it.

## Set up and configure

[Installation](./01_Installation/README.md) describes the openUC2 OS image, which already contains ImSwitch. [Usage](./02_Usage/README.md) covers the connection to the UC2 electronics over serial or CANopen, the link to Micro-Manager and updates. Read [Configuration](./03_Configuration/README.md) before you connect hardware: it explains the JSON files that tell ImSwitch which cameras, stages and lasers exist.

Some devices need drivers of their own. They are listed under [Device-Specific](./05_Device-Specific/README.md), for example the [Daheng cameras](./05_Device-Specific/Daheng-Camera.md).

## Automate and analyse

The [tutorials](./04_Tutorials/README.md) show how to control the microscope from [Jupyter notebooks](./04_Tutorials/Jupyter-Workflows.md) and how to [process images](./04_Tutorials/Image-Processing.md) with Napari. If you want to control ImSwitch from another computer, use the [ImSwitch client](./05_Device-Specific/ImSwitch-Client.md), a Python wrapper for the REST API.

To talk to the UC2 electronics without ImSwitch, start with the [first serial command](../../interface/tutorials/first-serial-command.md) or the [first steps in Python](../../interface/tutorials/python-first-steps.md).

## Experimental features

The [experimental pages](./06_Experimental/README.md) describe features under development, such as running without a graphical interface on small computers. They are for developers and testing only.

Questions are welcome in the [forum](https://openuc2.discourse.group/). The boards themselves are described under [Electronics](../../../hw/electronics/README.mdx).
