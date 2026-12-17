# Svenska översättningsminnen

Här finns engelska källtexter och svenska översättningar för fri programvara.
Använd minnena i [Ordverk](https://github.com/yeager/ordverk) för att hitta
tidigare översättningar och jämföra hur en term används i olika program.

## [Hitta ditt projekt i registret](projekt/README.md)

Varje projekt har ett samlat TMX-minne. Välj exempelvis
[Stellarium](sv-stellarium.tmx), [LMMS](projekt/sv-lmms.tmx),
[OpenCloud](projekt/sv-opencloud.tmx), [0 A.D.](projekt/sv-0ad.tmx)
eller [Home Assistant](projekt/sv-home-assistant.tmx).

- I projektroten ligger de 15 filer som Ordverk hämtar automatiskt.
  Övriga minnen ligger i [projekt/](projekt/). Där finns också en
  [filkarta för äldre filnamn](projekt/filkarta.tsv).
- I [po/](po/) finns de 4 352 granskade ordparen som separata PO-exporter,
  en per projekt. Välj TMX för hela minnet eller PO för enbart urvalet.
  [CSV och TBX](https://github.com/yeager/swedish-foss-terminology/tree/main/reviewed)
  finns i termbanken.
- Öppna importmenyn i Ordverk och välj filen som översättningsminne.
  Samma källtext kan behöva olika svenska översättningar beroende på
  sammanhang och pluralform.

## Sammanslagning efter version 1.1.36

De 596 TMX-filerna har samlats i **179 TMX-filer** och de 41 PO-filerna i
**31 PO-filer**. Stellariums 84 filer har blivit en med 54 361 unika
uppslag i Ordverk. Totalt 77 projektminnen har fått ytterligare poster från det gemensamma
[Transifex-minnet](sv-transifex-reviewed.tmx). Samlingsminnen och
projektminnen kan därför överlappa.

Identiska översättningsenheter i de sammanslagna filerna har rensats bort som dubbletter.
Olika översättningar och sammanhang finns kvar. Vid ID-krockar anger
`x-original-tuid` det tidigare ID:t. Äldre översättningar kan förekomma
bredvid senare rättelser. Kontrollera källan när flera alternativ finns.

Lägg framtida rättelser och tillägg i projektets befintliga fil.
[De ursprungliga filerna](https://github.com/yeager/swedish-tm/tree/4f686f9eab357fbd4494b9c284218e2638cc4f57)
finns kvar i historiken.

## [Utgåva 1.1.36](https://github.com/yeager/swedish-tm/releases/tag/v1.1.36) · 17 december 2026

- De 41 samlingarna från 16–17 december innehåller 4 352 granskade ordpar.
  Av dessa tillkom 3 013 i 25 samlingar den 17 december.
- Ytterligare 977 översättningar i nio äldre minnen uppdaterades mot
  [granskade översättningar](https://github.com/yeager/translations).
- Vid prov med Ordverk 0.7 lästes 1 322 832 poster ur 588 TMX-filer.
  Siffran inkluderar överlappningar mellan filer och historiska versioner.
  Åtta tomma TMX-filer saknade översättningsenheter.

Efter utgåvan har [minnet för 0 A.D.](projekt/sv-0ad.tmx)
uppdaterats till och med rad 3 300 i granskningsunderlaget.
Vid [den uppdateringen](https://github.com/yeager/swedish-tm/commit/3056318e0d9867e12368d9a64f61ed476329dec8)
läste Ordverk in 3 291 poster ur filen.

## Installation av version 1.1.36

Med [Debianförrådet](https://github.com/yeager/debian-repo) aktiverat kör du
`sudo apt install swedish-tm`. På Fedora 44 använder du
[RPM-förrådet](https://github.com/yeager/rpm-repo) och `sudo dnf install swedish-tm`.
Paketen innehåller den äldre filindelningen i `/usr/share/swedish-tm/`.
Hämta de sammanslagna filerna från [projektregistret](projekt/README.md).
