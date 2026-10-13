"""
Zeichnet die Bilder dieses Wikis nach bilder/, je einmal hell und einmal dunkel.

Die Bilder sehen aus wie InNoteBox: dieselben Farben, dieselbe Schrift (Google Sans Flex, als
Umrisse aus glyphen.json), Karten mit 16 dp Ecken und Haarlinie. Jede Seite hat ihre Farbe aus
der Tag-Palette der App und ihr Symbol aus den Material Symbols (Apache 2.0), wie in der App.

Welche Seiten es gibt, steht in SEITEN. Läuft nur mit Python, ohne Zusatzpakete:

    python3 werkzeug/erzeugen.py
"""

import base64
import json
import os
import re

WERKZEUG = os.path.dirname(os.path.abspath(__file__))
WIKI = os.path.dirname(WERKZEUG)
BILDER = os.path.join(WIKI, "bilder")

with open(os.path.join(WERKZEUG, "glyphen.json"), encoding="utf-8") as datei:
    SCHRIFT = json.load(datei)

DUNKEL = {
    "name": "dunkel", "hintergrund": "#001137", "karte": "#000C2C", "flaeche": "#011742",
    "linie": "#39476C", "text": "#DEE5FF", "nebentext": "#9CAAD5", "primaer": "#7AAFFF",
}
HELL = {
    "name": "hell", "hintergrund": "#EEF0FF", "karte": "#F6F6FF", "flaeche": "#E2E7FF",
    "linie": "#9EACD7", "text": "#1F2D51", "nebentext": "#4D5A81", "primaer": "#005BAC",
}

# Seite, Titel, Satz darunter, Symbol, Farbe aus der Tag-Palette
SEITEN = [
    ("Installieren", "Installieren", "App laden, installieren, aktualisieren und ihre Herkunft prüfen.", "install_mobile", "#039BE5"),
    ("Erste-Schritte", "Erste Schritte", "Vom ersten Start bis zur ersten Notiz in zehn Minuten.", "rocket_launch", "#33B679"),
    ("Der-Fluss", "Eingang, Workspace, Archiv", "Die Idee hinter der App und wie Notizen durch sie wandern.", "inbox", "#3F51B5"),
    ("Notizen-schreiben", "Notizen schreiben", "Text, Listen, Bilder, Farben, Tags und Teilen aus anderen Apps.", "edit_note", "#0B8043"),
    ("Sprachnotizen", "Sprachnotizen", "Aufnehmen, abhören, Pausen überspringen und in Text umwandeln.", "mic", "#8E24AA"),
    ("KI-auf-dem-Gerät", "KI auf dem Gerät", "Titelvorschläge und Aufbereiten, nur auf dem Handy und nur mit deinem Ja.", "auto_awesome", "#7986CB"),
    ("Übersetzen", "Übersetzen", "Drei Wege, Notizen und markierten Text zu übersetzen.", "translate", "#00897B"),
    ("Suchen", "Suchen", "Volltextsuche über alles, mit Filtern, die sich kombinieren lassen.", "search", "#039BE5"),
    ("Ordnermodus", "Ordnermodus", "Ordner statt Stufen, mit eigenem Archiv. Jederzeit umschaltbar.", "folder", "#F6BF26"),
    ("Papierkorb", "Papierkorb", "Wegwerfen, zurückholen und endgültig löschen.", "delete", "#D50000"),
    ("Erinnerungen-und-Kalender", "Erinnerungen und Kalender", "Erinnerungen auf die Minute, auf Wunsch im Kalender des Handys.", "notifications", "#F4511E"),
    ("Abgleich-über-Google-Drive", "Abgleich über Google Drive", "Mehrere Geräte, ein Ordner in deinem eigenen Drive.", "cloud_sync", "#3F51B5"),
    ("Sichern-und-Wiederherstellen", "Sichern und Wiederherstellen", "Eine Datei mit allem, die du selbst in der Hand hast.", "backup", "#00897B"),
    ("Sperre-und-Aufnahmeschutz", "Sperre und Aufnahmeschutz", "Fingerabdruck, Gesicht oder PIN, und keine Bildschirmfotos.", "lock", "#616161"),
    ("Datenschutz", "Datenschutz", "Was auf dem Handy bleibt und was wohin geht.", "shield", "#3F51B5"),
    ("Probleme-lösen", "Probleme lösen", "Wenn etwas nicht klappt: die häufigsten Fälle und was hilft.", "build", "#E67C73"),
    ("Häufige-Fragen", "Häufige Fragen", "Kurze Antworten auf das, was oft gefragt wird.", "help", "#7986CB"),
    ("Mitmachen", "Mitmachen", "Testen, Fehler melden, Ideen teilen und Code beitragen.", "volunteer_activism", "#E67C73"),
]

# Wie die Seiten auf der Startseite gruppiert sind
GRUPPEN = [
    ("Loslegen", ["Installieren", "Erste-Schritte", "Der-Fluss"]),
    ("Schreiben und finden", ["Notizen-schreiben", "Sprachnotizen", "KI-auf-dem-Gerät", "Übersetzen", "Suchen"]),
    ("Ordnung", ["Ordnermodus", "Papierkorb", "Erinnerungen-und-Kalender"]),
    ("Daten und Sicherheit", ["Abgleich-über-Google-Drive", "Sichern-und-Wiederherstellen", "Sperre-und-Aufnahmeschutz", "Datenschutz"]),
    ("Hilfe", ["Probleme-lösen", "Häufige-Fragen", "Mitmachen"]),
]


def _kanal(c):
    c = c / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def leuchtdichte(farbe):
    r, g, b = (int(farbe[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * _kanal(r) + 0.7152 * _kanal(g) + 0.0722 * _kanal(b)


def kontrast(a, b):
    la, lb = sorted((leuchtdichte(a), leuchtdichte(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def lesbar(farbe, grund, mindestens=3.0):
    """Wie lesbareFarbe in der App: Reicht der Kontrast zur Karte nicht, wird die Farbe
    schrittweise Richtung Weiß (dunkles Thema) oder Schwarz (helles Thema) gemischt."""
    ziel = (255, 255, 255) if leuchtdichte(grund) < 0.2 else (0, 0, 0)
    r, g, b = (int(farbe[i:i + 2], 16) for i in (1, 3, 5))
    for schritt in range(0, 21):
        t = schritt / 20
        neu = "#%02X%02X%02X" % tuple(round(c + (z - c) * t) for c, z in zip((r, g, b), ziel))
        if kontrast(neu, grund) >= mindestens:
            return neu
    return neu


def symbol(name):
    """Der Pfad eines Material Symbols (Raster 960, y von -960 bis 0)."""
    with open(os.path.join(WERKZEUG, "symbole", name + ".svg"), encoding="utf-8") as datei:
        return re.search(r'd="([^"]+)"', datei.read()).group(1)


def dateiname(seite):
    """Dateinamen ohne Umlaute, damit jede Adresse überall gleich aussieht."""
    ersatz = {"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "Ae", "Ö": "Oe", "Ü": "Ue", "ß": "ss"}
    return "".join(ersatz.get(z, z) for z in seite).lower()


class Bild:
    def __init__(self, breite, hoehe):
        self.breite, self.hoehe = breite, hoehe
        self.zeichen = set()
        self.teile = []

    def __iadd__(self, teil):
        self.teile.append(teil)
        return self

    @staticmethod
    def textbreite(text, groesse, gewicht=400):
        glyphen = SCHRIFT["gewichte"][str(gewicht)]
        return sum(glyphen[z][0] for z in text) * groesse / SCHRIFT["upm"]

    def text(self, text, x, y, groesse, farbe, gewicht=400):
        glyphen = SCHRIFT["gewichte"][str(gewicht)]
        faktor = groesse / SCHRIFT["upm"]
        stuecke, vor = [], 0
        for z in text:
            breite, pfad = glyphen[z]
            if pfad:
                self.zeichen.add((gewicht, z))
                stuecke.append('<use href="#g%d-%d" x="%d"/>' % (gewicht, ord(z), vor))
            vor += breite
        return '<g transform="translate(%.1f %.1f) scale(%.5f %.5f)" fill="%s">%s</g>' % (
            x, y, faktor, -faktor, farbe, "".join(stuecke))

    def absatz(self, text, x, y, breite, groesse, farbe, zeilenhoehe, gewicht=400, hoechstens=3):
        zeilen, zeile = [], ""
        for wort in text.split(" "):
            probe = (zeile + " " + wort).strip()
            if zeile and self.textbreite(probe, groesse, gewicht) > breite:
                zeilen.append(zeile)
                zeile = wort
            else:
                zeile = probe
        zeilen.append(zeile)
        zeilen = zeilen[:hoechstens]
        return "".join(self.text(z, x, y + i * zeilenhoehe, groesse, farbe, gewicht) for i, z in enumerate(zeilen))

    def fertig(self, beschreibung):
        glyphen = "".join('<path id="g%d-%d" d="%s"/>' % (g, ord(z), SCHRIFT["gewichte"][str(g)][z][1])
                          for g, z in sorted(self.zeichen))
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
                'role="img" aria-label="%s">\n<title>%s</title>\n<defs>%s</defs>\n%s\n</svg>\n'
                % (self.breite, self.hoehe, self.breite, self.hoehe, beschreibung, beschreibung,
                   glyphen, "\n".join(self.teile)))


def kachel(x, y, groesse, farbe, name, ecke=None):
    """Das Symbol auf einer Fläche in seiner Farbe, mit 22 % Deckung wie ein Tag der App."""
    ecke = groesse * 0.3 if ecke is None else ecke
    s = groesse * 0.56 / 960
    rand = (groesse - groesse * 0.56) / 2
    return ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s" fill-opacity=".22" '
            'stroke="%s" stroke-opacity=".5"/>'
            '<path d="%s" fill="%s" transform="translate(%.2f %.2f) scale(%.5f)"/>'
            % (x + .5, y + .5, groesse - 1, groesse - 1, ecke, farbe, farbe,
               symbol(name), farbe, x + rand, y + rand + 960 * s, s))


def kopf(f, titel, satz, name, farbe):
    """Der Kopf jeder Seite: eine Notizkarte mit Symbol, Titel und einem Satz."""
    B, H = 900, 150
    bild = Bild(B, H)
    bild += '<rect width="%d" height="%d" rx="20" fill="%s"/>' % (B, H, f["hintergrund"])
    bild += '<rect x="12.5" y="12.5" width="%d" height="%d" rx="16" fill="%s" stroke="%s"/>' % (
        B - 25, H - 25, f["karte"], f["linie"])
    bild += kachel(36, 39, 72, lesbar(farbe, f["karte"]), name, 20)
    bild += bild.text(titel, 132, 72, 30, f["text"], 600)
    bild += bild.absatz(satz, 132, 104, B - 132 - 48, 16, f["nebentext"], 22, hoechstens=1)
    marke = "InNoteBox Wiki"
    bild += bild.text(marke, B - 36 - bild.textbreite(marke, 13, 500), 44, 13, f["primaer"], 500)
    return bild.fertig("%s. %s" % (titel, satz))


def karte(f, titel, satz, name, farbe):
    """Eine Karte zum Antippen auf der Startseite, wie eine Notiz im Raster."""
    B, H = 436, 96
    bild = Bild(B, H)
    bild += '<rect x=".5" y=".5" width="%d" height="%d" rx="16" fill="%s" stroke="%s"/>' % (
        B - 1, H - 1, f["karte"], f["linie"])
    bild += kachel(18, 22, 52, lesbar(farbe, f["karte"]), name, 15)
    bild += bild.text(titel, 86, 40, 17, f["text"], 600)
    bild += bild.absatz(satz, 86, 62, B - 86 - 20, 13.5, f["nebentext"], 18, hoechstens=2)
    return bild.fertig("%s: %s" % (titel, satz))


def startseite(f, logo):
    """Der große Kopf der Startseite: Logo, Name und der Fluss der App in drei Karten."""
    B, H = 900, 260
    bild = Bild(B, H)
    bild += '<rect width="%d" height="%d" rx="24" fill="%s"/>' % (B, H, f["hintergrund"])
    bild += '<clipPath id="logo"><rect x="40" y="40" width="88" height="88" rx="24"/></clipPath>'
    bild += '<image href="%s" x="40" y="40" width="88" height="88" clip-path="url(#logo)"/>' % logo
    bild += bild.text("InNoteBox", 152, 88, 40, f["text"], 600)
    bild += bild.text("Das Wiki zur App", 154, 118, 18, f["nebentext"])
    bild += bild.text("Notizen sind eine Arbeitsfläche, kein Archiv.", 40, 176, 20, f["text"], 500)
    bild += bild.text("Alles zum Installieren, jede Funktion erklärt und Hilfe, wenn etwas hakt.", 40, 206, 15, f["nebentext"])

    # Der Fluss: drei kleine Karten mit Pfeilen dazwischen
    stufen = [("Eingang", "inbox", "#039BE5"), ("Workspace", "edit_note", "#33B679"), ("Archiv", "folder", "#F6BF26")]
    x, y, w, h = 560, 34, 300, 50
    for i, (name, sym, farbe) in enumerate(stufen):
        oben = y + i * 64
        bild += '<rect x="%d.5" y="%d.5" width="%d" height="%d" rx="14" fill="%s" stroke="%s"/>' % (
            x, oben, w - 1, h - 1, f["karte"], f["linie"])
        bild += kachel(x + 10, oben + 9, 32, lesbar(farbe, f["karte"]), sym, 10)
        bild += bild.text(name, x + 54, oben + 31, 16, f["text"], 500)
        if i < 2:
            bild += '<path d="M%d %dv10m-5 -5l5 5 5-5" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>' % (
                x + 26, oben + h + 2, f["nebentext"])
    satz = ["Neues landet hier", "Woran du arbeitest", "Ruht, bleibt findbar"]
    for i, s in enumerate(satz):
        bild += bild.text(s, x + w - 16 - bild.textbreite(s, 12.5), y + i * 64 + 31, 12.5, f["nebentext"])
    return bild.fertig("InNoteBox, das Wiki zur App. Notizen sind eine Arbeitsfläche, kein Archiv.")


def zeichen_klein(name, farbe):
    """Ein kleines Symbol für die Seitenleiste, in beiden Themes gleich. Die Farbe muss
    deshalb auf Weiß und auf dem dunklen Grund von GitHub lesbar sein."""
    farbe = lesbar(lesbar(farbe, "#FFFFFF", 2.6), "#0D1117", 2.8)
    bild = Bild(20, 20)
    s = 20 / 960
    bild += '<path d="%s" fill="%s" transform="translate(0 20) scale(%.5f)"/>' % (symbol(name), farbe, s)
    return bild.fertig(name)


def schreiben(name, inhalt):
    with open(os.path.join(BILDER, name), "w", encoding="utf-8", newline="\n") as datei:
        datei.write(inhalt)


def main():
    os.makedirs(BILDER, exist_ok=True)
    with open(os.path.join(WERKZEUG, "logo-192.png"), "rb") as datei:
        logo = "data:image/png;base64," + base64.b64encode(datei.read()).decode("ascii")
    for f in (DUNKEL, HELL):
        schreiben("start-%s.svg" % f["name"], startseite(f, logo))
        for seite, titel, satz, sym, farbe in SEITEN:
            d = dateiname(seite)
            schreiben("kopf-%s-%s.svg" % (d, f["name"]), kopf(f, titel, satz, sym, farbe))
            schreiben("karte-%s-%s.svg" % (d, f["name"]), karte(f, titel, satz, sym, farbe))
    for seite, _, _, sym, farbe in SEITEN:
        schreiben("zeichen-%s.svg" % dateiname(seite), zeichen_klein(sym, farbe))
    schreiben("zeichen-home.svg", zeichen_klein("home", "#5DA2FF"))


if __name__ == "__main__":
    main()
