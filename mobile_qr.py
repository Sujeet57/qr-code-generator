import qrcode
data = "tel:+919771496099"
qr = qrcode.make(data)
qr.save("Sujeet_mobile_qr.png")
print("✅ QR Code इमेज सफलतापूर्वक बन गई है!")

import os
os.chdir(r"C:\Users\Lenovo\Downloads\QR_CODE_PROJECT")
print("Current Directory:", os.getcwd())
git add .
git commit -m ("Initial commit - QR Code project by Sujeet")
git push -u origin main
cd C:\Users\Lenovo\Downloads\QR_CODE_PROJECT
git init
