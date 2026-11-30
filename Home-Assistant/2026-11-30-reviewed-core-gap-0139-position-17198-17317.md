# Home Assistant Core, batch 139: position 17198–17317

## Omfattning och kontroll

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 102 direkta källmatchningar, 5 referensalias och 13 tidigare rapporterade rader utan aktiv källväg. Alla fem referenser matchar sina ägare. 47 ändringar sparades och API-lästes tillbaka. Tomma 0, pluralposter 0, platshållarmismatch 0. `svlang` skrivregler och anglicismkontroll utan fynd; naturlighetskontrollen gav 7,8/10 på en lista av korta etiketter och varnade för sammanfogad lång mening (falskt positivt). Hunspell-regressionssvit 20/323 passerade; inga nya ord krävdes.

## Ändringar sparade i Lokalise

### `component::nexia::entity::sensor::current_compressor_speed::name`
- Engelska: Current compressor speed
- Före: Nuvarande kompressorhastighet
- Efter: Aktuell kompressorhastighet
- Kommentar: Current anger det nuvarande sensorvärdet, inte en ”nuvarande” egenskap.

### `component::powerwall::entity::sensor::backup_reserve::name`
- Engelska: Backup reserve
- Före: Reserv för reservkraft
- Efter: Reservnivå för reservkraft
- Kommentar: Sensorn visar Powerwalls procentuella batterireserv som används vid nätavbrott; Reservnivå för reservkraft är tydligare och mer idiomatiskt.

### `component::powerwall::entity::sensor::busway_instant_current::name`
- Engelska: Busway current
- Före: Busway ström
- Efter: Buswayens ström
- Kommentar: Korrigerar engelskpåverkad sammansättning och särskrivning; Busway är en specifik mätpunkt/ledningsskena, teknisk identifierare behålls tills bättre svensk term finns.

### `component::powerwall::entity::sensor::busway_instant_frequency::name`
- Engelska: Busway frequency
- Före: Busway frekvens
- Efter: Buswayens frekvens
- Kommentar: Korrigerar engelskpåverkad sammansättning och särskrivning; Busway är en specifik mätpunkt/ledningsskena, teknisk identifierare behålls tills bättre svensk term finns.

### `component::powerwall::entity::sensor::busway_instant_power::name`
- Engelska: Busway power
- Före: Busway effekt
- Efter: Buswayens effekt
- Kommentar: Korrigerar engelskpåverkad sammansättning och särskrivning; Busway är en specifik mätpunkt/ledningsskena, teknisk identifierare behålls tills bättre svensk term finns.

### `component::powerwall::entity::sensor::busway_instant_voltage::name`
- Engelska: Busway voltage
- Före: Busway spänning
- Efter: Buswayens spänning
- Kommentar: Korrigerar engelskpåverkad sammansättning och särskrivning; Busway är en specifik mätpunkt/ledningsskena, teknisk identifierare behålls tills bättre svensk term finns.

### `component::powerwall::entity::sensor::generator_instant_current::name`
- Engelska: Generator current
- Före: Generator ström
- Efter: Generatorström
- Kommentar: Rättar särskrivning av mätpunktens ström.

### `component::powerwall::entity::sensor::generator_instant_power::name`
- Engelska: Generator power
- Före: Generator effekt
- Efter: Generatoreffekt
- Kommentar: Rättar särskrivning av mätpunktens effekt.

### `component::powerwall::entity::sensor::generator_instant_voltage::name`
- Engelska: Generator voltage
- Före: Generator spänning
- Efter: Generatorspänning
- Kommentar: Rättar särskrivning av mätpunktens spänning.

### `component::powerwall::entity::sensor::load_export::name`
- Engelska: Load export
- Före: Last export
- Efter: Lastens export
- Kommentar: Load avser elanläggningens elektriska belastning, inte last som gods; rättar felöversättningen.

### `component::powerwall::entity::sensor::load_import::name`
- Engelska: Load import
- Före: Last import
- Efter: Lastens import
- Kommentar: Load avser elanläggningens elektriska belastning, inte last som gods; rättar felöversättningen.

### `component::powerwall::entity::sensor::load_instant_current::name`
- Engelska: Load current
- Före: Last ström
- Efter: Belastningsström
- Kommentar: Load avser elanläggningens elektriska belastning, inte last som gods; rättar felöversättningen.

### `component::powerwall::entity::sensor::load_instant_frequency::name`
- Engelska: Load frequency
- Före: Lastfrekvens
- Efter: Belastningsfrekvens
- Kommentar: Load avser elanläggningens elektriska belastning, inte last som gods; rättar felöversättningen.

### `component::powerwall::entity::sensor::load_instant_power::name`
- Engelska: Load power
- Före: Last effekt
- Efter: Belastningseffekt
- Kommentar: Load avser elanläggningens elektriska belastning, inte last som gods; rättar felöversättningen.

### `component::powerwall::entity::sensor::load_instant_voltage::name`
- Engelska: Load voltage
- Före: Last spänning
- Efter: Belastningsspänning
- Kommentar: Load avser elanläggningens elektriska belastning, inte last som gods; rättar felöversättningen.

### `component::powerwall::entity::sensor::site_export::name`
- Engelska: Site export
- Före: Plats export
- Efter: Anläggningens export
- Kommentar: Site avser Powerwall-anläggningen, inte en geografisk plats; rättar direktöversättningen.

### `component::powerwall::entity::sensor::site_import::name`
- Engelska: Site import
- Före: Plats import
- Efter: Anläggningens import
- Kommentar: Site avser Powerwall-anläggningen, inte en geografisk plats; rättar direktöversättningen.

### `component::powerwall::entity::sensor::site_instant_current::name`
- Engelska: Site current
- Före: Plats ström
- Efter: Anläggningsström
- Kommentar: Site avser Powerwall-anläggningen, inte en geografisk plats; rättar direktöversättningen.

### `component::powerwall::entity::sensor::site_instant_power::name`
- Engelska: Site power
- Före: Plats effekt
- Efter: Anläggningseffekt
- Kommentar: Site avser Powerwall-anläggningen, inte en geografisk plats; rättar direktöversättningen.

### `component::powerwall::entity::sensor::site_instant_voltage::name`
- Engelska: Site voltage
- Före: Plats spänning
- Efter: Anläggningsspänning
- Kommentar: Site avser Powerwall-anläggningen, inte en geografisk plats; rättar direktöversättningen.

### `component::powerwall::entity::sensor::solar_export::name`
- Engelska: Solar export
- Före: Solel export
- Efter: Solelsexport
- Kommentar: Rättar särskrivning och gör energiflödesriktningen tydlig.

### `component::powerwall::entity::sensor::solar_import::name`
- Engelska: Solar import
- Före: Solel import
- Efter: Solelsimport
- Kommentar: Rättar särskrivning och gör energiflödesriktningen tydlig.

### `component::powerwall::entity::sensor::solar_instant_frequency::name`
- Engelska: Solar frequency
- Före: Solel frekvens
- Efter: Solcellsfrekvens
- Kommentar: Rättar särskrivning av elektrisk mätpunkt.

### `component::powerwall::entity::switch::off_grid_operation::name`
- Engelska: Off-grid operation
- Före: Off grid-drift
- Efter: Drift utanför elnätet
- Kommentar: Etablerad svensk fras för off-grid-drift.

### `component::ovo_energy::entity::sensor::last_electricity_end_time::name`
- Engelska: Last electricity end time
- Före: Senaste el sluttid
- Efter: Sluttid för senaste elförbrukningsperioden
- Kommentar: Sensorn är en tidsstämpel för slutet av senaste elförbrukningsintervallet, inte bara en sluttid för ”el”.

### `component::ovo_energy::entity::sensor::last_electricity_start_time::name`
- Engelska: Last electricity start time
- Före: Senaste el starttid
- Efter: Starttid för senaste elförbrukningsperioden
- Kommentar: Sensorn är en tidsstämpel för början av senaste elförbrukningsintervallet.

### `component::ovo_energy::entity::sensor::last_gas_cost::name`
- Engelska: Last gas cost
- Före: Senaste kostnad för gas
- Efter: Senaste gaskostnad
- Kommentar: Rättar onaturlig ordföljd.

### `component::ovo_energy::entity::sensor::last_gas_end_time::name`
- Engelska: Last gas end time
- Före: Senaste gas sluttid
- Efter: Sluttid för senaste gasförbrukningsperioden
- Kommentar: Sensorn är en tidsstämpel för slutet av senaste gasförbrukningsintervallet.

### `component::ovo_energy::entity::sensor::last_gas_reading::name`
- Engelska: Last gas reading
- Före: Senaste gasavläsning
- Efter: Senaste gasförbrukning
- Kommentar: Källan är energimängd i kWh, inte avläsning som handling.

### `component::ovo_energy::entity::sensor::last_gas_start_time::name`
- Engelska: Last gas start time
- Före: Senaste gas starttid
- Efter: Starttid för senaste gasförbrukningsperioden
- Kommentar: Sensorn är en tidsstämpel för början av senaste gasförbrukningsintervallet.

### `component::reolink::entity::button::guard_go_to::name`
- Engelska: Guard go to
- Före: Återgå till skyddspunkt
- Efter: Gå till bevakningsposition
- Kommentar: Reolink Guard go to flyttar PTZ-kameran till bevakningspositionen, inte återgår generellt till skyddspunkt.

### `component::reolink::entity::button::guard_set::name`
- Engelska: Guard set current position
- Före: Återställ skyddspunkt
- Efter: Ställ in aktuell position som bevakningsposition
- Kommentar: Källkoden skickar GuardEnum.set; knappen lagrar aktuell PTZ-position i stället för att återställa en punkt.

### `component::reolink::entity::button::ptz_calibrate::name`
- Engelska: PTZ calibrate
- Före: PTZ kalibrera
- Efter: Kalibrera PTZ
- Kommentar: Naturlig svensk imperativfras, rättar PTZ kalibrera.

### `component::reolink::entity::button::ptz_down::name`
- Engelska: PTZ down
- Före: PTZ nedåt
- Efter: Panorera nedåt
- Kommentar: Rättar knappnamnet till tydlig svensk åtgärd och bevarar den PTZ-funktion som källkoden utför.

### `component::reolink::entity::button::ptz_left::name`
- Engelska: PTZ left
- Före: PTZ vänster
- Efter: Panorera åt vänster
- Kommentar: Rättar knappnamnet till tydlig svensk åtgärd och bevarar den PTZ-funktion som källkoden utför.

### `component::reolink::entity::button::ptz_right::name`
- Engelska: PTZ right
- Före: PTZ höger
- Efter: Panorera åt höger
- Kommentar: Rättar knappnamnet till tydlig svensk åtgärd och bevarar den PTZ-funktion som källkoden utför.

### `component::reolink::entity::button::ptz_stop::name`
- Engelska: PTZ stop
- Före: PTZ stopp
- Efter: Stoppa panoreringen
- Kommentar: Rättar knappnamnet till tydlig svensk åtgärd och bevarar den PTZ-funktion som källkoden utför.

### `component::reolink::entity::button::ptz_up::name`
- Engelska: PTZ up
- Före: PTZ uppåt
- Efter: Panorera uppåt
- Kommentar: Rättar knappnamnet till tydlig svensk åtgärd och bevarar den PTZ-funktion som källkoden utför.

### `component::reolink::entity::button::ptz_zoom_in::name`
- Engelska: PTZ zoom in
- Före: PTZ zooma in
- Efter: Zooma in
- Kommentar: Rättar knappnamnet till tydlig svensk åtgärd och bevarar den PTZ-funktion som källkoden utför.

### `component::reolink::entity::button::ptz_zoom_out::name`
- Engelska: PTZ zoom out
- Före: PTZ zooma ut
- Efter: Zooma ut
- Kommentar: Rättar knappnamnet till tydlig svensk åtgärd och bevarar den PTZ-funktion som källkoden utför.

### `component::reolink::entity::number::ai_face_delay::name`
- Engelska: AI face delay
- Före: AI ansikte fördröjning
- Efter: Fördröjning för ansiktsdetektering
- Kommentar: Seconds-värdet är fördröjning innan respektive AI-larm; rättar onaturlig ordföljd.

### `component::reolink::entity::number::ai_person_delay::name`
- Engelska: AI person delay
- Före: AI person fördröjning
- Efter: Fördröjning för persondetektering
- Kommentar: Seconds-värdet är fördröjning innan respektive AI-larm; rättar onaturlig ordföljd.

### `component::reolink::entity::number::ai_pet_delay::name`
- Engelska: AI pet delay
- Före: AI husdjur fördröjning
- Efter: Fördröjning för husdjursdetektering
- Kommentar: Seconds-värdet är fördröjning innan respektive AI-larm; rättar onaturlig ordföljd.

### `component::reolink::entity::number::ai_vehicle_delay::name`
- Engelska: AI vehicle delay
- Före: AI fordon fördröjning
- Efter: Fördröjning för fordonsdetektering
- Kommentar: Seconds-värdet är fördröjning innan respektive AI-larm; rättar onaturlig ordföljd.

### `component::reolink::entity::number::auto_track_disappear_time::name`
- Engelska: Auto track disappear time
- Före: Försvinnande-tid för automatisk spårning
- Efter: Tid innan automatisk spårning upphör
- Kommentar: Sensorvärdet är tiden tills spårning stoppas efter att mål försvunnit; rättar Försvinnande-tid.

### `component::reolink::entity::number::auto_track_limit_left::name`
- Engelska: Auto track limit left
- Före: Automatisk spårningsgräns vänster
- Efter: Vänstergräns för automatisk spårning
- Kommentar: Rättar särskriven, epäselvä etikettsammansättning.

### `component::reolink::entity::number::auto_track_limit_right::name`
- Engelska: Auto track limit right
- Före: Automatisk spårningsgräns höger
- Efter: Högergräns för automatisk spårning
- Kommentar: Rättar särskriven, epäselvä etikettsammansättning.

## Terminologi och nästa steg

Powerwall-källan använder produkttermen “Busway”; svensk teknisk motsvarighet behöver verifieras innan den delen av benämningarna kan anses helt idiomatisk. De 13 äldre posterna utan aktiv källväg ligger kvar i `*-source-absent.json`.

Kanonisk TMX validerad: 56 860 poster (107 poster från batchen). SHA-256: `3be928dae230dda52e63e2dab4c6066bf265195cf37abfb0b60c39f2d548db32`. Nästa position: **17318**. Granskningen fortsätter.
