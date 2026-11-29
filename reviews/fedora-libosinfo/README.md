# Svensk översättning av libosinfo

Kontrollerad mot Weblate API den 29 november 2026; den aktuella `libosinfo`-PO-filen hämtades och jämfördes byte för byte med den tidigare API-verifierade filen. Källfilerna hämtades från respektive upstream-`main`-gren. Inget skickades till upstream-Git.

| Komponent | Katalogstatus i Weblate | Lokal PO | Faktiskt översatta texter | Kvar |
|---|---|---:|---:|---:|
| [libosinfo](https://translate.fedoraproject.org/projects/libosinfo/libosinfo/sv/) | 100 %; aktuell API-fil verifierad 29 november | 171/171 | 168 ändrade, 3 etablerade etiketter oförändrade | 0 oöversatta; 2 dokumenterade återanvändningskontroller |
| [osinfo-db](https://translate.fedoraproject.org/projects/libosinfo/osinfo-db/sv/) | Svensk katalog saknas; API svarar 404 | 1 359/1 359 lokalt | 109 namn/etiketter översatta; 1 250 produkt-, utgåve- och tekniknamn bevarade | 0 lokalt; publicering blockerad av licensavtal |
| [osinfo-db-tools](https://translate.fedoraproject.org/projects/libosinfo/osinfo-db-tools/sv/) | Svensk katalog saknas; API svarar 404 | 43/43 lokalt | 43 översatta | 0 lokalt; publicering blockerad av licensavtal |
| [libosinfo Glossary](https://translate.fedoraproject.org/projects/libosinfo/glossary/sv/) | Inskickad via API; 100 % | 1/1 | 1 term kompletterad: `directory` → `katalog` | 0 |

## Upstream-status

Direkt API-kontroll den 29 november 2026 visar att `libosinfo` fortfarande är 171/171 (100 %), utan fuzzy eller oöversatta strängar. Weblate anger två fallerande kontroller; de gäller de dokumenterade och korrekta återanvändningarna av `Kodnamn`. Den nedladdade katalogen är byte-identisk med den tidigare API-verifierade filen (SHA-256 `a6bb8787dd0e4d195f43e399c054ca2e898d89148ab3c6d8ded051f7ade16e56`), så inga nya översättningar behövde skickas in. Den aktuella revisionshashen är `61ada5050cab9f134a873362f7028b6ca720651e`.

Direkt API-kontroll ger 404 för svenska kataloger i `osinfo-db` och `osinfo-db-tools`; tidigare försök att skapa dem avvisades eftersom bidragsavtalet måste godkännas. De kompletta lokala PO-filerna finns kvar, men de två komponenterna kan inte skickas upp via API innan avtalet hanterats i Weblate.

Den 29 november 2026 kompletterades glossary-komponenten via Weblate API. Den enda termen `directory` är nu `katalog`; uppladdningen svarade HTTP 200 och efterkontrollen visar 1/1, 100 %, 0 fuzzy och 0 kontroller. `libosinfo` är fortfarande 171/171.

`libosinfo` hade 0/171 översatta strängar när arbetet började. API-uppladdningen accepterade alla 171 poster. Efterkontrollen visar 171/171 översatta, 0 fuzzy och 2 fallerande kontroller. Weblates gränssnitt visar att de två kontrollerna gäller att `Codename` och `Code name` båda korrekt översätts med `Kodnamn`; samma svenska term behövs i båda sammanhangen. De är dokumenterade som giltiga återanvändningar, inte som olika översättningsfel.

Weblate avvisade skapandet av svensk katalog för `osinfo-db-tools` med HTTP 403: `Contributing to this translation requires agreeing to its contributor license agreement.` Samma begränsning gäller `osinfo-db`, som också saknar svensk katalog. Avtalet har inte accepterats åt användaren. De fullständiga lokala PO-filerna är klara för uppladdning när avtalet har hanterats i Weblate.

## Källor och omfattning

| Komponent | POT från | Upstream commit | POT-poster |
|---|---|---|---:|
| libosinfo | `libosinfo/libosinfo`, `main` | `08f0772b7da207acc6015eec2d873c6ada3c2f8e` | 171 |
| osinfo-db | `libosinfo/osinfo-db`, `main` | `12ea1923a73383595af76904e4ae864d3e4d8ba4` | 1 359 |
| osinfo-db-tools | `libosinfo/osinfo-db-tools`, `main` | `9d9c257ecf9064fe2fc028a61e848dd19800f5da` | 43 |

Käll-POT:erna, ursprunglig tom `libosinfo`-PO, granskade PO-filer, den aktuella API-nedladdningen `libosinfo.api-current.po` och unified diffar finns i den här katalogen. `osinfo-db` innehåller till stor del namn på distributioner, operativsystem, maskinvaruenheter och officiella avbildningsvarianter. De 1 250 poster som är identiska med källan är avsiktligt bevarade produktnamn och tekniska namn, inte bortglömda översättningar.

## Validering

- `msgfmt --check --check-format`: godkänd för alla tre kataloger.
- `l10n-lint --language sv --reference <senaste POT>`: 0 fel i alla tre kataloger. `libosinfo` och `osinfo-db-tools` saknar varningar. `osinfo-db` har två dokumenterade undantag: `Windows Server 2012 R2 for HyperV` är ett oförändrat produktnamn, och bindestrecket i `QEMU 1.1.1-1` är del av versionsnumret, inte ett intervall.
- Egen kontroll av källnycklar, tomma mål, fuzzy-status, C-formatplatshållare och radbrytningar: inga avvikelser.
- `hunspell -d sv_SE -l`: genomfört. Undantag för namn, flaggor och korrekta facktermer finns i [hunspell-exceptions.md](hunspell-exceptions.md).
- Terminologin dokumenteras i [terminologi.md](terminologi.md).

## Swedish TM

De granskade paren har lagts till i Fedora-kompendiet `sv-fedora.po` och exporterats till `sv-fedora.tmx`. Importen lade till 311 poster (varav 1 kontextbunden variant för `Vendor`), rättade 3 felaktiga RNG-översättningar och uppdaterade 4 poster efter den slutliga radgranskningen. Fedora-kompendiet innehåller nu 14 881 poster. Projektbundna översättningar används när en befintlig generell TM-post har en annan betydelse.
