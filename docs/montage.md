# Die Lampe zusammenbauen

Die Lampe besteht aus vier Druckteilen: unten die Base mit USB-C-Zugang, darin die Elektronik und ihre innere Abdeckung „Mitte“, darüber der Diffusor und oben der schwarze Deckel mit Druckstift.

![Geöffnete Lampe mit Elektronik](images/innenaufbau.jpg)

## Teile vorbereiten

Benötigt werden ein ESP32-C3 Super Mini mit 4 MB Flash, ein kurzer SK6812-RGBW-Streifen mit **fünf LEDs**, ein kleiner Taster sowie Anschlussdraht und Lötmaterial. Die genaue Artikelnummer des Tasters und die Weiß-Farbtemperatur des Streifens sind noch nicht dokumentiert. Die CAD-Referenz des Tasters ist 6 × 6 mm groß.

1. Die vier Gehäuseteile drucken. Grate an den Aufnahmen und Kontaktflächen entfernen und die Teile zunächst lose zusammenstecken.
2. Controller und Taster in ihre Aufnahmen einsetzen. Der USB-C-Anschluss muss durch die Öffnung erreichbar bleiben. Vor dem Fixieren prüfen, ob der Druckstift den Taster trifft und der Deckel anschließend zurückfedert.
3. Den LED-Streifen im Innenraum anordnen. Den Streifen nur an seinen vorgesehenen Schnittmarken auf fünf LEDs kürzen. Pfeilrichtung und DIN-Seite beachten.

![Der kurze Streifen mit fünf LEDs im Gehäuse](images/led-streifen-fuenf-leds.jpg)

## Verdrahtung

Der [Anschlussplan](../elektronik/README.md) zeigt alle Verbindungen.

| Verbindung | Anschluss |
| --- | --- |
| Streifen +5 V | 5-V-Versorgung des Controllers |
| Streifen GND | Controller GND |
| Streifen DIN | Controller GPIO3 |
| Taster, erster Kontakt | Controller GPIO4 |
| Taster, zweiter Kontakt | Controller GND |

Die Versorgung vor dem Löten trennen. Die 5-V- und GND-Markierungen am konkreten Board prüfen; 5 V nicht an den 3,3-V-Anschluss legen. Lötstellen isolieren und Leitungen so verlegen, dass sie weder gequetscht werden noch den Druckstift blockieren. Controller und LED-Streifen benötigen eine gemeinsame Masse. Der interne Pull-up für den Taster ist in der WLED-Konfiguration aktiviert.

## Einrichten und schließen

1. Die [WLED-Einrichtung](../wled/README.md) durchführen. Im Projektprofil sind SK6812 RGBW, fünf LEDs, GPIO3 und GPIO4 eingestellt.
2. Vor dem Schließen alle LEDs, die Weißfunktion und die Tasteraktionen prüfen. Der konfigurierte Stromgrenzwert von 850 mA muss zur verwendeten USB-Versorgung passen.
3. Die innere Abdeckung einsetzen und den Diffusor mit dem Deckel zusammensetzen. Den Druckstift sorgfältig führen und nicht seitlich belasten.
4. Noch einmal testen, dass der Deckel den Taster zuverlässig betätigt und selbstständig freigibt.

![Deckel, Druckstift und Gehäuseaufnahmen](images/deckel-und-druckstift.jpg)

Die Fotos zeigen eine gebaute Lampe aus dem Projekt. Die neu zusammengestellte Master-Datei wurde im Slicer geprüft; ein erneuter physischer Probedruck dieses Profils ist noch nicht bestätigt.
