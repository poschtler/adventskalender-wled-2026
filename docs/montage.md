# Montage und Inbetriebnahme – Arbeitsstand

Die CAD-Geometrie ist exportiert. Diese Anleitung wird mit Fotos und den Daten des tatsächlich gebauten Exemplars ergänzt.

1. Base, Diffusorkappe, Deckkappe mit Druckstift und den zusätzlichen Innenkörper zunächst auf ihre Zuordnung und Passung prüfen.
2. ESP32-C3 Super Mini in der vorgesehenen Aufnahme positionieren. USB-C-Zugang freihalten.
3. Den Taster in die vorgesehene Halterung einsetzen. Mechanische Betätigung, Rückstellung und Freigängigkeit vor dem Fixieren prüfen.
4. Fünf SK6812-LEDs passend im Gehäuse anordnen. Leiterbahnen und Lötstellen isolieren; Bewegungsweg des Tasters freihalten.
5. Verdrahtung anhand des tatsächlich verwendeten Boards dokumentieren: LED-Versorgung, gemeinsame Masse, Datenleitung und Tasteranschlüsse. Konkrete GPIO-Nummern sind noch nicht bestätigt.
6. Passende WLED-Firmware für ESP32-C3 installieren, LED-Anzahl 5 und den tatsächlich verbauten LED-Typ einstellen. Strombegrenzung passend zur Versorgung konfigurieren.
7. Tasterfunktion testen und Gehäuse schließen. Fotos des Innenaufbaus und eines erfolgreichen Drucks ergänzen.

## Bereits bekannte Druckerausstattung

Vom Projekturheber genannt: Bambu Lab P1S, 0,4-mm-ObXidian-Düse und Bambu PLA Matte Schwarz für das Gehäuse. Material und Einstellungen für den Diffusor des aktuellen Modells sowie Schichtdicke, Stützen, Ausrichtung, Druckdauer und Filamentgewicht sind noch zu dokumentieren.

## Noch benötigt

- Fotos der fertigen Lampe, leuchtend und ausgeschaltet, sowie des offenen Innenaufbaus.
- Exakte Typbezeichnung des Tasters, tatsächliche GPIO-Belegung und WLED-Version.
- Farbtemperatur bzw. genaue Variante des SK6812-Streifens.
- Elektronikpreise und Bezugsquellen für Controller, fünf LEDs, Taster und Verdrahtung.
- Eindeutiger Name und Montageposition des unbenannten Innenkörpers „Body1“.
- Erfolgreich gedrucktes und geprüftes 3MF-Profil für den aktuellen Modellstand.
