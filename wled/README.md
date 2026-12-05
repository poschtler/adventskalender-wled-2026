# Das WLED-Projekt der Adventskalender-Lampe

In der Lampe arbeitet ein kurzer **SK6812-RGBW-LED-Streifen mit fünf LEDs**. Der ESP32-C3 steuert den Streifen mit WLED. Die Projektdateien enthalten zwölf Lichtstimmungen, die Hardwareeinstellungen und die Tasterbelegung aus der aktiven Master-Sicherung.

| Einstellung | Wert |
| --- | --- |
| WLED-Version der Master-Sicherung | 16.0.1 |
| Controller | ESP32-C3 Super Mini, 4 MB Flash |
| LED-Typ | SK6812 RGBW |
| LED-Anzahl | 5 |
| Datenleitung | GPIO3 → DIN des LED-Streifens |
| Taster | GPIO4 gegen GND, interner Pull-up |
| Eingestellte Strombegrenzung | 850 mA; passend zur tatsächlichen Versorgung prüfen |
| Kurzer Tastendruck im Master-Profil | Nächste Lichtstimmung, Preset 101 |
| Langer Tastendruck im Master-Profil | Ein/Aus, Preset 102 |
| Doppelklick im Master-Profil | Warmweiß, Preset 3 |

Die Werte stammen aus der aktiven `cfg.json` der Master-Sicherung. Frühere Konfigurationsreste im Flash wurden nicht als aktuelle Einstellungen übernommen. Der 850-mA-Wert ist eine Softwareeinstellung und keine Messung des Verbrauchs.

## Dateien

- [`presets.json`](presets.json): die zwölf Lichtstimmungen sowie die Tastenmakros 101 und 102.
- [`config-sk6812-rgbw.json`](config-sk6812-rgbw.json): bereinigte Hardware-, Licht- und Tastereinstellungen für das Adventskalender-Projekt.
- [`config-ws2812b.json`](config-ws2812b.json): die ebenfalls vorhandene alternative RGB-Variante; das beschriebene Projekt verwendet SK6812 RGBW.
- [`firmware/WLED_16.0.1_ESP32-C3.bin`](firmware/WLED_16.0.1_ESP32-C3.bin): unveränderte offizielle App-Firmware für ESP32-C3. Die SHA-256-Prüfsumme wurde mit der GitHub-Release-Angabe verglichen.
- [`upstream/WLED-v16.0.1-source.zip`](upstream/WLED-v16.0.1-source.zip): der zugehörige vollständige WLED-Quellcode zum festgehaltenen Commit.
- [`upstream.lock.json`](upstream.lock.json): Herkunft, Quellstand und Prüfsummen der offiziellen Dateien.
- [`provenance.json`](provenance.json): Herkunft und Umfang der bereinigten Projektkonfiguration.

Die Firmware-App ist für das Update eines bereits eingerichteten ESP32-C3 geeignet. Eine Erstinstallation einschließlich Bootloader erledigt der [offizielle WLED-Web-Installer](https://install.wled.me/). Eine 4-MB-Master-Sicherung für den Serienflasher ist ein anderes Dateiformat.

## Eine Lampe einrichten

1. WLED für ESP32-C3 installieren und mit dem Geräte-WLAN verbinden.
2. Unter **Config → Security & Updates → Backup & Restore** zunächst die Presets, danach die passende Konfigurationsdatei wiederherstellen und neu starten. Die öffentlich bereitgestellte Konfiguration enthält keine WLAN-Namen, WLAN-Passwörter oder festen IP-Adressen. Das eigene WLAN wird separat eingerichtet.
3. Unter **LED Preferences** kontrollieren: SK6812 RGBW, fünf LEDs, Datenpin GPIO3; Taster an GPIO4.
4. Lichtfarben und Taster testen. Bei vertauschten Farben die Farbreihenfolge am tatsächlich verwendeten Streifen prüfen.
5. Für weitere gleich aufgebaute Lampen kann ein eigener Master mit dem [Serienflasher](../flasher/README.md) geklont werden.

## Lichtstimmungen

Bernstein, Pfirsich, Warmweiß, Orangenglühen, Farbkreis, Glutverlauf, Sonnenuntergang, Pfirsichwelle, Rosé und Apricot, Lavendelabend, Lagune sowie Salbei und Champagner.

## Kurzanleitung und Tasterbelegung

Die [aktuelle gestaltete Kurzanleitung](../docs/WLED_Kurzanleitung_aktuell.png) verwendet die bestätigte Master-Belegung: kurz nächste Lichtstimmung, lang Ein/Aus, Doppelklick Warmweiß. Sie basiert auf dem vom Projekturheber ausgewählten Bild und wurde für dieses Paket inhaltlich korrigiert.

## Quellcode und Lizenz

WLED wurde für dieses Projekt konfiguriert; die mitgelieferte Firmware und der WLED-Quellcode sind unveränderte Dateien des [WLED-Projekts](https://github.com/wled/WLED/tree/29b389df1c1aaec6ff53aea742d17063b985906c). Sie stehen unter **EUPL 1.2 oder später**, siehe [WLED-Lizenz](upstream/LICENSE-WLED.txt). Die CC-BY-Lizenz für die eigenen Projektbeiträge ersetzt diese Lizenz nicht.
