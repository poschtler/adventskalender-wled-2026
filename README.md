# Adventskalender-Licht mit ESP32-C3 und WLED

Eine kleine, schlichte WLAN-Lampe als Geschenk für einen Adventskalender. Geplant waren 24 einzelne Lampen. Das Gehäuse entstand in Autodesk Fusion mit Unterstützung von ChatGPT und MCP: Entwürfe wurden besprochen, Geometrie über die Fusion-Schnittstelle erstellt und angepasst und verschiedene Taster- und Deckelvarianten ausprobiert.

**Kostenziel: unter 3 € Elektronik pro Lampe.** Druckmaterial, USB-Kabel, Netzteil, Versand und Werkzeug sind in dieser Angabe nicht enthalten. Eine belegte Einzelkostenaufstellung wird noch ergänzt; die Zahl ist bisher ein Entwicklungsziel.

## Komponenten

- 1 × ESP32-C3 Super Mini mit USB-C.
- 5 × SK6812-LEDs; im Projektverlauf ist die RGBW-Variante dokumentiert.
- 1 × kleiner Taster; das CAD enthält eine 6 × 6-mm-Referenz mit nach unten gerichteten Beinchen.
- Anschlussdraht und Lötmaterial.
- Gedruckte Base, Diffusorkappe, Deckkappe mit Druckstift und ein zusätzlicher Innenkörper.
- WLED als vorhandene Firmware. Dieses Projekt ist keine eigene WLED-Firmware.

Die tatsächlichen GPIOs, WLED-Version, Strombegrenzung und Tasteraktionen werden noch anhand eines fertig aufgebauten Exemplars dokumentiert.

## CAD-Dateien

Aktueller Export: wiederhergestelltes Fusion-Dokument `Wuerfel_R6_Dritte_Deckkappe (~recovered)`, zugehörige Dokumentversion 7, exportiert am 5. Dezember 2026. Der Export enthält den geöffneten Wiederherstellungsstand einschließlich seiner noch nicht als neue Cloud-Version gespeicherten Änderungen.

| Bauteil | Fusion | STEP |
| --- | --- | --- |
| Base | [F3D](cad/Fusion/01_Base.f3d) | [STEP](cad/STEP/01_Base.step) |
| Kappe / Diffusor | [F3D](cad/Fusion/02_Kappe_Diffusor.f3d) | [STEP](cad/STEP/02_Kappe_Diffusor.step) |
| Deckkappe mit Druckstift | [F3D](cad/Fusion/03_Deckkappe_mit_Druckstift.f3d) | [STEP](cad/STEP/03_Deckkappe_mit_Druckstift.step) |
| Zusätzlicher Innenkörper, im Modell „Body1“ | [F3D](cad/Fusion/04_Zusatzkoerper_Body1.f3d) | [STEP](cad/STEP/04_Zusatzkoerper_Body1.step) |
| Komplette Baugruppe mit Elektronikreferenzen | [F3D](cad/Fusion/Adventskalender_R6_v7_Komplett_mit_Referenzen.f3d) | [STEP](cad/STEP/Adventskalender_R6_v7_Komplett_mit_Referenzen.step) |

Die komplette Fusion-Datei enthält 352 Timeline-Einträge und 105 Benutzerparameter. Die ersten drei Einzelteile besitzen ebenfalls eine eigene exportierte Konstruktionshistorie. Der zusätzliche Innenkörper ist als unabhängige Volumengeometrie exportiert.

Die Elektronikreferenzen der kompletten Baugruppe dienen zur Einbaukontrolle und werden nicht gedruckt. Ein fertig geprüftes STL-/3MF-Druckpaket folgt. Die in früheren Projektständen vorhandenen Druckprofile sind kein Nachweis für die Druckbarkeit dieses aktuellen Exports.

## Prüfung und Stand

Alle zehn CAD-Dateien wurden erneut in Fusion importiert. Die vier Einzelteile enthalten jeweils einen geschlossenen Volumenkörper; die vollständige Baugruppe enthält neun Körper einschließlich ESP- und Tasterreferenzen.

Die F3D-Exporte stimmen im durchgeführten Vergleich von Körperzahl, präziser Bounding Box und Volumen mit dem geöffneten Original überein. Beim STEP-Rückimport wurden bei der Diffusorkappe bis zu ca. 0,00654 mm Unterschied an der Bounding Box und ca. 0,216 % Volumenunterschied gemessen. Der [Prüfbericht](docs/cad-pruefung.json) enthält die Einzelwerte.

Im Quellmodell meldet Fusion bei `Chamfer2` einen nicht gesunden Feature-Status ohne erklärenden Meldungstext. Export und Rückimport funktionieren. Ein Probedruck und ein dokumentierter Funktionstest bleiben für das Druckprofil erforderlich.

## Nachbau und Inbetriebnahme

Siehe [Montage und offene Angaben](docs/montage.md). Die offizielle [WLED-Kurzanleitung](https://kno.wled.ge/basics/getting-started/) und der [WLED-Installer](https://install.wled.me/) erklären die Firmware-Einrichtung. Für das Board muss eine passende ESP32-C3-Firmware gewählt werden.

## Entstehung, Quellen und Lizenz

Entwurf und Projekt: Jonathan Post. Entwickelt mit Unterstützung von ChatGPT und der Fusion-MCP-Schnittstelle.

Die eigenen CAD-, Druck- und Dokumentationsdaten dieses Projekts stehen unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Bearbeitung und kommerzielle Nutzung sind bei korrekter Namensnennung und Einhaltung der Lizenz erlaubt. Siehe [LICENSE](LICENSE).

Das eingebundene ESP32-C3-Referenzmodell stammt von [GrabCAD](https://grabcad.com/library/esp32-c3-super-mini-3) und ist von dieser Lizenzvergabe ausgenommen. Weitere Quellen und Abgrenzungen stehen in [THIRD_PARTY.md](THIRD_PARTY.md).
