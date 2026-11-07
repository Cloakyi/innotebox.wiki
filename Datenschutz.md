<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-datenschutz-dunkel.svg"><img src="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-datenschutz-hell.svg" width="100%" alt="Datenschutz. Was auf dem Handy bleibt und was wohin geht."></picture>

InNoteBox ist so gebaut, dass möglichst wenig das Handy verlässt. Hier steht das Wichtigste in einfachen Worten. Verbindlich ist die [Datenschutzerklärung](https://innotebox.de/datenschutz) auf der Webseite.

## Was auf dem Handy bleibt

**Alles, solange du nichts einschaltest.** Notizen, Bilder, Aufnahmen und Transkripte liegen in der App auf deinem Handy. Es gibt keinen Server von uns, kein Konto bei uns, keine Werbung und keine Auswertung durch uns.

## Was wohin geht, wenn du es einschaltest

| Funktion | Was passiert |
|---|---|
| [Abgleich über Google Drive](Abgleich-über-Google-Drive) | Deine Notizen gehen in **dein eigenes** Google Drive, in einen Ordner der App. Wir sehen davon nichts. |
| [KI auf dem Gerät](KI-auf-dem-Gerät) | Rechnet auf dem Handy. ML Kit schickt Google Kennzahlen über die Nutzung, **nie Inhalte**. Nur nach deiner Zustimmung. |
| [Sprachnotizen umwandeln](Sprachnotizen) | Die Spracherkennung von Android auf dem Handy. Die Aufnahme verlässt das Gerät nicht. |
| [Übersetzen über ML Kit](Übersetzen) | Lädt einmal je Sprache ein Paket von Google. Nur nach deiner Zustimmung. |
| [Kalender](Erinnerungen-und-Kalender) | Termine liegen auf dem Handy und gehen mit dem Abgleich in dein Drive. Mit dem Kalender des Handys oder einem anderen Kalenderdienst verbindet sich die App nicht. |

## Was verschlüsselt ist

**Derzeit nichts durch die App selbst.** Datenbank, Bilder und Aufnahmen liegen im privaten Speicher der App, an den andere Apps nicht herankommen; ist dein Handy verschlüsselt, was bei Android ab Version 10 Standard ist, sind sie es dadurch auch. Die Sicherungsdatei `.notesbak` und die Dateien in Google Drive sind lesbares JSON. Die [Sperre](Sperre-und-Aufnahmeschutz) schützt die Oberfläche, nicht die Dateien. Eine Verschlüsselung ist geplant.

## Was die App nicht tut

- Sie sucht nicht nach Updates und lädt keine Programmteile nach.
- Sie liest keine Bilder aus deiner Galerie, nur die, die du auswählst.
- Sie fragt keine Standortdaten ab und entfernt den Standort aus eingefügten Fotos.
- Sie startet ML Kit nicht von selbst, auch nicht beim Start der App. Das prüft GitHub bei jedem Bau automatisch.

## Nachprüfen

Der Quelltext ist offen. Wer es genau wissen will, kann mit einer App wie PCAPdroid mitschneiden: Ohne KI und ohne Abgleich baut InNoteBox keine Verbindung zu Google auf.

<br>

| | |
|:---|---:|
| [‹ Sperre und Aufnahmeschutz](Sperre-und-Aufnahmeschutz) | [Probleme lösen ›](Probleme-lösen) |
