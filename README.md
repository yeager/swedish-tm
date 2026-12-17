# Svenska översättningsminnen

Här finns engelska källtexter och svenska översättningar för fri programvara.
Använd minnena i [Ordverk](https://github.com/yeager/ordverk) för att hitta
tidigare översättningar och jämföra hur en term används i olika program.

## Välj fil

| Behov | Fil eller samling |
| --- | --- |
| Översättningar från ett visst projekt | [GNOME](sv-gnome.tmx), [KDE](sv-kde.tmx) eller [0 A.D.](sv-transifex-0ad-review.tmx) |
| Granskade enordsöversättningar | [16 december](GRANSKNING-20261216.md) och [17 december](GRANSKNING-20261217.md) |
| Termer i CSV eller TBX | [Projektordlistor med källbelägg](https://github.com/yeager/swedish-foss-terminology/tree/main/reviewed) |

Öppna importmenyn i Ordverk och välj filen som översättningsminne.
När både PO och TMX finns räcker det att importera ett av formaten.
Behåll sammanhanget vid uppslag. Samma källtext kan behöva olika svenska
översättningar beroende på funktion och pluralform.

## [Utgåva 1.1.36](https://github.com/yeager/swedish-tm/releases/tag/v1.1.36) · 17 december 2026

- De 41 samlingarna från 16–17 december innehåller 4 352 granskade ordpar.
  Av dessa tillkom 3 013 i 25 samlingar den 17 december.
- Ytterligare 977 översättningar i nio äldre minnen uppdaterades mot
  [granskade översättningar](https://github.com/yeager/translations).
- Vid prov med Ordverk 0.7 lästes 1 322 832 poster ur 588 TMX-filer.
  Siffran inkluderar överlappningar mellan filer och historiska versioner.
  Åtta tomma TMX-filer saknade översättningsenheter.

Efter utgåvan har [minnet för 0 A.D.](sv-transifex-0ad-review.tmx)
uppdaterats till och med rad 3 300 i granskningsunderlaget.
Vid [den uppdateringen](https://github.com/yeager/swedish-tm/commit/3056318e0d9867e12368d9a64f61ed476329dec8)
läste Ordverk in 3 291 poster ur filen.

## Installation

Med [Debianförrådet](https://github.com/yeager/debian-repo) aktiverat kör du
`sudo apt install swedish-tm`. På Fedora 44 använder du
[RPM-förrådet](https://github.com/yeager/rpm-repo) och `sudo dnf install swedish-tm`.
Filerna hamnar i `/usr/share/swedish-tm/`. Du kan också hämta en enskild
TMX-fil direkt från projektet.
