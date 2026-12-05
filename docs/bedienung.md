# Dein kleines WLED-Licht

USB anschließen, eine Lichtstimmung wählen und das kleine Licht aufstellen. Die fünf LEDs sitzen gemeinsam auf einem kurzen LED-Streifen. Die transparente, strukturierte Kappe verteilt ihr Licht rund um das Gehäuse.

## Bedienung mit den gespeicherten Master-Einstellungen

- **Kurz drücken:** zur nächsten der zwölf Lichtstimmungen wechseln.
- **Gedrückt halten:** Licht ein- oder ausschalten.
- **Doppelklick:** Warmweiß aufrufen.

Diese Belegung gilt für die mitgelieferte Master-Konfiguration und die [aktuelle bebilderte Kurzanleitung](WLED_Kurzanleitung_aktuell.png).

## Mit dem Handy oder Computer steuern

Nach einer frischen WLED-Installation mit dem Geräte-WLAN verbinden und `http://4.3.2.1` öffnen. Bei einem unveränderten WLED-Standardzugang heißt das WLAN `WLED-AP` und das Passwort `wled1234`. Die Lampe benötigt dafür keinen Internetzugang.

In der Oberfläche kannst du Farben, Helligkeit und Effekte auswählen. Optional verbindest du die Lampe unter **Config → WiFi Setup** mit deinem eigenen WLAN. Danach ist sie unter der vom Router vergebenen Adresse erreichbar und kann beispielsweise über die WLED-Integration in Home Assistant verwendet werden.

So wird aus dem Adventskalender-Geschenk später ein kleines Statuslicht: Grün, wenn die Waschmaschine fertig ist, Rot als Hinweis auf eine offene Tür oder ein warmes Licht für den Abend. Diese Beispiele benötigen passende Automationen im eigenen Smart Home.
