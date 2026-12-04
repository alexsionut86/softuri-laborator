import ctypes
import os
import subprocess
import sys
import tempfile
import urllib.request


# 1. Cere automat drepturi de Administrator (obligatoriu pentru InstallAllUsers=1 și PyCharm)
def cere_admin():
    if not ctypes.windll.shell32.IsUserAnAdmin():
        ctypes.windll.shell32.ShellExecuteW(
            None, "runas", sys.executable, " ".join(sys.argv), None, 1
        )
        sys.exit()


cere_admin()

# 2. Configurația exactă pentru Python 3.14.10 și PyCharm 2026.3.0.2
SOFTURI = [
    {
        "nume": "Python 3.14.10 (64-bit)",
        "url": "https://github.com/alexsionut86/softuri-laborator/releases/download/v1.0_on_publish/python-3.14.10-amd64.exe",
        "fisier": "python-3.14.10-amd64.exe",
        "argumente": ["/quiet", "InstallAllUsers=1", "PrependPath=1"],
    },
    {
        "nume": "PyCharm 2026.3.0.2",
        "url": "https://github.com/alexsionut86/softuri-laborator/releases/download/v1.0_on_publish/pycharm-2026.3.0.2.exe",
        "fisier": "pycharm-2026.3.0.2.exe",
        "argumente": ["/S"],
    },
]

folder_temp = tempfile.mkdtemp()

print("=== Instalare automata Python + PyCharm pentru Laborator ===\n")

for soft in SOFTURI:
    cale_locala = os.path.join(folder_temp, soft["fisier"])

    print(
        f"[1/2] Se descarca {soft['nume']}... (poate dura 1-2 min pentru PyCharm)"
    )
    urllib.request.urlretrieve(soft["url"], cale_locala)

    print(f"[2/2] Se instaleaza {soft['nume']} in fundal (nu inchide fereastra)...")
    comanda = [cale_locala] + soft["argumente"]
    subprocess.run(comanda, check=True)

    os.remove(cale_locala)
    print(f"✔ {soft['nume']} a fost instalat cu succes!\n")

print("==========================================================")
print("GATA! Python si PyCharm sunt instalate si gata de lucru.")
input("Apasa Enter pentru a inchide...")