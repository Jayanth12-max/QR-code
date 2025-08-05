import qrcode
data = "jayanth"
qr = qrcode.make(data)
qr.save("qrcode.png")
print("QR code generated successfully")
