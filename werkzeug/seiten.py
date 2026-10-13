"""
Baut die Seiten des Wikis aus den Texten in werkzeug/quelle/ (eine .txt je Seite).

Jede Seite bekommt oben ihren Kopf aus bilder/ (hell und dunkel) und unten den Weg zur
vorigen und nächsten Seite. Die Startseite, die Seitenleiste und die Fußzeile entstehen hier
ganz. Die Texte liegen als .txt vor, weil das Wiki jede .md im Repository als Seite zeigt.

    python3 werkzeug/erzeugen.py && python3 werkzeug/seiten.py
"""

import os

from erzeugen import GRUPPEN, SEITEN, dateiname

WERKZEUG = os.path.dirname(os.path.abspath(__file__))
WIKI = os.path.dirname(WERKZEUG)
BILD = "https://raw.githubusercontent.com/wiki/Cloakyi/innotebox/bilder/"
REPO = "https://github.com/Cloakyi/innotebox"

TITEL = {s[0]: s[1] for s in SEITEN}
SATZ = {s[0]: s[2] for s in SEITEN}


def bild(name, alt, breite=None, mit_thema=True):
    weite = ' width="%s"' % breite if breite else ""
    if not mit_thema:
        return '<img src="%s%s.svg"%s alt="%s">' % (BILD, name, weite, alt)
    return ('<picture><source media="(prefers-color-scheme: dark)" srcset="%s%s-dunkel.svg">'
            '<img src="%s%s-hell.svg"%s alt="%s"></picture>' % (BILD, name, BILD, name, weite, alt))


def karte(seite):
    return '<a href="%s">%s</a>' % (seite, bild("karte-" + dateiname(seite), "%s: %s" % (TITEL[seite], SATZ[seite]), "49%"))


def navigation(i):
    vorher = SEITEN[i - 1][0] if i > 0 else None
    danach = SEITEN[i + 1][0] if i + 1 < len(SEITEN) else None
    links = "[‹ %s](%s)" % (TITEL[vorher], vorher) if vorher else "[‹ Übersicht](Home)"
    rechts = "[%s ›](%s)" % (TITEL[danach], danach) if danach else "[Übersicht ›](Home)"
    return "\n\n<br>\n\n| | |\n|:---|---:|\n| %s | %s |\n" % (links, rechts)


def seite(i, name):
    with open(os.path.join(WERKZEUG, "quelle", name + ".txt"), encoding="utf-8") as datei:
        text = datei.read().strip()
    kopf = bild("kopf-" + dateiname(name), "%s. %s" % (TITEL[name], SATZ[name]), "100%")
    return "%s\n\n%s%s" % (kopf, text, navigation(i))


def startseite():
    teile = [
        bild("start", "InNoteBox, das Wiki zur App. Notizen sind eine Arbeitsfläche, kein Archiv.", "100%"),
        "",
        "**InNoteBox** ist eine Notizen-App für Android, die für dich aufräumt. Alles Neue landet im "
        "**Eingang**, woran du arbeitest, liegt im **Workspace**, und was ruht, wandert nachts ins "
        "**Archiv**. Die Suche findet es jederzeit wieder. Kein Konto, kein Server, KI nur auf dem Handy, "
        "und der Abgleich läuft über dein eigenes Google Drive.",
        "",
        "> [!TIP]",
        "> **Neu hier?** Fang mit [Installieren](Installieren) und [Erste Schritte](Erste-Schritte) an. "
        "Das Wiki beschreibt die neueste Fassung aus den [Releases](%s/releases)." % REPO,
    ]
    for gruppe, seiten in GRUPPEN:
        teile += ["", "## " + gruppe, ""]
        for a in range(0, len(seiten), 2):
            teile.append(" ".join(karte(s) for s in seiten[a:a + 2]))
            teile.append("")
    teile += [
        "## Schnell zur Hilfe",
        "",
        "| | |",
        "|---|---|",
        "| Etwas funktioniert nicht | [Probleme lösen](Probleme-lösen) oder [Fehler melden](%s/issues/new?template=1-fehler.yml) |" % REPO,
        "| Eine Frage | [Häufige Fragen](Häufige-Fragen) oder [in den Diskussionen fragen](%s/discussions/categories/q-a) |" % REPO,
        "| Eine Idee | [Wunsch oder Idee](%s/issues/new?template=2-wunsch.yml) |" % REPO,
        "| Ohne GitHub-Konto | support@cloaki.de |",
    ]
    return "\n".join(teile) + "\n"


def seitenleiste():
    zeilen = ['<img src="%szeichen-home.svg" width="16" alt=""> **[Übersicht](Home)**' % BILD, ""]
    for gruppe, seiten in GRUPPEN:
        zeilen.append("**%s**<br>" % gruppe)
        for s in seiten:
            zeilen.append('<img src="%szeichen-%s.svg" width="16" alt=""> [%s](%s)<br>' % (BILD, dateiname(s), TITEL[s], s))
        zeilen.append("")
    zeilen += [
        "---",
        "",
        "[⬇️ Neueste Fassung](%s/releases)<br>" % REPO,
        "[🐞 Fehler melden](%s/issues/new/choose)<br>" % REPO,
        "[💬 Diskussionen](%s/discussions)<br>" % REPO,
        "[🌐 innotebox.de](https://innotebox.de)",
    ]
    return "\n".join(zeilen) + "\n"


def fusszeile():
    return ("[InNoteBox](%s) · [Webseite](https://innotebox.de) · [Releases](%s/releases) · "
            "[Datenschutz](https://innotebox.de/datenschutz) · [Impressum](https://innotebox.de/impressum)<br>\n"
            "<sub>Eine App von [Cloaki](https://cloaki.de). Die Symbole sind Material Symbols von Google "
            "(Apache 2.0), die Schrift ist Google Sans Flex (SIL Open Font License).</sub>\n" % (REPO, REPO))


def schreiben(name, inhalt):
    with open(os.path.join(WIKI, name + ".md"), "w", encoding="utf-8", newline="\n") as datei:
        datei.write(inhalt)


def main():
    for i, (name, *_rest) in enumerate(SEITEN):
        schreiben(name, seite(i, name))
    schreiben("Home", startseite())
    schreiben("_Sidebar", seitenleiste())
    schreiben("_Footer", fusszeile())


if __name__ == "__main__":
    main()
