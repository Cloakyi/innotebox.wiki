<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-abgleich-ueber-google-drive-dunkel.svg"><img src="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-abgleich-ueber-google-drive-hell.svg" width="100%" alt="Abgleich über Google Drive. Mehrere Geräte, ein Ordner in deinem eigenen Drive."></picture>

Mit dem Abgleich sind deine Notizen auf mehreren Handys gleich. Es gibt dafür **keinen Server von uns** und **kein Konto bei uns**. Die Notizen liegen in **deinem eigenen Google Drive**, in einem Ordner, den die App anlegt.

## Verbinden

1. **Einstellungen, Abgleich**, dann **Google Drive verbinden**.
2. Konto wählen und zustimmen.
3. Kurz danach steht dort **„gerade abgeglichen“**, und in deinem Drive gibt es den Ordner **„InNoteBox“**.

Die App sieht in deinem Drive **nur die Dateien, die sie selbst angelegt hat**. Alles andere in deinem Drive bleibt für sie unsichtbar. So ist die Berechtigung bei Google eingestellt (`drive.file`).

## Wann abgeglichen wird

Ist **„Abgleich von selbst“** an, gleicht die App ab, wenn sich etwas ändert, wenn du sie öffnest oder verlässt und wenn das Netz zurück ist. Viele Änderungen gehen dabei in einem Zug hoch. Ist Google gerade überlastet, versucht die App es im Hintergrund später noch einmal.

**„Jetzt abgleichen“** stößt es von Hand an. Darunter steht, wann zuletzt abgeglichen wurde, und **„Letzte Prüfung ohne Befund“**, wenn alles stimmt.

Während du eine Notiz bearbeitest, wird nicht abgeglichen. Am Rand einer Karte siehst du kurz, wenn sie in Drive angekommen ist.

## Zwei Handys, eine Notiz

- Änderst du eine Notiz auf zwei Handys gleichzeitig, gewinnt nicht einfach die letzte. Weichen die Fassungen ab, entsteht eine **Kopie**, und beide bleiben erhalten.
- Löschst du eine Notiz endgültig, verschwindet sie auf allen Handys. Fehlt eine Datei in Drive dagegen nur, löscht die App deshalb nichts.
- Ordner, ihre Reihenfolge und das Archiv kommen genauso an.

## Nur auf diesem Handy

Über die drei Punkte einer Notiz, **„Nicht mehr synchronisieren“**: Die Notiz bleibt nur auf diesem Handy und wird aus Drive entfernt, ohne dass sie auf deinen anderen Handys gelöscht wird.

## Sicherung in Drive

Einmal am Tag legt die App beim ersten Öffnen eine Sicherung in den Ordner **„InNoteBox-Backup“**, wenn alles in Ordnung ist. **„Jetzt sichern“** neben „Jetzt abgleichen“ macht das sofort. Aufbewahrt werden die letzten sieben Tage, vier Montage und zwölf Monatserste. Eine solche Datei liest du unter [Sichern und Wiederherstellen](Sichern-und-Wiederherstellen) wieder ein.

## Trennen

**„Trennen“** beendet den Abgleich sofort, auch ohne Netz. Zusätzlich kannst du den Zugriff in deinem Google-Konto unter **„Drittanbieter-Apps und -Dienste“** entziehen. Der Ordner in deinem Drive bleibt stehen, bis du ihn selbst löschst.

Wie das Datenformat aussieht, steht für Entwickler in [SYNC.md](https://github.com/Cloakyi/innotebox/blob/main/SYNC.md).

<br>

| | |
|:---|---:|
| [‹ Erinnerungen und Kalender](Erinnerungen-und-Kalender) | [Sichern und Wiederherstellen ›](Sichern-und-Wiederherstellen) |
