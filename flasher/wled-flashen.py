#!/usr/bin/env python3
"""Serienflasher für eigene, vollständige ESP32-C3-Master-Sicherungen."""
import argparse
import glob
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent
LABELS = {"1": "SK6812 RGBW", "2": "WS2812B"}


def hardware_from_output(output):
    mac = re.search(r"MAC:\s*([0-9a-f:]{17})", output, re.I)
    valid = (re.search(r"Chip type:\s*ESP32-C3(?:\s|\()", output)
             and re.search(r"Detected flash size:\s*4MB\b", output) and mac)
    return mac.group(1).lower() if valid else None


def verified_image(profile):
    image = Path(profile["image"]).expanduser()
    if not image.is_absolute():
        image = ROOT / image
    expected = profile.get("sha256", "").lower()
    if not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise ValueError("In local-config.json fehlt eine gültige SHA-256-Prüfsumme.")
    if not image.is_file() or image.stat().st_size != 4 * 1024 * 1024:
        raise ValueError("Eine vollständige 4-MB-Master-Sicherung wird benötigt.")
    if hashlib.sha256(image.read_bytes()).hexdigest() != expected:
        raise ValueError("Die Master-Sicherung stimmt nicht mit ihrer Prüfsumme überein.")
    return image


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", nargs="?", choices=LABELS)
    parser.add_argument("--config", type=Path, default=ROOT / "local-config.json")
    args = parser.parse_args(argv)
    choice = args.profile
    while choice is None:
        choice = input("Vorlage: 1 = SK6812 RGBW | 2 = WS2812B | q = Ende: ").strip()
        if choice.lower() == "q":
            return
        if choice not in LABELS:
            choice = None
    if not args.config.is_file():
        raise ValueError("local-config.json fehlt. Einrichtung: flasher/README.md.")
    config = json.loads(args.config.read_text(encoding="utf-8"))
    profile = config.get("profiles", {}).get(choice)
    if not profile:
        raise ValueError("Die gewählte Vorlage fehlt in local-config.json.")
    image = verified_image(profile)
    masters = {m.lower() for m in config.get("protected_macs", [])}
    tool = os.environ.get("ESPTOOL") or shutil.which("esptool")
    if not tool:
        raise ValueError("esptool fehlt. Installation und Aufruf: flasher/README.md.")
    print(f"WLED-Serie: {LABELS[choice]}, ESP32-C3 / 4 MB.")
    print("Kopiert Firmware, Einstellungen und Presets der lokalen Sicherung.")
    print("Auch deren WLAN-Daten werden übernommen. Zielgeräte werden überschrieben.")
    print("Gleiche Beschaltung erforderlich; feste IP-Adressen pro Gerät anpassen.")
    done = set()
    while True:
        if input("Ziel-ESP anschließen, ENTER zum Flashen (q = Ende): ").strip().lower() == "q":
            return
        patterns = ["/dev/cu.usbmodem*", "/dev/cu.usbserial*", "/dev/cu.wchusbserial*", "/dev/cu.SLAB_USBtoUART*"]
        ports = sorted({port for pattern in patterns for port in glob.glob(pattern)})
        if len(ports) != 1:
            print(f"Bitte genau einen USB-ESP anschließen. Gefunden: {len(ports)}")
            continue
        port = ports[0]
        check = subprocess.run([tool, "--port", port, "flash-id"], capture_output=True, text=True)
        output = check.stdout + check.stderr
        address = hardware_from_output(output) if check.returncode == 0 else None
        if not address:
            print("Kein eindeutig passender ESP32-C3 mit 4 MB erkannt. Nicht geflasht.")
            continue
        if address in masters:
            print("Geschützter Master erkannt. Bitte einen Ziel-ESP anschließen.")
            continue
        if address in done:
            print("Dieses Gerät wurde in dieser Sitzung bereits geschrieben.")
            continue
        base = [tool, "--chip", "esp32c3", "--port", port, "--baud", "460800"]
        print(f"Schreibe {LABELS[choice]} auf {address} ...", flush=True)
        result = subprocess.run(base + ["write-flash", "--flash-size", "keep", "--flash-mode", "keep", "--flash-freq", "keep", "0x0", str(image)])
        if result.returncode:
            print("Schreiben fehlgeschlagen. Gerät noch nicht fertig.")
            continue
        if subprocess.run(base + ["verify-flash", "0x0", str(image)]).returncode:
            print("Prüfung fehlgeschlagen. Gerät noch nicht fertig.")
            continue
        done.add(address)
        print(f"ERFOLGREICH geschrieben und geprüft. Fertige ESPs: {len(done)}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBeendet.")
    except (ValueError, KeyError, OSError, json.JSONDecodeError) as error:
        raise SystemExit(str(error))
