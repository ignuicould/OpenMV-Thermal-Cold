# OpenMV Thermal Cold
A thermal imaging tool built with the OpenMV H7 (w/ LCD) and FLIR Lepton sensor. Designed to pinpoint cold spots and insulation voids in residential buildings during extreme cold events.

![OpenMV Thermal Energy Auditor](/img/cover.jpg)

## The Problem

Standard building inspections often miss small but significant air leaks. Electrical outlets on exterior walls, gaps in window trim, and attic hatches can "bleed" heat, significantly increasing energy bills during arctic freezes.

## The Solution

This project uses a FLIR Lepton thermal sensor to identify cold spots and overlays a real-time "blue-layer" visualization on the OpenMV LCD Shield. Unlike standard thermal cameras that show a rainbow of colors, this script specifically highlights the **objects** causing the heat loss, making it easier for non-experts to identify draft sources.

## Hardware Requirements

* **OpenMV Cam** (H7, H7 Plus, or RT1062)

* **FLIR Lepton Adapter Module**

* **FLIR Lepton 2.x Thermal Sensor** (80x60 resolution)

* **OpenMV LCD Shield** (128x160 TFT)

## Features

* **Cold-Spot Thresholding:** Automatically identifies pixels within the critical "leak" range (45–65 in grayscale).

* **Pixel-Level Overlay:** Instead of simple bounding boxes, the script tints the actual cold pixels blue, preserving the shape of the leak (e.g., air flowing out of a socket).

* **Auto-Scaling:** Upscales the 80x60 Lepton feed to the 128x160 LCD display.

* **Dynamic Statistics:** Tracks the lowest detected value in the frame to help you find the absolute coldest point of a draft.

## Installation & Usage

1. Connect your FLIR Lepton sensor and LCD Shield to the OpenMV Cam.

2. Open **OpenMV IDE**.

3. Copy the `thermal_lcd_view.py` script to your camera.

4. Point the camera at an exterior wall outlet or window during a cold morning.

5. Look for the blue highlights indicating air infiltration.

## Developer Notes: Tuning the Thresholds

The script uses a grayscale range of `45` to `65` to identify cold spots. Depending on the delta between your indoor and outdoor temperatures, you may need to adjust these values:

* **Lower the range** if you are getting too much "noise" from the wall itself.

* **Raise the range** if the air is so cold (arctic freeze) that the outlet is reading lower than the default 45.

```
# Change these to tune detection sensitivity
blobs = img.find_blobs([(45, 65)], pixels_threshold=10, area_threshold=10)
```

## Contributing

We welcome contributions! Specifically, we are looking for:

* Improved scaling algorithms (Bilinear vs. Nearest Neighbor).

* Support for radiometric Leptons (Displaying actual Temperature in Celsius).

* Battery management logic for handheld use.

## Credits

Built with ❤️ using [OpenMV](https://openmv.io/).