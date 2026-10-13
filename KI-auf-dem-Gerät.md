<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-ki-auf-dem-geraet-dunkel.svg"><img src="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-ki-auf-dem-geraet-hell.svg" width="100%" alt="KI auf dem Gerät. Titelvorschläge und Aufbereiten, nur auf dem Handy und nur mit deinem Ja."></picture>

InNoteBox nutzt die KI, die auf manchen Handys direkt eingebaut ist: **Gemini Nano**, über Android AICore. Sie rechnet **auf dem Handy**. Deine Notizen gehen dabei nicht ins Netz.

## Was die KI macht

| Funktion | Wo |
|---|---|
| **Titel vorschlagen** | Im Fenster für den Titel, wenn du eine Notiz verschiebst, und auf der Seite eines Transkripts |
| **Text aufbereiten** | Macht aus einem Transkript einen lesbaren Text |
| **Titel und Tag nachts** | Notizen, die nachts ohne Titel ins Archiv gewandert sind, bekommen beim nächsten Öffnen der App einen Titel und einen passenden Tag |
| **Übersetzen** | Als einer von drei Wegen, siehe [Übersetzen](Übersetzen) |

Die KI arbeitet nur, solange die App offen ist. So verlangt es Google.

## Nur mit deinem Ja

Die Schnittstelle zur KI heißt ML Kit und stammt von Google. Sie schickt Google Kennzahlen über ihre Nutzung, etwa Gerät, App-Version, Fehlercodes und eingestellte Sprachen, aber **nie den Inhalt deiner Notizen**. Deshalb ist die KI zunächst aus, und die App fragt beim ersten Start, bevor sie ML Kit überhaupt startet.

- **„Einschalten“** geht erst mit dem Haken bei **„Ich bin mindestens 18 Jahre alt.“** Das verlangen die Bedingungen von Google.
- Unter **Einstellungen, Sprache und KI** steht nach dem Einschalten **„Zugestimmt am“** mit dem Datum.
- **Ausschalten** nimmt die Zustimmung zurück. Beim nächsten Einschalten fragt die App neu.
- Ohne Zustimmung ruft die App ML Kit nicht auf, auch nicht, um zu prüfen, ob das Gerät die KI kann.

Was genau an Google geht, steht in der [Datenschutzerklärung](https://innotebox.de/datenschutz).

## Welche Handys das können

Gemini Nano gibt es auf aktuellen Pixel und einigen anderen neuen Handys. Unter **Einstellungen, Sprache und KI** steht, was dein Gerät kann, zum Beispiel **„Dieses Gerät bietet alle KI-Funktionen dieser App.“** Fehlt etwas, steht dort, was. Der Rest der App funktioniert auf jedem Handy gleich.

Muss ein Modell erst geladen werden, bietet die App einen Knopf dafür an. Von selbst lädt sie nichts.

## Verarbeitung im Netz

Ein eigener Schalter unter **Einstellungen, Sprache und KI** erlaubt, Sprachpakete für die Übersetzung von Google zu laden, etwa 30 MB je Sprache. Ein Fenster erklärt vorher, was geladen wird und was dabei an Google geht. **„Ich stimme zu“** erscheint erst, wenn du bis unten gelesen hast.

<br>

| | |
|:---|---:|
| [‹ Sprachnotizen](Sprachnotizen) | [Übersetzen ›](Übersetzen) |
