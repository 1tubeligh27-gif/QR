import tkinter as tk
from tkinter import ttk, filedialog
import qrcode
from PIL import Image, ImageTk
import cv2
root = tk.Tk()
root.title("QR Code Generator and Scanner")
root.geometry("800x800")

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both")


p1 = tk.Frame(notebook, background="purple")
p2 = tk.Frame(notebook, bg="lightblue")
p3 = tk.Frame(notebook,bg="purple")

notebook.add(p1, text="Home")
notebook.add(p2, text="QR Generator")
notebook.add(p3, text="QR Scanner")


tk.Label(p1, text="Welcome to Home", font=("Arial", 30)).pack(pady=40)
tk.Label(p1, text="This is a simple GUI that can be used to generate and scan QR codes.", font=("Arial", 16)).pack(pady=70)
tk.Label(p1, text="You can switch tabs by clicking on the tabs listed above.", font=("Arial", 16)).pack(pady=10)

l1 = tk.Label(
    p2,
    text="YOU CAN GENERATE QR CODE HERE",
    font=("Arial", 16),
    bg="midnightblue",
    fg="white",
    padx=15,
    pady=5
)
l1.pack(pady=(30, 10))

l2 = tk.Label(
    p2,
    text="Enter the URL to generate QR Code",
    font=("Arial", 16),
    bg="midnightblue",
    fg="lightsteelblue",
    padx=15,
    pady=5
)
l2.pack(pady=10)

entry = tk.Entry(
    p2,
    width=50,
    font=("Arial", 14),
    fg="white",
    bg="darkslateblue",
    insertbackground="white",
    relief="flat",
    bd=8
)
entry.pack(pady=15)

btn = tk.Button(
    p2,
    text="Generate QR Code",
    bg="deepskyblue",
    fg="black",
    activebackground="skyblue",
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=8,
    command=lambda: (
        qrcode.make(entry.get()).resize((200, 200)).save("qrcode.png"),
        setattr(qr, "image", ImageTk.PhotoImage(file="qrcode.png")),
        qr.configure(image=qr.image)
    )
)
btn.pack(pady=10)

qr = tk.Label(p2, bg="lightblue")
qr.pack(pady=20)

tk.Label(p3, text="QR Scanner", font=("Arial", 16)).pack(pady=40)

s1 = tk.Label(
    p3,
    text="YOU CAN SCAN QR CODE HERE",
    font=("Arial", 16),
    bg="midnightblue",
    fg="white",
    padx=15,
    pady=5
)
s1.pack(pady=(30, 10))

s2 = tk.Label(
    p3,
    text="Select an image or use your webcam to decode",
    font=("Arial", 16),
    bg="midnightblue",
    fg="lightsteelblue",
    padx=15,
    pady=5
)
s2.pack(pady=10)


scan_preview = tk.Label(p3, bg="lightblue")
scan_preview.pack(pady=15)


result_box = tk.Entry(
    p3,
    width=50,
    font=("Arial", 14),
    fg="white",
    bg="darkslateblue",
    relief="flat",
    bd=8,
    justify="center"
)
result_box.pack(pady=15)


scan_btn = tk.Button(
    p3,
    text="Select QR Image & Scan",
    bg="deepskyblue",
    fg="black",
    activebackground="skyblue",
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=8,
    command=lambda: (
        (path := filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg")])) and (
            setattr(scan_preview, "image", ImageTk.PhotoImage(Image.open(path).resize((200, 200)))),
            scan_preview.configure(image=scan_preview.image),
            result_box.delete(0, tk.END),
            result_box.insert(0, cv2.QRCodeDetector().detectAndDecode(cv2.imread(path))[0] or "No QR code found")
        )
    )
)
scan_btn.pack(pady=10)

webcam_btn = tk.Button(
    p3,
    text="Scan Live (Webcam)",
    bg="deepskyblue",
    fg="black",
    activebackground="skyblue",
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=8,
    command=lambda: [
        cap := cv2.VideoCapture(0),
        detector := cv2.QRCodeDetector(),
        result_box.delete(0, tk.END),
        next(
            (
                result_box.insert(0, data or "Scan cancelled")
                for _ in iter(int, 1)
                for ret, frame in [cap.read()]
                if not ret or (
                    cv2.imshow("Scan QR (Press Q to close)", frame),
                    data := detector.detectAndDecode(frame)[0],
                    bool(data) or (cv2.waitKey(1) & 0xFF == ord("q"))
                )[-1]
            ),
            None
        ),
        cap.release(),
        cv2.destroyAllWindows()
    ]
)
webcam_btn.pack(pady=10)


root.mainloop()
