<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-probleme-loesen-dunkel.svg"><img src="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-probleme-loesen-hell.svg" width="100%" alt="Probleme lösen. Wenn etwas nicht klappt: die häufigsten Fälle und was hilft."></picture>

Hier stehen die Fälle, nach denen am häufigsten gefragt wird. Steht deiner nicht dabei, frag in den [Diskussionen](https://github.com/Cloakyi/innotebox/discussions/categories/q-a) oder [melde einen Fehler](https://github.com/Cloakyi/innotebox/issues/new/choose).

## Installieren

<details>
<summary><b>Android blockiert die Installation</b></summary>

Neuere Android-Fassungen blocken Apps von Entwicklern, die Google nicht bestätigt hat. Unter [Installieren](Installieren#wenn-android-die-installation-blockiert) stehen zwei Wege, wie es trotzdem geht, einer davon ohne Wartezeit.
</details>

<details>
<summary><b>„App nicht installiert“ oder ein Konflikt mit der vorhandenen App</b></summary>

Dann ist eine Fassung mit anderer Signatur installiert, etwa eine Testfassung. Sichere deine Notizen, deinstalliere die alte App, installiere die neue und lies die Sicherung wieder ein. Siehe [Sichern und Wiederherstellen](Sichern-und-Wiederherstellen).
</details>

## Sprachnotizen

<details>
<summary><b>„Auf diesem Gerät gibt es keine Spracherkennung für die eingestellte Sprache“</b></summary>

Transkripte gehen ab Android 13 und nur, wenn das Handy eine Spracherkennung auf dem Gerät mitbringt. Prüf auch die Sprache unter **Einstellungen, Sprache und KI**. Die Aufnahme selbst bleibt immer erhalten.
</details>

<details>
<summary><b>„Keine Spracherkennung für Deutsch“ mit Code 0</b></summary>

Diese Meldung kam bis Alpha 11. Google hat die alte Spracherkennung für fremde Apps abgeschaltet. [Aktualisiere](Installieren#aktualisieren) auf die neueste Fassung.
</details>

<details>
<summary><b>„Sprachpaket laden“ tut scheinbar nichts</b></summary>

Android lädt Sprachpakete manchmal erst im WLAN oder während das Handy lädt. Warte etwas und öffne die Notiz dann neu.
</details>

<details>
<summary><b>„Transkript erstellen“ ist blass</b></summary>

Die KI ist aus. Das Umwandeln in Text hängt am KI-Schalter unter **Einstellungen, Sprache und KI**. Darunter steht ein Knopf, der direkt dorthin führt.
</details>

## KI

<details>
<summary><b>Kein Titelvorschlag, kein „Text aufbereiten“</b></summary>

Die KI braucht Gemini Nano auf dem Handy. Unter **Einstellungen, Sprache und KI** steht, was dein Gerät kann. Muss ein Modell erst geladen werden, steht dort ein Knopf dafür. Nachts arbeitet die KI nicht; die App holt Titel beim nächsten Öffnen nach.
</details>

## Abgleich

<details>
<summary><b>Der Abgleich hängt oder meldet einen Fehler</b></summary>

Prüf das Netz und tippe auf **„Jetzt abgleichen“**. Ist Google gerade überlastet, versucht es die App von selbst später noch einmal. Hilft das nicht: **„Trennen“** und neu verbinden. Deine Notizen auf dem Handy bleiben dabei, wie sie sind.
</details>

<details>
<summary><b>Eine Notiz ist doppelt da</b></summary>

Wurde sie auf zwei Handys gleichzeitig geändert, behält die App beide Fassungen und legt eine Kopie an. Übernimm, was du brauchst, und wirf die andere weg.
</details>

## Erinnerungen

<details>
<summary><b>Die Erinnerung kommt zu spät</b></summary>

Es fehlt die Erlaubnis **„Erinnerungen auf die Minute“**, oder das Energiesparen hält die App an. Beides steht beim Start unter **„Was die App braucht“**.
</details>

<details>
<summary><b>Die Ausnahme vom Energiesparen ist plötzlich wieder weg</b></summary>

Der **adaptive Akku** von Android nimmt Ausnahmen manchmal von selbst zurück. Die App fragt dann zu Recht erneut. InNoteBox rechnet im Hintergrund kaum, die Ausnahme kostet also praktisch keinen Akku.
</details>

## Sperre

<details>
<summary><b>„PIN verwenden“ ist nicht verfügbar</b></summary>

Dann ist bei Android die **Identitätsprüfung** aktiv, und das Handy hält den Ort nicht für vertrauenswürdig. Android lässt dann nur Fingerabdruck oder Gesicht zu. Das lässt sich in den Sicherheitseinstellungen von Android ändern, nicht in der App.
</details>

<details>
<summary><b>Bildschirmfotos sind schwarz</b></summary>

Der **Aufnahmeschutz** ist an. Schalte ihn unter **Einstellungen, Sicherheit** kurz aus.
</details>

## Nichts hilft?

Dann [melde einen Fehler](https://github.com/Cloakyi/innotebox/issues/new?template=1-fehler.yml) mit Handy, Android-Version und den Schritten dorthin, oder schreib an support@cloaki.de.

<br>

| | |
|:---|---:|
| [‹ Datenschutz](Datenschutz) | [Häufige Fragen ›](Häufige-Fragen) |
