QR Code Generator & Scanner

I bult a simple desktop app for making and reading QR codes offline. No internet connection needed. You can cerate QR Code and share it to your friends 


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
