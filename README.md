# Ein kleines WLED-Licht für den Adventskalender

<p>
  <img src="docs/images/lampe-leuchtend.jpg"
       alt="Das fertige Adventskalender-Licht"
       width="48%">
  <img src="docs/WLED_Kurzanleitung_aktuell.png"
       alt="Anleitung"
       width="48%">
</p>

Ein kleines Licht aus dem Adventskalender, das auch nach Weihnachten seinen Platz findet: auf dem Schreibtisch, im Regal oder als farbiger Hinweis im Smart Home. Im schwarzen Gehäuse steckt ein ESP32-C3 mit WLED. Ein kurzer **SK6812-RGBW-LED-Streifen mit fünf LEDs** beleuchtet die strukturierte Diffusorkappe; über den Taster oder das Handy lassen sich Lichtstimmungen auswählen.

Die Idee war, 24 kleine Lampen als Geschenke zu bauen und die Elektronik auf **unter 3 € pro Lampe** zu bringen. Das ist das Kostenziel für Controller, LED-Streifen, Taster und Verdrahtung. Druckmaterial, USB-Kabel, Netzteil, Versand und Werkzeug kommen dazu; eine belegte Kostenaufstellung liegt noch nicht vor.

Entstanden ist das Gehäuse in Autodesk Fusion, gemeinsam mit ChatGPT und der Fusion-MCP-Schnittstelle. Aus der ersten Idee wurden mehrere Varianten für Sockel, Diffusor, Deckel und Tasterbetätigung. Der Deckel überträgt den Tastendruck über einen integrierten Druckstift auf den Taster im Inneren. Hier liegen die Konstruktionsdateien, Druckdaten und die WLED-Einrichtung zum Nachbauen und Weiterentwickeln.

Das gemeinsame Projektpaket, das Druckarchiv und die WLED-Quellcode-Ergänzung stehen im Ordner [`pakete/`](pakete). Alle drei ZIP-Dateien in denselben Ordner entpacken; der enthaltene Dateikatalog dokumentiert die Prüfsummen.

## Das steckt drin

| Bestandteil | Ausführung |
| --- | --- |
| Controller | ESP32-C3 Super Mini, USB-C, 4 MB Flash |
| Lichtquelle | Ein SK6812-RGBW-Streifen mit 5 LEDs |
| Bedienung | Kleiner Taster, im CAD als 6 × 6-mm-Taster referenziert |
| Firmware | WLED 16.0.1, mit 12 gespeicherten Lichtstimmungen |
| Anschlüsse | LED-Daten an GPIO3; Taster an GPIO4 gegen GND |
| Versorgung | USB-C / 5 V, gemeinsame Masse für Controller und Streifen |
| Gehäuse | Base, innere ESP-Abdeckung „Mitte“, Diffusor und Deckel mit Druckstift |
| Drucker im Projekt | Bambu Lab P1S mit 0,4-mm-ObXidian-HF-Düse |
| Druckmaterial im Master-Projekt | Schwarzes PLA Matte für Gehäuseteile, transparentes PETG für den Diffusor |

Die Hardwarewerte wurden aus der aktiven WLED-Master-Sicherung übernommen. Die eingestellte Strombegrenzung beträgt 850 mA; das ist keine Verbrauchsmessung.

**Projektseiten:** [GitHub](https://github.com/poschtler/adventskalender-wled-2026) · [MakerWorld mit Druckprofil](https://makerworld.com/de/models/3753369-wled-light-esp32-c3#profileId-4319032)

## Nachbauen

1. Das [Bambu-Studio-Projekt](druck/Advenskalender_Master_korrigiert.3mf) öffnen und die [Druckhinweise](druck/README.md) lesen. Für andere Slicer gibt es vier einzelne [STL-Dateien](druck/STL).
2. Mit dem [Anschlussplan](elektronik/README.md) und der [Montageanleitung mit Fotos](docs/montage.md) die Elektronik und das Gehäuse zusammenbauen.
3. WLED installieren und die [Konfiguration sowie Lichtstimmungen](wled/README.md) einspielen. Der vollständige WLED-Quellcode und die offizielle Firmware sind ebenfalls enthalten.
4. Die [Bedienungsanleitung](docs/bedienung.md) und die [bebilderte Kurzanleitung](docs/WLED_Kurzanleitung_aktuell.png) erklären die Steuerung. Für mehrere gleich aufgebaute Lampen gibt es den [Serienflasher für macOS](flasher/README.md).

## CAD zum Anpassen

| Bauteil | Fusion | STEP |
| --- | --- | --- |
| Base | [F3D](cad/Fusion/01_Base.f3d) | [STEP](cad/STEP/01_Base.step) |
| Diffusor | [F3D](cad/Fusion/02_Kappe_Diffusor.f3d) | [STEP](cad/STEP/02_Kappe_Diffusor.step) |
| Deckel mit Druckstift | [F3D](cad/Fusion/03_Deckkappe_mit_Druckstift.f3d) | [STEP](cad/STEP/03_Deckkappe_mit_Druckstift.step) |
| Mitte / innere ESP-Abdeckung, im CAD „Body1“ | [F3D](cad/Fusion/04_Zusatzkoerper_Body1.f3d) | [STEP](cad/STEP/04_Zusatzkoerper_Body1.step) |
| Komplette Baugruppe mit Elektronikreferenzen | [F3D](cad/Fusion/Adventskalender_R6_v7_Komplett_mit_Referenzen.f3d) | [STEP](cad/STEP/Adventskalender_R6_v7_Komplett_mit_Referenzen.step) |

Die komplette Fusion-Datei enthält die Konstruktionshistorie und 105 Benutzerparameter. ESP- und Tastermodelle dienen zur Einbaukontrolle und werden nicht gedruckt. Hinweise zum geprüften Exportstand stehen im [CAD-Prüfbericht](docs/cad-pruefung.json).

## Entwurf, Quellen und Lizenz

Entwurf und Projekt: **Jonathan Post**, entwickelt mit Unterstützung von ChatGPT und Fusion MCP. Die eigenen Projektbeiträge stehen unter [CC BY 4.0](LICENSE): Du darfst sie verändern und kommerziell nutzen, wenn du Jonathan Post nennst und die Lizenzbedingungen einhältst.

WLED steht unter seiner eigenen [EUPL-Lizenz](wled/upstream/LICENSE-WLED.txt). Das ESP32-C3-Referenzmodell stammt von GrabCAD. Die Herkunft der Referenzen und der Lampen, die als Inspiration dienten, ist in [THIRD_PARTY.md](THIRD_PARTY.md) aufgeführt.
