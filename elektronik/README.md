# Elektronik und Anschlussplan

![Anschlussplan](anschlussplan.png)

[SVG herunterladen](anschlussplan.svg) · [PNG herunterladen](anschlussplan.png). Der Plan wurde für diese Veröffentlichung aus der aktiven WLED-Master-Konfiguration rekonstruiert. In den durchsuchten Projektdateien war kein früherer Schaltplan enthalten. Die Positionen der Anschlüsse in der Zeichnung entsprechen keinem physischen Board-Pinout.

| Verbindung | Belegung |
| --- | --- |
| LED-Streifen | Ein SK6812-RGBW-Streifen mit 5 LEDs |
| Versorgung des Streifens | +5 V und GND, gemeinsame Masse mit dem ESP32-C3 |
| Datenleitung | GPIO3 → DIN, Pfeilrichtung am Streifen beachten |
| Taster | GPIO4 gegen GND, Schließer, interner Pull-up aktiviert |
| Versorgung des Controllers | USB-C / 5 V |

Die GPIOs und der Pull-up stammen aus der aktiven Konfiguration. Die Zuordnung der 5-V- und GND-Lötpads muss am konkret verwendeten ESP32-C3 Super Mini anhand seiner Beschriftung kontrolliert werden. Bei einem vierbeinigen Taster prüfen, welche Kontakte intern verbunden sind; verwendet werden zwei Kontakte, die erst beim Drücken miteinander verbunden werden.

Zusätzlicher Datenwiderstand, Pegelwandler oder Kondensator sind für den vorhandenen Aufbau nicht dokumentiert und daher nicht als bereits verbaute Bauteile eingezeichnet.  Den Aufbau zunächst ohne Versorgung kontrollieren und dann wie in der [Montageanleitung](../docs/montage.md) testen.
