# Mehrere Lampen mit derselben WLED-Einrichtung flashen

Für eine einzelne Lampe installierst du WLED am einfachsten mit dem [offiziellen Web-Installer](https://install.wled.me/) und importierst anschließend die Dateien aus [`wled/`](../wled/README.md). Der Serienflasher hilft, wenn mehrere gleich aufgebaute Lampen eine eigene, vollständig eingerichtete Master-Sicherung erhalten sollen.

Der Flasher benötigt Python 3 und esptool 5. Er prüft Chiptyp, Flashgröße und die SHA-256-Prüfsumme der Vorlage. Geschützte Master werden übersprungen; nach dem Schreiben wird der Flashinhalt verifiziert. Die `.command`-Dateien sind Starter für macOS.

## Einrichten

1. esptool installieren: `python3 -m pip install 'esptool>=5,<6'`.
2. Einen ESP32-C3 mit 4 MB über den Web-Installer einrichten, die passende Projektkonfiguration und die Presets importieren und alle Funktionen testen.
3. Die MAC-Adresse des Masters mit `esptool --port PORT flash-id` auslesen und als `protected_macs` eintragen.
4. Die vollständige Vorlage lokal sichern: `esptool --chip esp32c3 --port PORT read-flash 0x0 0x400000 master.bin`.
5. `local-config.example.json` als `local-config.json` kopieren. Pfad der Sicherung und ihren SHA-256-Wert eintragen. Unter macOS zeigt `shasum -a 256 master.bin` den Wert an.
6. `python3 flasher/wled-flashen.py 1` für SK6812 RGBW oder `python3 flasher/wled-flashen.py 2` für eine selbst eingerichtete WS2812B-Variante starten. Das Adventskalender-Projekt verwendet SK6812 RGBW.

Der Flasher schreibt eine vollständige 4-MB-Sicherung ab Adresse `0x0`. Die mitgelieferte offizielle WLED-App-Datei ist **keine vollständige Master-Sicherung** und wird deshalb von diesem Flasher abgelehnt. Sie ist für ein Firmware-Update eines bereits eingerichteten ESP32-C3 vorgesehen.

## Serienlauf

Genau einen Ziel-ESP anschließen und Enter drücken. Nach erfolgreichem Schreiben und Prüfen den nächsten anschließen. Mit `q` wird beendet. Der Flasher startet beim bloßen Öffnen oder bei `--help` keinen Schreibvorgang.

Eine vollständige Sicherung kann WLAN-Passwörter und andere Geräteeinstellungen enthalten. Sie bleibt lokal; `local-config.json` und `images/` werden von Git ausgeschlossen. Für eine öffentliche Weitergabe stehen die bereinigten WLED-Einstellungen und Presets zur Verfügung. Beim Klonen werden auch persönliche Einstellungen der eigenen Sicherung übernommen; feste IP-Adressen müssen je Gerät angepasst werden.

Die Programmprüfungen ersetzen keinen Hardwaretest. An angeschlossene Geräte wurde während der Veröffentlichungsvorbereitung nichts geschrieben.

## Programmprüfung

`python3 -m unittest discover -s flasher -p 'test_*.py' -v` prüft ohne Hardware die Ablehnung falscher Chips und Abbilder, den Master-Schutz, die Schreibprüfung sowie das Wiederanschließen desselben Geräts.
