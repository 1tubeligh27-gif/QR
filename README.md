# QR Code Generator and Scanner

A lightweight, offline-first desktop GUI application built with Python and Tkinter that lets you create and decode QR codes in one unified interface.

## Overview
Instead of relying on ad-heavy websites or separate tools, this app brings QR generation and scanning together into a clean, three-tab workspace. Everything runs locally on your machine—no links, images, or camera feeds are ever uploaded to external servers.

## Features

### 1. Home Tab
* Simple welcome screen and quick guide explaining how to navigate between tools.

### 2. QR Generator Tab
* **Instant Generation:** Enter any URL or custom text to generate a crisp QR code in seconds.
* **Live Preview:** Displays the generated QR code directly inside the app window.
* **Local Export:** Automatically saves the generated QR code as a high-contrast `.png` image (`qrcode.png`) ready for sharing or printing.

### 3. QR Scanner Tab

* **Live Webcam Scanner:** Uses real-time computer vision to detect and decode QR codes directly through your webcam feed, automatically stopping once a code is read.
* **Easy Copy Output:** Displays the decoded text inside an interactive text box so you can quickly highlight and copy the result.

## Built With
* **Python 3**
* **Tkinter & ttk** — Tabbed desktop graphical user interface
* **qrcode & Pillow (PIL)** — QR code creation and image rendering
* **OpenCV (`cv2`)** — Image decoding and live webcam QR detection

## Download & Run (Windows `.exe`)
1. Go to the [**Releases**](https://github.com) section on the right side of this repository.
2. Download the latest `.exe` file.
3. Double-click the file to launch the app (no Python installation required).

## Run from Source
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd QR
   ```

2. **Install the required libraries:**
   ```bash
   pip install qrcode[pil] pillow opencv-python
   ```

3. **Run the application:**
   ```bash
   python qre.py
   ```
   AI IS USED TO CREATE README