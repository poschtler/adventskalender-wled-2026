# Druckdaten für die Adventskalender-Lampe

Das bearbeitbare [Bambu-Studio-Masterprojekt](Advenskalender_Master_korrigiert.3mf) enthält alle vier Druckteile. Es stammt aus der vom Projekturheber abgelegten `Advenskalender_Master.3mf`. Die Originaldatei liegt zusätzlich unverändert unter [`3d_print/`](../3d_print/Advenskalender_Master.3mf).

In der korrigierten Kopie wurde ausschließlich **Füllungsfilament = Standard / Objektfilament** gesetzt. Im Original war hierfür Filament 1 (PETG) fest gewählt, obwohl die schwarzen Teile Filament 3 (PLA) verwenden. Geometrie, Ausrichtung und die übrigen Einstellungen wurden beibehalten.

| Teil / Platte | Einstellungen der aktuellen Master-Datei |
| --- | --- |
| Base, Deckel und Mitte / Platte 1 | PLA Matte Schwarz, 0,20 mm Schichten, 3 Wände, 15 % Füllung, ohne Stützen |
| Diffusor / Platte 2 | Transparentes PETG, 0,20 mm, eine Wand, 0 % Füllung, keine oberen Deckschichten, Vasenmodus; äußere Fuzzy Skin mit 0,20 mm Dicke |
| Drucker | Bambu Lab P1S, benutzerdefiniertes Profil für 0,4-mm-ObXidian-HF-Düse |

Die alten Druckaufträge verwendeten für Base und Deckel **4 Wände** und für die Mitte **0,08 mm / 2 Wände**. Die neu erstellte Master-Datei reproduziert diese Werte daher noch nicht vollständig. Die Tabelle oben beschreibt den tatsächlichen Inhalt der bereitgestellten Datei.

Die [STL-Dateien](STL) enthalten dieselben vier Netze, jeweils in der Druckausrichtung des Masters, in Millimetern und auf Z = 0 gesetzt. STL speichert keine Material- oder Slicereinstellungen. Beim Diffusor muss der Vasenmodus separat eingerichtet werden.

Die vorhandenen älteren `.3mf`-Druckaufträge unter `3d_print/` dienen als Archiv der früheren Fertigung. Sie enthalten überwiegend bereits berechnete Druckbahnen statt bearbeitbarer Modellgeometrie und sind an die damalige Maschine gebunden. Für Anpassungen das neue Masterprojekt oder die CAD-Dateien verwenden.

Die Originalfotos zeigen eine gebaute Lampe. Ein neuer physischer Probedruck der rekonstruierten Master-Einstellungen ist noch nicht bestätigt. Geometrie- und Slicerprüfungen stehen in [`docs/druck-pruefung.json`](../docs/druck-pruefung.json).
