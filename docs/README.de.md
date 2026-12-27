<p align="center">
  <img src="logo.png" width="96" alt="Better Redragon logo">
</p>

<h1 align="center">Better Redragon King Pro 4K</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <b>Deutsch</b> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.it.md">Italiano</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.zh-Hans.md">简体中文</a>
</p>

<p align="center">
  Eine kleine Open-Source-App für Windows, die die offizielle Redragon-Software für die <b>Redragon K1ng M916 Pro 4K</b> ersetzt.<br>
  Sie sitzt im Infobereich, zeigt den Akkustand auf einen Blick und öffnet ein schnelles, natives Bedienfeld. Kein Ballast, keine Telemetrie, keine Dienste, keine Adminrechte.
</p>

<p align="center">
  <a href="https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct"><img src="https://get.microsoft.com/images/de%20dark.svg" width="200" alt="Bei Microsoft herunterladen"></a>
</p>

<p align="center">
  <a href="../../../releases/latest">oder die exe aus dem neuesten Release herunterladen</a>
</p>

<p align="center">
  <img src="screenshots/i18n/de/overview.png" width="820" alt="Better Redragon">
</p>

## Warum

Der offizielle Redragon-Treiber ist schwer, langsam und bremst den PC spürbar aus, solange er läuft. Die Maus speichert jede Einstellung im **eigenen Speicher**, ein Treiber muss also nur ab und zu mit ihr sprechen. Genau das macht Better Redragon:

| | Redragon-Software | Better Redragon |
|---|---|---|
| Download | Installer mit über 100 MB | **eine exe mit ca. 450 KB** |
| Benötigte Laufzeit | mitgeliefert | keine (.NET Framework 4.8 ist in Windows 10/11 enthalten) |
| Hintergrunddienste | ja | **keine**, ein Prozess im Infobereich |
| Adminrechte | ja | **nein** |
| CPU im Leerlauf | spürbar | ca. 0 % (ein HID-Lesevorgang pro Minute) |
| Telemetrie / Netzwerk | ? | **keine Telemetrie**; die GitHub-Version sucht nur auf github.com nach Updates (abschaltbar) |

## Funktionen

- **Akkuanzeige im Infobereich.** Der Akkustand wird live ins Symbol gezeichnet (Symbol oder Zahl), mit Blitz beim Laden und Anzeige im Ruhezustand. Ein Klick öffnet ein kleines Fenster, ein Doppelklick die ganze App.
- **Startet mit Windows**, still im Infobereich. Schließen (✕) lässt sie weiterlaufen; *Beenden* findest du im Menü des Symbols.
- **Benachrichtigungen bei niedrigem und vollem Akku** (Schwelle einstellbar).
- **Kabel *und* 2,4 GHz.** Erkennt das USB-C-Kabel (`0x3554:0xF54D`) und den 4K-Empfänger (`0x3554:0xF54F`), folgt dem An- und Abstecken und bevorzugt das Kabel, wenn beides verbunden ist.
- **Leistung:** bis zu 8 DPI-Stufen (50–26.000 DPI in 50er-Schritten), aktive Stufe, Abfragerate (125 Hz bis 1 kHz per Kabel, bis 4 kHz mit dem Empfänger) und Lift-off-Distanz (niedrig/mittel/hoch).
- **Tasten:** alle sechs Tasten (links, rechts, Mausrad, zwei Seitentasten, DPI-Taste) neu belegen: Klicks, zurück/vor, DPI-Wechsel/+/− oder deaktivieren.
- **Erweitert:** Klick-Entprellung (0–15 ms), Motion Sync, Winkelkorrektur, Ripple Control, Hochleistungsmodus und Ruhezustand-Timer.
- **Geprüftes Schreiben.** Jede Änderung wird aus dem Flash der Maus zurückgelesen und gemeldet, falls sie nicht übernommen wurde.
- **Merkt sich den letzten Akkustand**, damit das Symbol auch nützlich bleibt, während die Maus schläft.
- **10 Sprachen.** Folgt der Anzeigesprache von Windows; eine andere wählst du oben im Fenster.
- **Windows-11-Fluent-Design, hell und dunkel.** Folgt standardmäßig dem Windows-Modus; der Schalter oben im Fenster wechselt zwischen Hell und Dunkel.

| Leistung | Einstellungen |
|---|---|
| <img src="screenshots/i18n/de/performance.png" alt="Leistung"> | <img src="screenshots/i18n/de/settings.png" alt="Einstellungen"> |

## Unterstützen

Better Redragon ist kostenlos und Open Source. Wenn es dir geholfen hat, kannst du [**mit PayPal spenden**](https://www.paypal.com/donate/?hosted_button_id=7V8NP5HAPYMB6). In der App gibt es dafür auch einen *Spenden*-Knopf oben im Fenster und im Menü des Symbols.

## Installation

**Aus dem Microsoft Store (empfohlen).** [Bei Microsoft herunterladen](https://apps.microsoft.com/detail/9PJXPV4TKCRQ?mode=direct). Die Store-Version ist von Microsoft signiert, daher blockieren Smart App Control und SmartScreen sie nicht, und sie aktualisiert sich selbst.

**Oder von GitHub:**

1. **`BetterRedragonKing4KPro.exe`** aus dem [neuesten Release](../../../releases/latest) herunterladen.
2. Ausführen. Beim ersten Start installiert sie sich **nur für dein Konto** nach `%LOCALAPPDATA%\Programs\BetterRedragonKing4KPro`, legt eine Verknüpfung im Startmenü und einen Eintrag unter *Apps & Features* an und aktiviert *Mit Windows starten*.
3. Die Redragon-Software deinstallieren (oder zumindest ihren Autostart abschalten), damit nicht zwei Apps gleichzeitig mit der Maus sprechen.

**Aktualisieren:** passiert automatisch. Einmal am Tag sucht die App auf GitHub nach einer neuen Version, prüft deren SHA-256 und installiert sie, sobald das Fenster geschlossen ist. Abschalten lässt sich das unter *Einstellungen → Automatisch aktualisieren*. Version 1.5.2 und älter: die neue exe einmal selbst herunterladen und ausführen.
**Deinstallieren:** *Einstellungen → Apps → Installierte Apps → Better Redragon King Pro 4K → Deinstallieren*. Die Maus behält alle Einstellungen.

> Windows SmartScreen kann beim ersten Start der unsignierten exe warnen („Weitere Informationen → Trotzdem ausführen“).
> Die exe wird von GitHub Actions aus diesem Repository gebaut, und jedes Release enthält eine SHA-256-Prüfsumme.

## Übersetzungen

Jede Sprache ist eine einfache Textdatei in [`src/BetterRedragonKing4KPro/Lang`](../src/BetterRedragonKing4KPro/Lang), eine Zeile `Schlüssel = Text`, eingebaut in die exe. Um eine Übersetzung zu verbessern, bearbeite diese Datei und öffne einen Pull Request.

Technische Details (Protokoll, Projektaufbau, Build) stehen im [englischen README](../README.md#how-it-works).

## Hinweis

Community-Projekt, **nicht mit Redragon verbunden oder von Redragon unterstützt**. „Redragon“ und „K1ng M916“ sind Marken ihrer Inhaber; das Produktbild dient nur zur Kennzeichnung des unterstützten Geräts. Nutzung auf eigene Gefahr: Die App schreibt nur die dokumentierten Einstellungen und prüft jeden Schreibvorgang, aber du schreibst in den Flash-Speicher deiner Maus.

MIT-Lizenz.
