# Home Assistant Core, batch 138: position 17078–17197

## Omfattning och kontroll

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 77 direkta källmatchningar, 26 referensalias och 17 historiska poster utan aktiv källväg (samtliga 17 redan rapporterade). Alla 26 referenser matchar sina ägare. 27 ändringar sparades och API-lästes tillbaka. Tomma 0, pluralposter 0, platshållarmismatch 0. `svlang` skrivregler och anglicismkontroll utan fynd; naturlighet 9,9/10. Hunspell-SV 20 tester och 323 deltester passerade; inga nya ord behövdes.

## Ändringar sparade i Lokalise

### `component::otbr::issues::get_get_border_agent_id_unsupported::description`
- Engelska: Your OTBR does not support Border Agent ID.

To fix this issue, update the OTBR to the latest version and restart Home Assistant.
If you are using an OTBR integrated in Home Assistant, update either the OpenThread Border Router app or the Silicon Labs Multiprotocol app. Otherwise update your self-managed OTBR.
- Före: Din OTBR stöder inte Border Agent ID. 
 
För att åtgärda det här problemet, uppdatera OTBR till den senaste versionen och starta om Home Assistant. 
Om du använder en OTBR integrerad i Home Assistant, uppdatera antingen tillägget OpenThread-gränsrouter eller Silicon Labs Multiprotocol. Uppdatera annars din självhanterade OTBR.
- Efter: Din OTBR stöder inte Border Agent-ID.

Åtgärda problemet genom att uppdatera OTBR till den senaste versionen och starta om Home Assistant.
Om du använder en OTBR som är integrerad i Home Assistant, uppdatera antingen tillägget OpenThread Border Router eller Silicon Labs Multiprotocol. Uppdatera annars din egenhanterade OTBR.
- Kommentar: Rättar idiomatik, namn på app/tillägg, bindestreck i Border Agent-ID och självhanterad→egenhanterad. Platshållare saknas inte; radbrytningar bevaras.

### `component::otbr::issues::get_get_border_agent_id_unsupported::title`
- Engelska: The OTBR does not support Border Agent ID
- Före: OTBR stöder inte Border Agent ID
- Efter: OTBR stöder inte Border Agent-ID
- Kommentar: Rättar bindestreckssammansättningen i teknisk term.

### `component::reolink::entity::sensor::ptz_pan_position::name`
- Engelska: PTZ pan position
- Före: PTZ-panoreringsposition
- Efter: PTZ-panoreringsvinkel
- Kommentar: Sensorn anger PTZ:s pan-position, dvs. rotationsvinkel för horisontell panorering; position är alltför generell.

### `component::lawn_mower::services::dock::description`
- Engelska: Returns a lawn mower to its dock.
- Före: Avslutar pågående klippning och återvänder till laddstationen.
- Efter: Parkerar gräsklipparen vid laddstationen.
- Kommentar: Källan säger att gräsklipparen återvänder till sin docka. HA:s entitetstillstånd översätter dock som laddstation; återger uppgiften utan att påstå att pågående klippning avslutas.

### `component::lawn_mower::services::dock::name`
- Engelska: Return lawn mower to dock
- Före: Återvänd till laddstationen
- Efter: Återför gräsklipparen till laddstationen
- Kommentar: Tydliggör vad som ska återvända och använder imperativ som tjänstenamn.

### `component::lawn_mower::services::pause::description`
- Engelska: Pauses a lawn mower's current task.
- Före: Pausar gräsklippningen
- Efter: Pausar gräsklipparens aktuella uppgift.
- Kommentar: Källan avser gräsklipparens aktuella uppgift; gräsklippning är för snävt.

### `component::lawn_mower::services::pause::name`
- Engelska: Pause lawn mower
- Före: Pausa
- Efter: Pausa gräsklipparen
- Kommentar: Tydliggör objektet för tjänsteuppmaningen.

### `component::lawn_mower::services::start_mowing::description`
- Engelska: Starts a lawn mower's mowing task.
- Före: Startar gräsklippningen
- Efter: Startar gräsklipparens klippning.
- Kommentar: Källan specificerar en klippningsuppgift.

### `component::lawn_mower::services::start_mowing::name`
- Engelska: Start lawn mower
- Före: Starta gräsklippning
- Efter: Starta gräsklipparen
- Kommentar: Tjänsten startar klipparens uppgift, inte bara själva klippningen abstraherat.

### `component::kraken::entity::sensor::ask_volume::name`
- Engelska: Ask volume
- Före: Fråga volym
- Efter: Säljvolym
- Kommentar: Kraken orderbokens ask-sida är säljordrar; ”fråga volym” är fel betydelse.

### `component::kraken::entity::sensor::bid_volume::name`
- Engelska: Bid volume
- Före: Bud volym
- Efter: Köpvolym
- Kommentar: Bid-sidan i orderboken avser köpbud; ”bud volym” är osvensk ordföljd och otydlig betydelse.

### `component::kraken::entity::sensor::high_last_24h::name`
- Engelska: High last 24h
- Före: Högst senaste 24h
- Efter: Högsta pris de senaste 24 timmarna
- Kommentar: Tydliggör vad som haft högsta värde och skriver ut tidsperioden enligt svensk stil.

### `component::kraken::entity::sensor::last_trade_closed::name`
- Engelska: Last trade closed
- Före: Senaste avslut
- Efter: Tidpunkt för senaste avslutade affär
- Kommentar: Last_trade_closed returnerar senast avslutad affärs tid, inte själva avslutet som nominalt tillstånd.

### `component::kraken::entity::sensor::low_last_24h::name`
- Engelska: Low last 24h
- Före: Lägst senaste 24h
- Efter: Lägsta pris de senaste 24 timmarna
- Kommentar: Tydliggör värdets betydelse och tidsperioden.

### `component::kraken::entity::sensor::number_of_trades_last_24h::name`
- Engelska: Number of trades last 24h
- Före: Antal transaktioner senaste 24h
- Efter: Antal affärer de senaste 24 timmarna
- Kommentar: Kraken API räknar trades/affärer, inte nödvändigtvis transaktioner i bredare mening.

### `component::kraken::entity::sensor::volume_last_24h::name`
- Engelska: Volume last 24h
- Före: Volym senaste 24h
- Efter: Handelsvolym de senaste 24 timmarna
- Kommentar: Tydliggör att det är handelsvolym och skriver ut perioden.

### `component::kraken::entity::sensor::volume_weighted_average_last_24h::name`
- Engelska: Volume-weighted average last 24h
- Före: Volymviktat genomsnitt senaste 24h
- Efter: Volymviktat medelpris de senaste 24 timmarna
- Kommentar: Volume weighted average gäller pris i ordermarknaden; ”genomsnitt” utelämnar att värdet är pris.

### `component::hyperion::entity::switch::all::name`
- Engelska: Component all
- Före: Komponent alla
- Efter: Alla komponenter
- Kommentar: Hyperion-växlaren styr aktivering av alla komponenter; ”Komponent alla” är fel ordföljd.

### `component::hyperion::entity::switch::blackbar_detection::name`
- Engelska: Component blackbar detection
- Före: Komponent Blackbar-detektering
- Efter: Svartfältsdetektering
- Kommentar: Hyperion-komponenten upptäcker svarta fält/borders runt bild; rättar kodväxlande Blackbar-detektering.

### `component::hyperion::entity::switch::boblight_server::name`
- Engelska: Component boblight server
- Före: Komponent Boblight-server
- Efter: Boblight-server
- Kommentar: Tar bort det missvisande prefixet Komponent; bevarar produktnamnet Boblight.

### `component::hyperion::entity::switch::forwarder::name`
- Engelska: Component forwarder
- Före: Komponent Forwarder
- Efter: Vidarebefordrare
- Kommentar: Forwarder är Hyperion-komponenten som vidarebefordrar data; ersätter engelsk intern identifierare.

### `component::hyperion::entity::switch::led_device::name`
- Engelska: Component LED device
- Före: Komponent LED-enhet
- Efter: LED-enhet
- Kommentar: Etiketten är redan korrekt; endast prefixet ”Komponent” var överflödigt.

### `component::hyperion::entity::switch::platform_capture::name`
- Engelska: Component platform capture
- Före: Komponent Platform Capture
- Efter: Plattformsinspelning
- Kommentar: Hyperion platform capture är insamling från plattformen; rättar onödig kodväxling och versalisering.

### `component::hyperion::entity::switch::smoothing::name`
- Engelska: Component smoothing
- Före: Komponent Utjämning
- Efter: Utjämning
- Kommentar: Korrekt svensk term; tar bort överflödigt prefixet Komponent.

### `component::hyperion::entity::switch::usb_capture::name`
- Engelska: Component USB capture
- Före: Komponent USB-capture
- Efter: USB-inspelning
- Kommentar: USB capture är en inspelnings-/insamlingstyp; använd USB- som svensk sammansättning i stället för USB-capture.

### `component::lyric::entity::sensor::next_period_time::name`
- Engelska: Next period time
- Före: Nästa period tid
- Efter: Tid till nästa period
- Kommentar: Rättar osvensk ordföljd; sensorvärdet är en tidpunkt.

### `component::bosch_shc::entity::switch::routing::name`
- Engelska: Range extension
- Före: Räckviddsutökning
- Efter: Räckviddsförlängning
- Kommentar: Räckviddsutökning är begripligt men mindre idiomatiskt om radiofunktionens räckvidd utökas.

## Oförändrade rader och TM

Övriga aktiva strängar behölls efter granskning. 17 saknade källvägar finns redovisade i `*-source-absent.json` och är kända sedan tidigare.

Kanonisk TMX validerad: 56 766 poster (103 poster från batchen). SHA-256: `f491ee9fe160f70edcc74be7700af4d7bd72277963054ed419551a26ea528fcd`. Nästa position: **17198**. Granskningen fortsätter.
