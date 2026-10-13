<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-mitmachen-dunkel.svg"><img src="https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/kopf-mitmachen-hell.svg" width="100%" alt="Mitmachen. Testen, Fehler melden, Ideen teilen und Code beitragen."></picture>

InNoteBox ist ein kleines Projekt, und jede Rückmeldung hilft. Du musst dafür nicht programmieren können.

## Testen

Die [Testliste](https://github.com/Cloakyi/innotebox/blob/main/TESTEN.md) führt dich einmal durch die ganze App. Der Schnelltest dauert etwa zehn Minuten, die übrigen Bereiche nimmst du dir einzeln vor. Rückmeldung gibst du über die Vorlage [Testbericht](https://github.com/Cloakyi/innotebox/issues/new?template=3-testbericht.md).

> [!IMPORTANT]
> Issues sind öffentlich. Zeig auf Bildschirmfotos nur Testnotizen.

## Fehler melden und Wünsche äußern

| Was | Wo |
|---|---|
| Etwas funktioniert nicht | [Fehler melden](https://github.com/Cloakyi/innotebox/issues/new?template=1-fehler.yml) |
| Etwas sollte die App können | [Wunsch oder Idee](https://github.com/Cloakyi/innotebox/issues/new?template=2-wunsch.yml) |
| Eine Frage | [Diskussionen, Q&A](https://github.com/Cloakyi/innotebox/discussions/categories/q-a) |
| Eine lose Idee zum Weiterdenken | [Diskussionen, Ideas](https://github.com/Cloakyi/innotebox/discussions/categories/ideas) |
| Eine Sicherheitslücke | vertraulich, siehe [SECURITY.md](https://github.com/Cloakyi/innotebox/blob/main/SECURITY.md) |
| Ohne GitHub-Konto | support@cloaki.de |

Ein guter Fehlerbericht sagt, was du getan hast, was du erwartet hast und was stattdessen passiert ist, dazu Handy, Android-Version und die Fassung der App. Das Formular fragt nach allem davon.

## Wünsche prüfen

Ein Wunsch passt gut zu InNoteBox, wenn er diese drei Fragen mit Ja beantwortet:

1. Macht er das Festhalten leichter?
2. Kommt er ohne eine Entscheidung vor dem Schreiben aus?
3. Nimmt er dir Arbeit ab, statt dir neue zu machen?

## Code beitragen

InNoteBox ist in Kotlin mit Jetpack Compose und Material 3 geschrieben. So baust du die App selbst:

1. [Android Studio](https://developer.android.com/studio) installieren. Es bringt das passende JDK mit.
2. Das Repository klonen:
   ```bash
   git clone https://github.com/Cloakyi/innotebox.git
   ```
3. Bauen und testen, ohne Gerät:
   ```bash
   ./gradlew assembleDebug testDebugUnitTest lintDebug
   ```

Bevor du einen Pull Request öffnest, lies [CONTRIBUTING.md](https://github.com/Cloakyi/innotebox/blob/main/CONTRIBUTING.md). Dort steht, unter welcher Lizenz dein Beitrag steht und was vorher zu prüfen ist. Die Entscheidungen hinter dem Code stehen in [docs/ENTSCHEIDUNGEN.md](https://github.com/Cloakyi/innotebox/blob/main/docs/ENTSCHEIDUNGEN.md); manches, was ungewöhnlich aussieht, ist dort begründet.

## Miteinander

Für alle Bereiche des Projekts gelten die Regeln in [CODE_OF_CONDUCT.md](https://github.com/Cloakyi/innotebox/blob/main/CODE_OF_CONDUCT.md): freundlich, sachlich und mit Rücksicht auf die Privatsphäre anderer.

<br>

| | |
|:---|---:|
| [‹ Häufige Fragen](Häufige-Fragen) | [Übersicht ›](Home) |
