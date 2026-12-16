QR Code Generator & Scanner

A simple desktop app for making and reading QR codes offline. No internet connection needed.

What's Inside

• Home: A quick welcome screen that points you to the main tools so you aren't dropped in blind.
• QR Generator: Type in a link, a note, your Wi-Fi password, or whatever else you need. A preview pops up right away, and you can save it as a PNG wherever you like.
• QR Scanner: Drop in a saved QR code image and the app will read what's inside. (Webcam scanning is on my to-do list for later so you can just hold a code up to your screen).

Setup

Make sure you have Python installed, then grab the required packages:
bash
pip install qrcode[pil] pillow pyzbar opencv-python
Use code with caution.
One small catch with pyzbar—it relies on a background system library to work:
• Windows: You probably already have the Visual C++ Redistributable installed. If the app complains, just download it from Microsoft.
Once that's set, fire up the app:
bash
python qr_app.py
