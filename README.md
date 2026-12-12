QR Code Generator & Scanner
A small desktop app that makes QR codes and reads them too—no internet required.

What's This?
Two tools in one window. Type some text or a link, get a QR code. Or drop in a QR code image, get the text back out. That's it. No ads, no sign-ups, no sending your stuff to some server somewhere. Everything happens on your own computer.

The Tabs
Home
A quick hello and a short guide to the other two tabs. Nothing exciting—just so you're not confused when the app opens.

QR Generator
Type whatever you want to encode—a URL, a message, your Wi-Fi password, anything. The QR code shows up right away in the preview. Like it? Save it as a PNG wherever you want on your machine.

QR Scanner
Got a QR code image saved somewhere? Load it in and the app tells you what's inside. Camera scanning is on the to-do list, for when you want to point at a code instead of loading a file.

Getting It Running
You'll need Python installed, then:

bash
pip install qrcode[pil] pillow pyzbar opencv-python
Quick heads-up on pyzbar—it needs a little system library under the hood:

Windows: You probably already have it (Visual C++ Redistributable). If not, grab it from Microsoft.

Linux: sudo apt install libzbar0

macOS: brew install zbar

Then just run the app:

bash
python qr_app.py
Why Use This?
Private by default—nothing leaves your computer

No clutter—no ads, no popups, no "subscribe to continue"

One place—generate and scan without switching tools

Known Quirks
Camera scanning isn't built yet (image files only for now)

Generated QR codes default to error correction level M—good enough for most cases, but you can tweak it in the code if you need more resilience

License
Do whatever you want with it. It's a small tool, not a product.
