---
title: Illumination board
sidebar_position: 40
description: Transmitted-light head of the FRAME - four concentric RGB LED rings and a white power LED on the CAN bus. Pinout, power budget, strobe, firmware.
---

# Illumination board

![Illumination board Rev. F](./img/illumination-iso.webp)

The light source above the sample. Four concentric rings of addressable RGB LEDs give brightfield, darkfield, DPC and other angle-coded patterns. A white 4000 K power LED in the centre does plain brightfield. A XIAO ESP32-S3 drives both and listens on CAN.

| | |
|---|---|
| Current revision | Rev. F, 2026-10-21 (adds the strobe switch). Rev. D and E are in shipped FRAMEs. |
| Controller | Seeed XIAO ESP32-S3 |
| RGB LEDs | 136 × SK6812-EC20 in 4 rings |
| White LED | 3-chip 2835, constant current (ZXLD1350), nominal 100 mA, PWM dimmed. [Full setting: about 200 mA](#white-led-full-setting) |
| Supply | 12 V from the bus. On-board buck (TPS54560) makes 4.7 V / 5 A for the LEDs |
| Firmware | `UC2_canopen_slave_led`, in the [web flasher](../flashing.md) as "LED / illumination satellite" |
| CAN node | 30. One node for both: the rings are the LED array, the white LED is laser id 4 on the masters. |
| Sources | [KiCad project](https://github.com/openUC2/FRAME-electronics-hardware/tree/main/kicad/illumination) - [schematic PDF](https://github.com/openUC2/FRAME-electronics-hardware/blob/main/kicad/illumination/OUTPUTS/for-humans/illumination.pdf) {/* - <a href={require("./ibom-illumination.html")} target="_blank">iBOM</a> */} |

## LED rings

| Ring | LEDs | Radius |
|---|---|---|
| inner ("Zernike") | 20 | 9.0 mm |
| middle | 28 | 12.25 mm |
| big | 40 | 15.5 mm |
| outer | 48 | 18.75 mm |

The data line runs from the inside to the outside, so LED index 0 is on the inner ring. The centre of the board is open for the white LED and its optics.

All 136 LEDs at full white would draw about 5.4 A, more than the 5 A the buck delivers. Keep full-white patterns below full brightness, or light only some of the rings. The LED rail is 4.7 V on purpose: the 3.3 V data signal from the XIAO is then still read as high by the SK6812.

## Connectors

![Top view with silkscreen](./img/illumination-top.webp)

| Ref | Type | Pin 1 → n | Use |
|---|---|---|---|
| J101 | JST XH 4, SMD side entry | CAN_L, CAN_H, +12 V, GND | bus. The pad numbers of this footprint run the other way round than on the through-hole jacks of the other boards. Go by the silkscreen, not by the pin number. |
| J102 | 4-pin header | GND, +5 V, DIM_WLED, NEOPIXEL | LED rail and both control signals, for driving an external light source or feeding signals in |
| J103 | 3-pin header (VDG) | +5 V, data, GND | NeoPixel chain continues here |
| J1301 | 3-pin fan header | GND, fan supply, tacho | fan. Supply voltage set by an MCP4017 digital potentiometer on I2C. |

## XIAO pinout

| XIAO pin | ESP32-S3 GPIO | Function |
|---|---|---|
| D0 | 1 | I2C SDA (fan potentiometer) |
| D1 | 2 | thermistor 1 (ADC) |
| D2 | 3 | NeoPixel data |
| D3 | 4 | white LED dimming (PWM, 10 kHz to 1 MHz) |
| D4 | 5 | CAN TX |
| D5 | 6 | CAN RX |
| D6 | 43 | I2C SCL |
| D7 | 44 | fan tacho |
| D8 | 7 | Rev. F: STROBE. Up to Rev. E: thermistor 4. |
| D9 | 8 | thermistor 3 (ADC) |
| D10 | 9 | thermistor 2 (ADC) |

The thermistors are 10 kΩ NTCs on the board, buffered by an LM324. Up to Rev. D, D0 and D1 were touch pads. They were removed in Rev. E.

## White LED strobe (Rev. F)

For stop-motion imaging while the stage moves, Rev. F can overdrive the white LED in short pulses. A MOSFET (Q101, gate on D8) pulls the LED cathode straight to ground and bypasses the constant-current driver.

- The peak current is not regulated. It is (12 V − V<sub>f</sub>) / (R103 + R105 + LED), roughly 0.3 to 0.5 A depending on the LED.
- The LED is rated 120 mA DC and 240 mA pulsed. Keep pulses at 10 to 20 µs and the duty cycle below 1 %.
- Pull DIM_WLED low first (driver off), then fire STROBE from a hardware timer (RMT or MCPWM). A software delay is not precise enough and a stuck-high pin kills the LED.
- R105 is fitted with 0 Ω for maximum light. 1 to 4.7 Ω lowers the peak.
- **Remove C304.** This capacitor (100 nF) is left over from the thermistor input and is still on the gate of Q101. With it the flash starts late, and a flash of 2 µs is missing.
- Measured on one board, flashes of 2, 5, 10 and 20 µs, in counts of a 12-bit camera:

  | | 2 µs | 5 µs | 10 µs | 20 µs |
  |---|---|---|---|---|
  | with C304 | 0 | 6 | 15 | 29 |
  | without C304 | 3 | 6 | 13 | 25 |

  Without C304 the light follows the length of the flash from the start. It does not fall off within 20 µs, so the 12 V supply holds.
- **The flash is about 1.4 times as bright as the lamp at its full setting, and about 2.5 times as bright as the LED at 100 mA.** The full setting is probably not 100 mA but about 200 mA, see [below](#white-led-full-setting). The light fits a peak current of about 0.3 A, as designed. This current is calculated from the light, not measured.
- C304 is not the reason (it was 1.6 times with it), and neither is the rise time of the LED: then the short flashes would be missing light. R105 is 0 Ω already, so more light needs a longer flash or a higher supply voltage.

## White LED: full setting

**The full setting probably drives the LED with about 200 mA. It is rated for 120 mA DC.** Until this is measured on your board, keep the lamp at or below 45 % (920 of 2047) when it stays on.

The driver (ZXLD1350) has an analog dimming input, ADJ: 1.25 V give the nominal 100 mA, and 2.5 V give 200 mA ([data sheet](https://www.diodes.com/datasheet/download/ZXLD1350.pdf), pages 2 and 15). DIM_WLED comes from a 3.3 V pin through 10 kΩ, so 100 mA are reached at 38 % already.

The light agrees with that. Relative to the setting of 25 %:

| Setting | 25 % | 50 % | 100 % |
|---|---|---|---|
| measured, on two days | 1 | 1.8 | 2.8 |
| expected with 68, 130 and 200 mA | 1 | 1.8 | 2.6 |
| expected with 25, 50 and 100 mA | 1 | 2.1 | 4.1 |

The expected values use the light curve in the data sheet of the LED, continued above 120 mA.

To measure the current, measure the voltage between TP106 (+12 V) and TP109. This is the voltage across R103 (1 Ω): 100 mV are 100 mA. Use a multimeter with the lamp on, and an oscilloscope for the flash.

## Solder jumpers

| Jumper | When closed |
|---|---|
| JP801 | 120 Ω CAN termination. Close only at a physical end of the bus. |
| JP802 | CAN activity LED |

## Firmware

| | |
|---|---|
| Env | `UC2_canopen_slave_led` |
| Pin map | [`main/config/UC2_canopen_slave_led/PinConfig.h`](https://github.com/youseetoo/uc2-esp32/blob/main/main/config/UC2_canopen_slave_led/PinConfig.h) |
| Bus | CANopen, 500 kbit/s, node 30 |
| USB | serial JSON over USB-CDC |

The pin map has D8 as STROBE (Rev. F). On older boards the same pin is the fourth thermistor.

Flash it as described in [Flashing the firmware](../flashing.md). Test commands, over USB or through the master:

```json
{"task":"/ledarr_act","led":{"action":"rings","radius":3,"r":0,"g":255,"b":0}}
{"task":"/ledarr_act","led":{"action":"halves","region":"left","r":255,"g":255,"b":255}}
{"task":"/ledarr_act","led":{"action":"off"}}
{"task":"/laser_act","LASERid":4,"LASERval":300}
```

The last line dims the white LED through the master. Directly on the board's USB port it is `LASERid` 0. All pattern options are in the [serial command reference](../../../sw/interface/reference/serial-commands.md#ledarr_act).

{/* iBOM switched off for now
## iBOM
<iframe width="100%" style={{aspectRatio: "16 / 9"}} src={require("./ibom-illumination.html")} title="Illumination board iBOM"></iframe>
*/}

---

Boards: [shop.openuc2.com](https://shop.openuc2.com). Questions: [openuc2.discourse.group](https://openuc2.discourse.group).
