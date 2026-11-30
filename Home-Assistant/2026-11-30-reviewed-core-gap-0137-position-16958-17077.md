# Home Assistant Core, batch 137: position 16958–17077

## Omfattning och kontroll

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 104 direkta källmatchningar, 13 aliasreferenser och 3 historiska poster utan aktiv källväg (alla tre redan rapporterade). Alla 13 referenser matchar sina ägare. 15 ändringar sparades och API-lästes tillbaka. Tomma 0, pluralposter 0 och platshållarmismatch 0. `svlang skrivregler` och anglicismkontroll utan fynd; naturlighetsbedömning 9,0/10. Hunspell-SV: 20 tester och 323 deltester passerade, inga nya ord behövdes.

## Ändringar sparade i Lokalise

### `component::ambient_station::entity::sensor::last_rain::name`
- Engelska: Last rain
- Före: Senaste regnet
- Efter: Tidpunkt för senaste regn
- Kommentar: Källan är en tidsstämpelssensor och konverteras till datetime; Senaste regnet låter som nederbördsmängd.

### `component::ambient_station::entity::sensor::pm25_indoor::name`
- Engelska: PM2.5 indoor
- Före: PM2,5 inomhus
- Efter: PM2,5-halt inomhus
- Kommentar: Sensorn är en PM2.5-partikelkoncentrationssensor; anger halt och plats tydligare.

### `component::ambient_station::entity::sensor::pm25_indoor_24h_average::name`
- Engelska: PM2.5 indoor 24 hour average
- Före: PM2,5 inomhus 24-timmarsmedelvärde
- Efter: PM2,5-halt inomhus, medelvärde för 24 timmar
- Kommentar: Återger föroreningshalt och medelvärdesperiod med tydlig svensk ordföljd.

### `component::ambient_station::entity::sensor::pm25_indoor_aqi::name`
- Engelska: PM2.5 indoor AQI
- Före: PM2,5 inomhus AQI
- Efter: Inomhusluftens AQI för PM2,5
- Kommentar: Rättar ordföljden och knyter luftkvalitetsindexet till PM2,5.

### `component::ambient_station::entity::sensor::pm25_indoor_aqi_24h_average::name`
- Engelska: PM2.5 indoor AQI
- Före: PM2,5 inomhus AQI
- Efter: Inomhusluftens AQI för PM2,5, 24-timmarsmedelvärde
- Kommentar: Kompletterar den duplicerade källtexten med medelvärdesperiod utifrån nyckeln pm25_indoor_aqi_24h_average.

### `component::schlage::entity::switch::beeper::name`
- Engelska: Keypress beep
- Före: Pip för knapptryckning
- Efter: Ljudsignal vid knapptryckning
- Kommentar: Kortare och idiomatisk etikett för låsets ljudsignal vid knapptryck.

### `component::schlage::entity::switch::lock_and_leave::name`
- Engelska: 1-touch locking
- Före: 1-touch-låsning
- Efter: Låsning med ett tryck
- Kommentar: Ersätter engelska 1-touch-konstruktionen med naturlig svensk formulering.

### `component::roborock::entity::switch::off_peak_switch::name`
- Engelska: Off-peak charging
- Före: Laddning under lågtrafik
- Efter: Laddning under lågpristid
- Kommentar: Avser elprisets lågpristid, inte låg trafikvolym.

### `component::keymitt_ble::entity::switch::push::name`
- Engelska: Push
- Före: Tryck
- Efter: Tryckmekanism
- Kommentar: Keymitt BLE-enheten har en switch som fysiskt trycker på en knapp; Tryck är för vagt som entitetsnamn.

### `component::enphase_envoy::entity::switch::grid_enabled::name`
- Engelska: Grid enabled
- Före: Elnät aktiverat
- Efter: Elnät anslutet
- Kommentar: Switch styr om Enphase-systemet ska gå on-grid; detta beskriver tillståndet tydligare än Elnät aktiverat.

### `component::enphase_envoy::entity::sensor::reserve_energy::name`
- Engelska: Reserve battery energy
- Före: Reservbatteri energi
- Efter: Reserverad batterienergi
- Kommentar: Rättar särskrivningen och anger energireserven.

### `component::goodwe::entity::number::battery_discharge_depth::name`
- Engelska: Depth of discharge (on-grid)
- Före: Urladdningsdjup (på nätet)
- Efter: Urladdningsdjup (ansluten till elnätet)
- Kommentar: On-grid är nätanslutet driftläge, inte ”på nätet” i allmänhet.

### `component::doorbird::entity::camera::live::name`
- Engelska: Live
- Före: Live
- Efter: Direktsändning
- Kommentar: Källan är en kamerafeed med aktiv ström; det finns en tydlig svensk motsvarighet.

### `component::hunterdouglas_powerview::entity::cover::bottom::name`
- Engelska: Bottom
- Före: Botten
- Efter: Underdel
- Kommentar: Cover-entiteten avser den nedre delen av en tvådelad gardin/solavskärmning, inte en bottenyta.

### `component::hunterdouglas_powerview::entity::cover::top::name`
- Engelska: Top
- Före: Topp
- Efter: Överdel
- Kommentar: Cover-entiteten avser den övre delen av en tvådelad gardin/solavskärmning, inte en topposition.

## Källuppföljning

Källan `component::ambient_station::entity::sensor::pm25_indoor_aqi_24h_average::name` upprepar felaktigt engelska ”PM2.5 indoor AQI” och saknar ”24 hour average” trots att sensorn och nyckeln anger 24-timmars-AQI. Svenskan har disambiguerats; upstream-källtexten bör felrapporteras. De tre källraderna utan aktiv väg finns i `*-source-absent.json` och var redan dokumenterade.

## TM och nästa steg

Kanonisk TMX validerad: 56 665 poster (117 poster från denna batch). SHA-256: `6c8217665f289f5e74411966fcac37c0bad31f8c59a33a6b290222aa2e0f9450`. Nästa position: **17078**. Granskningen fortsätter.
