# Génère le QR code du livret.
# Utilisation :
#   python3 generer-qr.py                                   -> QR d'exemple (URL fictive)
#   python3 generer-qr.py https://ton-site/livret/ qr.png    -> QR avec la vraie URL
import sys
import qrcode

url = sys.argv[1] if len(sys.argv) > 1 else "https://aksil.github.io/livret-demo/"
sortie = sys.argv[2] if len(sys.argv) > 2 else "qr-exemple.png"

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=12, border=4)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="#2f2a26", back_color="white")
img.save(sortie)
print("QR code créé :", sortie, "->", url)
