<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-installieren-dunkel.svg"><img src="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-installieren-hell.svg" width="100%" alt="Installieren. App laden, installieren, aktualisieren und ihre Herkunft prüfen."></picture>

InNoteBox gibt es nicht im Play Store, sondern als APK auf GitHub. Das ist die Datei, aus der Android eine App installiert. Jede Fassung baut und signiert GitHub selbst aus dem Quelltext, und nur die neueste wird angeboten.

> [!NOTE]
> InNoteBox braucht **Android 12 oder neuer**. Transkripte von Sprachnotizen gehen ab **Android 13**.

## Die App laden

1. Öffne die [Releases](https://github.com/Cloakyi/innotebox/releases). Ganz oben steht die neueste Fassung.
2. Scroll bis zu **Assets** und tippe auf `InNoteBox-Alpha-….apk`.
3. Öffne die Datei aus den Downloads. Android fragt beim ersten Mal, ob dein Browser Apps installieren darf. Erlaube es für diesen einen Vorgang.
4. Tippe auf **Installieren**.

Danach steht InNoteBox bei deinen Apps. Wie es weitergeht, steht unter [Erste Schritte](Erste-Schritte).

## Wenn Android die Installation blockiert

Neuere Android-Fassungen blocken Apps von Entwicklern, die Google nicht bestätigt hat, also von allen, die nicht über den Play Store verteilen. Auf einem Pixel gibt es zwei Wege.

### Schnell, ohne Warten

1. Halte das Symbol des **Play Store** gedrückt und öffne **App-Info**.
2. Tippe auf **Deaktivieren**.
3. Installiere InNoteBox.
4. Aktiviere den Play Store danach in der App-Info wieder. Das solltest du nicht vergessen, sonst bekommen deine anderen Apps keine Updates.

### Offiziell, mit 24 Stunden Wartezeit

1. Öffne in den Einstellungen die **Entwickleroptionen**. Fehlen sie, tippe unter **Einstellungen, Über das Telefon** sieben Mal auf die **Build-Nummer**.
2. Scroll fast ganz nach unten zu **Apps von nicht bestätigten Entwicklern**.
3. Schalte die Option ein und folge den Anweisungen.

> [!WARNING]
> **Starte das Handy sofort neu** und warte erst danach die 24 Stunden ab. Wer zuerst wartet und dann neu startet, findet die Option wieder ausgeschaltet und muss von vorne anfangen.

## Aktualisieren

Die App sucht nicht selbst nach Updates. Neue Fassungen erscheinen unter [Releases](https://github.com/Cloakyi/innotebox/releases). Installiere die neue APK einfach über die alte. Deine Notizen bleiben dabei erhalten.

> [!TIP]
> Meldet Android einen Konflikt, ist eine Fassung mit anderer Signatur installiert, etwa eine Testfassung. Sichere dann deine Notizen unter **Einstellungen, Sichern und Wiederherstellen**, deinstalliere die alte App, installiere die neue und spiel die Sicherung wieder ein. Wie das geht, steht unter [Sichern und Wiederherstellen](Sichern-und-Wiederherstellen).

## Prüfen, ob die APK echt ist

GitHub bescheinigt bei jeder Fassung, dass die APK genau aus diesem Quelltext gebaut wurde. Mit der [Befehlszeile von GitHub](https://cli.github.com) prüfst du das selbst:

```bash
gh attestation verify InNoteBox-Alpha-12.1.apk --repo Cloakyi/innotebox
```

Am Ende steht `Verification succeeded!`. Außerdem steht bei jedem Release die SHA-256-Prüfsumme der Datei. Der Signaturschlüssel hat diesen Fingerabdruck (SHA-256):

```
26:6B:54:8B:B3:CE:C3:A2:C4:55:DB:A9:F1:00:35:D4:A2:44:01:CE:F1:9F:85:D4:87:E3:B1:74:3C:D3:40:90
```

## Ohne Google-Dienste

InNoteBox läuft auch auf Handys ohne Google-Dienste. Dann fallen die KI, die Übersetzung über ML Kit und der Abgleich mit Google Drive weg. Alles andere funktioniert unverändert.

<br>

| | |
|:---|---:|
| [‹ Übersicht](Home) | [Erste Schritte ›](Erste-Schritte) |
