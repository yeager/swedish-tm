# Granskade svenska ord den 16 december 2026

> Filnamnen nedan gäller den ursprungliga granskningen. Hitta de sammanslagna filerna i [projektregistret](projekt/README.md) eller [filkartan](projekt/filkarta.tsv).

**Uppdatering den 17 december**
Efter 18 ersatta översättningar återstår 1 339 ordpar i dessa filer, varav 251 i Veyon och 82 i OctoPrint. [Se det nya urvalet](GRANSKNING-20261217.md). Antalen nedan avser ursprungsutgåvan.

Samlingen innehöll 1 357 engelska källtexter med svenska enordsöversättningar i 16 projekt. Engelskan används för uppslag. Projektnamn och gransknings-ID hör till metadata.

Underlaget är [yeager/translations vid 6f7137701](https://github.com/yeager/translations/tree/6f7137701a8dee3f067daa135d273346d094cea0/Transifex). 712 par har statusen `manually-reviewed` i TMX. För de övriga 645 stämmer den svenska texten i granskningsbeslutet med den efterföljande avläsningen. Kontrollsumman avser källfilen vid den angivna revisionen. Vid upprepningar sparas ett belägg per ordpar och projekt. Inga automatiska konsensusvärden har tilldelats.

| Tidigare filnamn utan ändelse | Ordpar |
| --- | ---: |
| `sv-transifex-deepin-album-ord-20261216` | 3 |
| `sv-transifex-deepin-editor-ord-20261216` | 13 |
| `sv-transifex-deepin-log-viewer-ord-20261216` | 4 |
| `sv-transifex-deepin-screen-recorder-ord-20261216` | 18 |
| `sv-transifex-eopkg-review` | 19 |
| `sv-transifex-handbrake-111-ord-20261216` | 14 |
| `sv-transifex-handbrake-120-ord-20261216` | 39 |
| `sv-transifex-mc-review` | 2 |
| `sv-transifex-musescore-ord-20261216` | 258 |
| `sv-transifex-nextcloud-android-news-ord-20261216` | 39 |
| `sv-transifex-octoprint-ord-20261216` | 83 |
| `sv-transifex-owncloud-android-ord-20261216` | 95 |
| `sv-transifex-owncloud-ios-ord-20261216` | 250 |
| `sv-transifex-qbittorrent-review` | 208 |
| `sv-transifex-qgis-ord-20261216` | 44 |
| `sv-transifex-veyon-ord-20261216` | 268 |

Tre tidigare tomma granskningsminnen har fått belagda ordpar för eopkg, Midnight Commander och qBittorrent. Åtta tomma granskningsfiler utan lämpliga verifierade ordpar har lämnats oförändrade.

I Stellariums samlade granskning har sluttaggen för TMX återställts. I det gemensamma Transifex-minnet har sluttaggen för innehållsdelen flyttats efter de sista 300 posterna. Befintliga segmenttexter är oförändrade.


## Granskning av befintliga minnen

I Weblate-minnet har 13 456 svenska segment med felaktigt avkodade tecken reparerats. Av de reparerade segmenten har ett också fått en separat sakrättning. Ytterligare 109 segment har rättats lokalt, bland annat för ordfel, trasiga platshållare och felaktiga sluttaggar i översatt text. Egenskapen `x-local-review` skiljer rättningen från en äldre avläsning hos översättningstjänsten. Rättningarna har inte skickats till tjänsten.

[Språkrådets regel för tre lika konsonanter](https://frageladan.isof.se/faqs/31080) tillämpas vid ordledsgränser. Till exempel skrivs källistan med två l. Koder, taggar, datumformat och namn granskas separat.

Samtliga 645 par från JSON har även kontrollerats mot respektive projekts `current-rows.json` vid samma revision. Fem äldre MuseScore-beslut utgick eftersom de hade ersatts. Återläsning visar att en text sparats. Det innebär inte att texten fått formell granskningsstatus i Transifex.
