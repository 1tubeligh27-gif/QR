# QR Code Generator and Scanner

A lightweight desktop app for making and reading QR codes, built with Python and Tkinter. It works fully offline, so there's no internet connection or account needed.

## Why I made it

Most QR tools are either buried in ads or split across separate apps. This one puts a generator and a scanner side by side in a single window. Everything runs on your own machine, and nothing you type, save, or scan (including your webcam feed) is ever uploaded anywhere.

## What's in the app

The window has three tabs:

**Home**
A short welcome screen with a quick guide to the other two tabs.

**QR Generator**
- Type in a URL or any text and get a QR code right away.
- The code shows up as a preview inside the app.
- It's saved automatically as `qrcode.png`, ready to share or print.

**QR Scanner**
- Point your webcam at a QR code and the app reads it live, then stops scanning once it has a result.
- The decoded text appears in a box, so you can select it and copy it.

## Built with

- **Python 3**
- **Tkinter and ttk** for the tabbed interface
- **qrcode and Pillow** for creating and rendering QR images
- **OpenCV (`cv2`)** for decoding and live webcam detection

## Download for Windows

If you just want to use it, you don't need Python:

1. Open the [Releases page](https://github.com/1tubeligh27-gif/QR/releases).
2. Download the latest `.exe`.
3. Double-click it to launch.

## Run from source

1. Clone the repo:
   ```bash
   git clone https://github.com/1tubeligh27-gif/QR.git
   cd QR
   ```

2. Install the dependencies:
   ```bash
   pip install qrcode[pil] pillow opencv-python
   ```

3. Start the app:
   ```bash
   python qre.py
   ```

## A note on this README

This README was written with the help of AI.
