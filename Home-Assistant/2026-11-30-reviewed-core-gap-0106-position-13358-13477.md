# Home Assistant Core, batch 106: position 13358–13477

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 94 direkta källmatchningar, 22 referenser och fyra historiska nycklar utan aktiv källväg. Alla fyra historiskt saknade nycklar var tidigare rapporterade; befintliga ändringar upprepades inte.

28 ändringar sparades i Lokalise och API-lästes tillbaka. 88 aktiva värden behölls. Alla 22 aliasreferenser matchar efter livekontroll sina 16 ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell-SV kompletterades med Wake-on-LAN, webOS, WeMo, WeMo-luftfuktare, utlösarindex och utlösarregler; 20 tester passerade, commit `3391bc2`. Endast knapp-ID:n och platshållarfragment flaggas. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 13358. `component::switcher_kis::services::set_auto_off::fields::auto_off::description`
- Engelska: Time period string containing hours and minutes.
- Befintlig svenska: Tidsperiod (sträng) som innehåller timmar och minuter.
- Granskad svenska: Tidsperiod i formatet timmar:minuter (HH:MM).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör formatet med exempel på värdestrukturen.

### 13359. `component::switcher_kis::services::set_auto_off::fields::auto_off::name`
- Engelska: Auto-off
- Befintlig svenska: Automatisk avstängning
- Granskad svenska: Automatisk avstängning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13360. `component::switcher_kis::services::set_auto_off::name`
- Engelska: Set auto-off
- Befintlig svenska: Ställ in automatisk avstängning
- Granskad svenska: Ställ in automatisk avstängning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13361. `component::switcher_kis::services::turn_on_with_timer::description`
- Engelska: Turns on the Switcher device with timer.
- Befintlig svenska: Slår på Switcher-enheten med en timer.
- Granskad svenska: Slår på Switcher-enheten med en timer.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13362. `component::switcher_kis::services::turn_on_with_timer::fields::timer_minutes::description`
- Engelska: Duration to turn on the Switcher.
- Befintlig svenska: Tidslängd som Switcher ska vara påslagen.
- Granskad svenska: Hur länge Switcher-enheten ska vara påslagen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör fältinstruktionen naturlig och tydlig.

### 13363. `component::switcher_kis::services::turn_on_with_timer::fields::timer_minutes::name`
- Engelska: Timer
- Befintlig svenska: Timer
- Granskad svenska: Timer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13364. `component::switcher_kis::services::turn_on_with_timer::name`
- Engelska: Turn on with timer
- Befintlig svenska: Slå på med timer
- Granskad svenska: Slå på med timer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13365. `component::synology_dsm::services::reboot::description`
- Engelska: Reboots the NAS. This action is deprecated and will be removed in future release. Please use the corresponding button entity.
- Befintlig svenska: Startar om NAS:en. Den här åtgärden är utfasad och kommer att tas bort i en framtida version. Använd i stället motsvarande knappentitet.
- Granskad svenska: Startar om NAS:en. Den här åtgärden är utfasad och kommer att tas bort i en framtida version. Använd i stället motsvarande knappentitet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13366. `component::synology_dsm::services::reboot::fields::serial::description`
- Engelska: Serial of the NAS to reboot; required when multiple NAS are configured.
- Befintlig svenska: Serienummer för den NAS som ska startas om; krävs när flera NAS-enheter är konfigurerade.
- Granskad svenska: Serienummer för den NAS som ska startas om; krävs när flera NAS-enheter är konfigurerade.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13367. `component::synology_dsm::services::reboot::fields::serial::name`
- Engelska: Serial
- Befintlig svenska: Serienummer
- Granskad svenska: Serienummer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13368. `component::synology_dsm::services::reboot::name`
- Engelska: Reboot
- Befintlig svenska: Starta om
- Granskad svenska: Starta om
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13369. `component::synology_dsm::services::shutdown::description`
- Engelska: Shuts down the NAS. This action is deprecated and will be removed in a future release. Please use the corresponding button entity.
- Befintlig svenska: Stänger av NAS:en. Den här åtgärden är utfasad och kommer att tas bort i en framtida version. Använd i stället motsvarande knappentitet.
- Granskad svenska: Stänger av NAS:en. Den här åtgärden är utfasad och kommer att tas bort i en framtida version. Använd i stället motsvarande knappentitet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13370. `component::synology_dsm::services::shutdown::fields::serial::description`
- Engelska: Serial of the NAS to shut down; required when multiple NAS are configured.
- Befintlig svenska: Serienummer för den NAS som ska stängas av; krävs när flera NAS-enheter är konfigurerade.
- Granskad svenska: Serienummer för den NAS som ska stängas av; krävs när flera NAS-enheter är konfigurerade.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13371. `component::synology_dsm::services::shutdown::fields::serial::name`
- Engelska: Serial
- Befintlig svenska: Serienummer
- Granskad svenska: Serienummer
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13372. `component::synology_dsm::services::shutdown::name`
- Engelska: Shut down
- Befintlig svenska: Stäng av
- Granskad svenska: Stäng av
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13373. `component::system_bridge::services::open_path::description`
- Engelska: Opens a file on the server using the default application.
- Befintlig svenska: Öppnar en fil på servern med hjälp av standardprogrammet.
- Granskad svenska: Öppnar en fil på servern med hjälp av standardprogrammet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13374. `component::system_bridge::services::open_path::fields::bridge::description`
- Engelska: The server to talk to.
- Befintlig svenska: Servern att ansluta till.
- Granskad svenska: Servern som ska kontaktas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör uttrycket idiomatiskt.

### 13375. `component::system_bridge::services::open_path::fields::bridge::name`
- Engelska: Bridge
- Befintlig svenska: Brygga
- Granskad svenska: Server
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Fältet väljer en System Bridge-server, så ”server” är tydligare än ”brygga”.

### 13376. `component::system_bridge::services::open_path::fields::path::description`
- Engelska: Path to open.
- Befintlig svenska: Sökvägen som ska öppnas.
- Granskad svenska: Sökvägen som ska öppnas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13377. `component::system_bridge::services::open_path::fields::path::name`
- Engelska: Path
- Befintlig svenska: Sökväg
- Granskad svenska: Sökväg
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13378. `component::system_bridge::services::open_path::name`
- Engelska: Open path
- Befintlig svenska: Öppna sökväg
- Granskad svenska: Öppna sökväg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13379. `component::system_bridge::services::open_url::description`
- Engelska: Opens a URL on the server using the default application.
- Befintlig svenska: Öppnar en URL på servern med standardprogrammet.
- Granskad svenska: Öppnar en URL på servern med standardprogrammet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13380. `component::system_bridge::services::open_url::fields::bridge::description`
- Engelska: The server to talk to.
- Befintlig svenska: Servern att ansluta till.
- Granskad svenska: Servern som ska kontaktas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Uppdateras automatiskt med det gemensamma referensmålet.

### 13381. `component::system_bridge::services::open_url::fields::bridge::name`
- Engelska: Bridge
- Befintlig svenska: Brygga
- Granskad svenska: Server
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Uppdateras automatiskt med det gemensamma referensmålet.

### 13382. `component::system_bridge::services::open_url::fields::url::description`
- Engelska: URL to open.
- Befintlig svenska: URL som ska öppnas.
- Granskad svenska: URL som ska öppnas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13383. `component::system_bridge::services::open_url::fields::url::name`
- Engelska: URL
- Befintlig svenska: URL
- Granskad svenska: URL
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13384. `component::system_bridge::services::open_url::name`
- Engelska: Open URL
- Befintlig svenska: Öppna URL
- Granskad svenska: Öppna URL
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13385. `component::system_bridge::services::send_keypress::description`
- Engelska: Sends a keyboard keypress.
- Befintlig svenska: Skickar en tangenttryckning.
- Granskad svenska: Skickar en tangenttryckning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13386. `component::system_bridge::services::send_keypress::fields::bridge::description`
- Engelska: The server to send the command to.
- Befintlig svenska: Den server som kommandot ska skickas till.
- Granskad svenska: Servern som kommandot ska skickas till.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare ordföljd.

### 13387. `component::system_bridge::services::send_keypress::fields::bridge::name`
- Engelska: Bridge
- Befintlig svenska: Brygga
- Granskad svenska: Server
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Uppdateras automatiskt med det gemensamma referensmålet.

### 13388. `component::system_bridge::services::send_keypress::fields::key::description`
- Engelska: Key to press. List available here: {syntax_keys_documentation_url}.
- Befintlig svenska: Tangent att trycka på. Listan finns här: {syntax_keys_documentation_url}.
- Granskad svenska: Tangent att trycka på. Listan finns här: {syntax_keys_documentation_url}.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13389. `component::system_bridge::services::send_keypress::fields::key::name`
- Engelska: Key
- Befintlig svenska: Tangent
- Granskad svenska: Tangent
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13390. `component::system_bridge::services::send_keypress::name`
- Engelska: Send keyboard keypress
- Befintlig svenska: Skicka tangenttryckning
- Granskad svenska: Skicka tangenttryckning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13391. `component::system_bridge::services::send_text::description`
- Engelska: Sends text for the server to type.
- Befintlig svenska: Skickar text som servern ska skriva.
- Granskad svenska: Skickar text som servern ska skriva.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13392. `component::system_bridge::services::send_text::fields::bridge::description`
- Engelska: The server to send the command to.
- Befintlig svenska: Den server som kommandot ska skickas till.
- Granskad svenska: Servern som kommandot ska skickas till.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Uppdateras automatiskt med det gemensamma referensmålet.

### 13393. `component::system_bridge::services::send_text::fields::bridge::name`
- Engelska: Bridge
- Befintlig svenska: Brygga
- Granskad svenska: Server
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Uppdateras automatiskt med det gemensamma referensmålet.

### 13394. `component::system_bridge::services::send_text::fields::text::description`
- Engelska: Text to type.
- Befintlig svenska: Text som ska skrivas.
- Granskad svenska: Text som ska skrivas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13395. `component::system_bridge::services::send_text::fields::text::name`
- Engelska: Text
- Befintlig svenska: Text
- Granskad svenska: Text
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13396. `component::system_bridge::services::send_text::name`
- Engelska: Send keyboard text
- Befintlig svenska: Skicka tangentbordstext
- Granskad svenska: Skicka tangentbordstext
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13397. `component::wake_on_lan::services::send_magic_packet::description`
- Engelska: Sends a 'magic packet' to wake up a device with 'Wake-On-LAN' capabilities.
- Befintlig svenska: Skickar ett "magiskt paket" för att väcka en enhet med "Wake-On-LAN"-funktioner.
- Granskad svenska: Skickar ett ”magiskt paket” för att väcka en enhet som stöder Wake-on-LAN.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Svensk typografi och naturligare formulering av kompatibilitet.

### 13398. `component::wake_on_lan::services::send_magic_packet::fields::broadcast_address::description`
- Engelska: The IP address of the host to send the magic packet to. Defaults to `255.255.255.255` and is normally not changed.
- Befintlig svenska: IP-adressen till värden som det magiska paketet ska skickas till. Standard är `255.255.255.255` och behöver vanligen inte ändras.
- Granskad svenska: IP-adressen till värden som det magiska paketet ska skickas till. Standard är `255.255.255.255` och behöver vanligen inte ändras.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13399. `component::wake_on_lan::services::send_magic_packet::fields::broadcast_address::name`
- Engelska: Broadcast address
- Befintlig svenska: Sändningsadress
- Granskad svenska: Sändningsadress
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13400. `component::wake_on_lan::services::send_magic_packet::fields::broadcast_port::description`
- Engelska: The port to send the magic packet to. Defaults to `9` and is normally not changed.
- Befintlig svenska: Porten att skicka det magiska paketet till. Standard är `9` och ändras normalt inte.
- Granskad svenska: Porten att skicka det magiska paketet till. Standard är `9` och ändras normalt inte.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13401. `component::wake_on_lan::services::send_magic_packet::fields::broadcast_port::name`
- Engelska: Broadcast port
- Befintlig svenska: Port för sändning
- Granskad svenska: Port för sändning
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13402. `component::wake_on_lan::services::send_magic_packet::fields::mac::description`
- Engelska: MAC address of the device to wake up.
- Befintlig svenska: MAC-adress för den enhet som ska väckas.
- Granskad svenska: MAC-adress för den enhet som ska väckas.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13403. `component::wake_on_lan::services::send_magic_packet::fields::mac::name`
- Engelska: MAC address
- Befintlig svenska: MAC-adress
- Granskad svenska: MAC-adress
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13404. `component::wake_on_lan::services::send_magic_packet::name`
- Engelska: Send magic packet
- Befintlig svenska: Skicka ett magiskt paket
- Granskad svenska: Skicka ett magiskt paket
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13405. `component::webostv::services::button::description`
- Engelska: Sends a button press command.
- Befintlig svenska: Skickar ett knapptryckningskommando.
- Granskad svenska: Skickar ett knapptryckningskommando.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13406. `component::webostv::services::button::fields::button::description`
- Engelska: Name of the button to press. Known possible values are LEFT, RIGHT, DOWN, UP, HOME, MENU, BACK, ENTER, DASH, INFO, ASTERISK, CC, EXIT, MUTE, RED, GREEN, BLUE, YELLOW, VOLUMEUP, VOLUMEDOWN, CHANNELUP, CHANNELDOWN, PLAY, PAUSE, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9.
- Befintlig svenska: Namnet på knappen som ska tryckas. Kända möjliga värden är LEFT, RIGHT, DOWN, UP, HOME, MENU, BACK, ENTER, DASH, INFO, ASTERISK, CC, EXIT, MUTE, RED, GREEN, BLUE, YELLOW, VOLUMEUP, VOLUMEDOWN, CHANNELUP, CHANNELDOWN, PLAY, PAUSE, 0, 1, 2, 3, 4, 5, 6, 7, 8 och 9.
- Granskad svenska: Knappens namn. Godkända värden är LEFT, RIGHT, DOWN, UP, HOME, MENU, BACK, ENTER, DASH, INFO, ASTERISK, CC, EXIT, MUTE, RED, GREEN, BLUE, YELLOW, VOLUMEUP, VOLUMEDOWN, CHANNELUP, CHANNELDOWN, PLAY, PAUSE, 0, 1, 2, 3, 4, 5, 6, 7, 8 och 9.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort den redundanta formuleringen ”kända möjliga värden” och förklarar knappnamnen.

### 13407. `component::webostv::services::button::fields::button::name`
- Engelska: Button
- Befintlig svenska: Knapp
- Granskad svenska: Knapp
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13408. `component::webostv::services::button::fields::entity_id::description`
- Engelska: Name(s) of the webOS TV entities where to run the API method.
- Befintlig svenska: Namn på de webOS TV-entiteter där API-metoden ska köras.
- Granskad svenska: Namn på de webOS TV-entiteter där API-metoden ska köras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13409. `component::webostv::services::button::fields::entity_id::name`
- Engelska: Entity
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13410. `component::webostv::services::button::name`
- Engelska: Button
- Befintlig svenska: Knapp
- Granskad svenska: Knapp
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13411. `component::webostv::services::command::description`
- Engelska: Sends a command.
- Befintlig svenska: Skickar ett kommando.
- Granskad svenska: Skickar ett kommando.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13412. `component::webostv::services::command::fields::command::description`
- Engelska: Endpoint of the command.
- Befintlig svenska: Slutpunkt för kommandot.
- Granskad svenska: Slutpunkt för kommandot.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13413. `component::webostv::services::command::fields::command::name`
- Engelska: Command
- Befintlig svenska: Kommando
- Granskad svenska: Kommando
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13414. `component::webostv::services::command::fields::entity_id::description`
- Engelska: Name(s) of the webOS TV entities where to run the API method.
- Befintlig svenska: Namn på de webOS TV-entiteter där API-metoden ska köras.
- Granskad svenska: Namn på de webOS TV-entiteter där API-metoden ska köras.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13415. `component::webostv::services::command::fields::entity_id::name`
- Engelska: Entity
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13416. `component::webostv::services::command::fields::payload::description`
- Engelska: An optional payload to provide to the endpoint in the format of key value pairs.
- Befintlig svenska: En valfri nyttolast att skicka till slutpunkten i form av nyckel/värdepar.
- Granskad svenska: En valfri nyttolast att skicka till slutpunkten i form av nyckel/värdepar.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13417. `component::webostv::services::command::fields::payload::name`
- Engelska: Payload
- Befintlig svenska: Nyttolast
- Granskad svenska: Nyttolast
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13418. `component::webostv::services::command::name`
- Engelska: Command
- Befintlig svenska: Kommando
- Granskad svenska: Kommando
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13419. `component::webostv::services::select_sound_output::description`
- Engelska: Sends the TV the command to change sound output.
- Befintlig svenska: Skickar kommandot till TV:n för att ändra ljudutgången.
- Granskad svenska: Skickar kommandot till TV:n för att ändra ljudutgången.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13420. `component::webostv::services::select_sound_output::fields::entity_id::description`
- Engelska: Name(s) of the webOS TV entities to change sound output on.
- Befintlig svenska: Namn på de webOS TV-enheter för vilka ljudutgången ska ändras.
- Granskad svenska: Namn på de webOS TV-entiteter vars ljudutgång ska ändras.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Behåller korrekt Home Assistant-term: entity är entitet, inte enhet.

### 13421. `component::webostv::services::select_sound_output::fields::entity_id::name`
- Engelska: Entity
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13422. `component::webostv::services::select_sound_output::fields::sound_output::description`
- Engelska: Name of the sound output to switch to.
- Befintlig svenska: Namn på den ljudutgång som du vill växla till.
- Granskad svenska: Namnet på ljudutgången som ska användas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tydligare och mer direkt fältinstruktion.

### 13423. `component::webostv::services::select_sound_output::fields::sound_output::name`
- Engelska: Sound output
- Befintlig svenska: Ljudutgång
- Granskad svenska: Ljudutgång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13424. `component::webostv::services::select_sound_output::name`
- Engelska: Select sound output
- Befintlig svenska: Välj ljudutgång
- Granskad svenska: Välj ljudutgång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13425. `component::wemo::services::reset_filter_life::description`
- Engelska: Resets the WeMo Humidifier's filter lifetime to 100%.
- Befintlig svenska: Återställer WeMo-luftfuktarens filterlivslängd till 100 %.
- Granskad svenska: Återställer WeMo-luftfuktarens filterlivslängd till 100 %.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13426. `component::wemo::services::reset_filter_life::name`
- Engelska: Reset filter lifetime
- Befintlig svenska: Återställ filtrets livslängd
- Granskad svenska: Återställ filtrets livslängd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13427. `component::wemo::services::set_humidity::description`
- Engelska: Sets the target humidity of WeMo humidifier devices.
- Befintlig svenska: Ställer in målfuktigheten för WeMo-luftfuktare.
- Granskad svenska: Ställer in målfuktigheten för WeMo-luftfuktare.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13428. `component::wemo::services::set_humidity::fields::target_humidity::description`
- Engelska: Target humidity.
- Befintlig svenska: Målfuktighet.
- Granskad svenska: Målfuktighet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13429. `component::wemo::services::set_humidity::fields::target_humidity::name`
- Engelska: Target humidity
- Befintlig svenska: Målfuktighet
- Granskad svenska: Målfuktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13430. `component::wemo::services::set_humidity::name`
- Engelska: Set humidity
- Befintlig svenska: Ställ in luftfuktighet
- Granskad svenska: Ställ in luftfuktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13431. `component::wilight::services::set_pause_time::description`
- Engelska: Sets time to pause.
- Befintlig svenska: Ställer in paustiden.
- Granskad svenska: Ställer in paustiden.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13432. `component::wilight::services::set_pause_time::fields::pause_time::description`
- Engelska: Duration for this irrigation to be paused.
- Befintlig svenska: Hur länge bevattningen ska pausas.
- Granskad svenska: Hur länge bevattningen ska pausas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13433. `component::wilight::services::set_pause_time::fields::pause_time::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13434. `component::wilight::services::set_pause_time::name`
- Engelska: Set pause time
- Befintlig svenska: Ställ in paustid
- Granskad svenska: Ställ in paustid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13435. `component::wilight::services::set_trigger::description`
- Engelska: Sets the trigger to use.
- Befintlig svenska: Ställer in utlösaren som ska användas.
- Granskad svenska: Ställer in utlösaren som ska användas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13436. `component::wilight::services::set_trigger::fields::trigger::description`
- Engelska: Configuration of trigger.
- Befintlig svenska: Konfiguration av utlösaren.
- Granskad svenska: Konfiguration av utlösaren.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13437. `component::wilight::services::set_trigger::fields::trigger::name`
- Engelska: Trigger rules
- Befintlig svenska: Utlösarregler
- Granskad svenska: Utlösarregler
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13438. `component::wilight::services::set_trigger::fields::trigger_index::description`
- Engelska: Index of Trigger from 1 to 4.
- Befintlig svenska: Index för utlösare från 1 till 4.
- Granskad svenska: Index för utlösare från 1 till 4.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13439. `component::wilight::services::set_trigger::fields::trigger_index::name`
- Engelska: Trigger index
- Befintlig svenska: Utlösarindex
- Granskad svenska: Utlösarindex
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13440. `component::wilight::services::set_trigger::name`
- Engelska: Set trigger
- Befintlig svenska: Ställ in utlösare
- Granskad svenska: Ställ in utlösare
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13441. `component::wilight::services::set_watering_time::description`
- Engelska: Sets time for watering.
- Befintlig svenska: Ställer in bevattningstiden.
- Granskad svenska: Ställer in bevattningstiden.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13442. `component::wilight::services::set_watering_time::fields::watering_time::description`
- Engelska: Duration for this irrigation to be turned on.
- Befintlig svenska: Hur länge bevattningen ska vara påslagen.
- Granskad svenska: Hur länge bevattningen ska vara påslagen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13443. `component::wilight::services::set_watering_time::fields::watering_time::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13444. `component::wilight::services::set_watering_time::name`
- Engelska: Set watering time
- Befintlig svenska: Ställ in bevattningstid
- Granskad svenska: Ställ in bevattningstid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13445. `component::xiaomi_aqara::services::add_device::description`
- Engelska: Enables the join permission of the Xiaomi Aqara Gateway for 30 seconds. A new device can be added afterwards by pressing the pairing button once.
- Befintlig svenska: Aktiverar anslutningsbehörigheten för Xiaomi Aqara Gateway i 30 sekunder. En ny enhet kan läggas till efteråt genom att trycka på parkopplingsknappen en gång.
- Granskad svenska: Öppnar gatewayen för nya parkopplingar i 30 sekunder. Därefter kan en ny enhet läggas till genom att trycka en gång på parkopplingsknappen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskriver den faktiska join-permission-funktionen naturligt.

### 13446. `component::xiaomi_aqara::services::add_device::fields::gw_mac::description`
- Engelska: MAC address of the Xiaomi Aqara Gateway.
- Befintlig svenska: MAC-adress för Xiaomi Aqara Gateway.
- Granskad svenska: MAC-adress för Xiaomi Aqara-gatewayen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Svensk gemen för den generiska gatewayen och bestämd form.

### 13447. `component::xiaomi_aqara::services::add_device::fields::gw_mac::name`
- Engelska: Gateway MAC
- Befintlig svenska: Gatewayens MAC-adress
- Granskad svenska: MAC-adress
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskrivningen anger redan att det gäller gatewayens MAC-adress.

### 13448. `component::xiaomi_aqara::services::add_device::name`
- Engelska: Add device
- Befintlig svenska: Lägg till enhet
- Granskad svenska: Lägg till enhet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13449. `component::xiaomi_aqara::services::play_ringtone::description`
- Engelska: Plays a specific ringtone. The version of the gateway firmware must be 1.4.1_145 at least.
- Befintlig svenska: Spelar upp en specifik ringsignal. Firmware-versionen på gatewayen måste vara minst 1.4.1_145.
- Granskad svenska: Spelar upp en specifik ringsignal. Gatewayens fasta programvara måste vara av version 1.4.1_145 eller senare.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter firmware med etablerad svensk fackterm och gör versionskravet naturligt.

### 13450. `component::xiaomi_aqara::services::play_ringtone::fields::gw_mac::description`
- Engelska: MAC address of the Xiaomi Aqara Gateway.
- Befintlig svenska: MAC-adress för Xiaomi Aqara Gateway.
- Granskad svenska: MAC-adress för Xiaomi Aqara-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13451. `component::xiaomi_aqara::services::play_ringtone::fields::gw_mac::name`
- Engelska: Gateway MAC
- Befintlig svenska: Gatewayens MAC-adress
- Granskad svenska: MAC-adress
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Synkas automatiskt med det gemensamma referensmålet.

### 13452. `component::xiaomi_aqara::services::play_ringtone::fields::ringtone_id::description`
- Engelska: One of the allowed ringtone IDs.
- Befintlig svenska: En av de tillåtna ringsignal-ID:n.
- Granskad svenska: En av de tillåtna ringsignal-ID:n.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13453. `component::xiaomi_aqara::services::play_ringtone::fields::ringtone_id::name`
- Engelska: Ringtone ID
- Befintlig svenska: Ringsignal-ID
- Granskad svenska: Ringsignal-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13454. `component::xiaomi_aqara::services::play_ringtone::fields::ringtone_vol::description`
- Engelska: The volume in percent.
- Befintlig svenska: Volymen i procent.
- Granskad svenska: Volymen i procent.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13455. `component::xiaomi_aqara::services::play_ringtone::fields::ringtone_vol::name`
- Engelska: Ringtone volume
- Befintlig svenska: Ringsignalsvolym
- Granskad svenska: Ringsignalsvolym
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13456. `component::xiaomi_aqara::services::play_ringtone::name`
- Engelska: Play ringtone
- Befintlig svenska: Spela upp ringsignal
- Granskad svenska: Spela upp ringsignal
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13457. `component::xiaomi_aqara::services::remove_device::description`
- Engelska: Removes a specific device. The removal is required if a device shall be paired with another gateway.
- Befintlig svenska: Tar bort en specifik enhet. Borttagningen krävs om en enhet ska paras ihop med en annan gateway.
- Granskad svenska: Tar bort en specifik enhet. Enheten måste tas bort innan den kan parkopplas med en annan gateway.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör parkopplingskravet tydligt och naturligt.

### 13458. `component::xiaomi_aqara::services::remove_device::fields::device_id::description`
- Engelska: Hardware address of the device to remove.
- Befintlig svenska: Hårdvaruadress för den enhet som ska tas bort.
- Granskad svenska: Hårdvaruadress för den enhet som ska tas bort.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13459. `component::xiaomi_aqara::services::remove_device::fields::device_id::name`
- Engelska: Device ID
- Befintlig svenska: Enhets-ID
- Granskad svenska: Enhets-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13460. `component::xiaomi_aqara::services::remove_device::fields::gw_mac::description`
- Engelska: MAC address of the Xiaomi Aqara Gateway.
- Befintlig svenska: MAC-adress för Xiaomi Aqara Gateway.
- Granskad svenska: MAC-adress för Xiaomi Aqara-gatewayen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Synkas automatiskt med det gemensamma referensmålet.

### 13461. `component::xiaomi_aqara::services::remove_device::fields::gw_mac::name`
- Engelska: Gateway MAC
- Befintlig svenska: Gatewayens MAC-adress
- Granskad svenska: MAC-adress
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Synkas automatiskt med det gemensamma referensmålet.

### 13462. `component::xiaomi_aqara::services::remove_device::name`
- Engelska: Remove device
- Befintlig svenska: Ta bort enhet
- Granskad svenska: Ta bort enhet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13463. `component::xiaomi_aqara::services::stop_ringtone::description`
- Engelska: Stops a playing ringtone immediately.
- Befintlig svenska: Stoppar omedelbart en ringsignal som spelas upp.
- Granskad svenska: Stoppar omedelbart en ringsignal som spelas upp.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13464. `component::xiaomi_aqara::services::stop_ringtone::fields::gw_mac::description`
- Engelska: MAC address of the Xiaomi Aqara Gateway.
- Befintlig svenska: MAC-adress för Xiaomi Aqara Gateway.
- Granskad svenska: MAC-adress för Xiaomi Aqara-gatewayen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Synkas automatiskt med det gemensamma referensmålet.

### 13465. `component::xiaomi_aqara::services::stop_ringtone::fields::gw_mac::name`
- Engelska: Gateway MAC
- Befintlig svenska: Gatewayens MAC-adress
- Granskad svenska: MAC-adress
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Synkas automatiskt med det gemensamma referensmålet.

### 13466. `component::xiaomi_aqara::services::stop_ringtone::name`
- Engelska: Stop ringtone
- Befintlig svenska: Stoppa ringsignal
- Granskad svenska: Stoppa ringsignal
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13467. `component::xiaomi_miio::services::fan_reset_filter::description`
- Engelska: Resets the filter lifetime and usage.
- Befintlig svenska: Nollställer filtrets livslängd och användning.
- Granskad svenska: Nollställer filtrets livslängd och användningsdata.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tydligt att både livslängd och användningsdata nollställs.

### 13470. `component::xiaomi_miio::services::fan_reset_filter::name`
- Engelska: Fan reset filter
- Befintlig svenska: Återställ fläktfilter
- Granskad svenska: Återställ filtrets livslängd
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar vad fläktens filteråterställning gör.

### 13471. `component::xiaomi_miio::services::fan_set_extra_features::description`
- Engelska: Manipulates a storage register which advertises extra features. The Mi Home app evaluates the value. A feature called "turbo mode" is unlocked in the app on value 1.
- Befintlig svenska: Styr ett lagringsregister som annonserar extra funktioner. Mi Home-appen utvärderar värdet. Funktionen ”turboläge” låses upp i appen när värdet är 1.
- Granskad svenska: Ändrar ett lagringsregister som anger extra funktioner. Mi Home-appen tolkar värdet. Funktionen ”turboläge” aktiveras i appen när värdet är 1.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör registrets funktion och appens tolkning tydliga.

### 13474. `component::xiaomi_miio::services::fan_set_extra_features::fields::features::description`
- Engelska: Integer, known values are 0 (default) and 1 (turbo mode).
- Befintlig svenska: Heltal, kända värden är 0 (standard) och 1 (turboläge).
- Granskad svenska: Heltal. Kända värden är 0 (standard) och 1 (turboläge).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till naturlig meningsbyggnad för datatypen och värdena.

### 13475. `component::xiaomi_miio::services::fan_set_extra_features::fields::features::name`
- Engelska: Features
- Befintlig svenska: Funktioner
- Granskad svenska: Funktioner
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13476. `component::xiaomi_miio::services::fan_set_extra_features::name`
- Engelska: Fan set extra features
- Befintlig svenska: Ställ in extra fläktfunktioner
- Granskad svenska: Ställ in extra fläktfunktioner
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13477. `component::xiaomi_miio::services::light_eyecare_mode_off::description`
- Engelska: Turns off the eyecare mode of a light (EYECARE SMART LAMP 2 ONLY).
- Befintlig svenska: Stänger av ögonvårdsläget för en lampa (ENDAST EYECARE SMART LAMP 2).
- Granskad svenska: Stänger av ögonvårdsläget för en lampa (ENDAST EYECARE SMART LAMP 2).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

## Historiska nycklar utan aktuell källväg

- Position 13468: `component::xiaomi_miio::services::fan_reset_filter::fields::entity_id::description` — `Name of the Xiaomi Home entity.` → `Namn på Xiaomi Home-entiteten.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13469: `component::xiaomi_miio::services::fan_reset_filter::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13472: `component::xiaomi_miio::services::fan_set_extra_features::fields::entity_id::description` — `Name of the Xiaomi Home entity.` → `Namn på Xiaomi Home-entiteten.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13473: `component::xiaomi_miio::services::fan_set_extra_features::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

Uppföljning: verifiera fortfarande RainMachine-appens menyväg `Settings > Weather > Developer` mot enheten. Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; språktexterna är däremot sparade och API-återlästa.

Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; översättningstexterna är sparade och API-återlästa. Referensvärden synkades automatiskt med sina ägare.

## TMX och fortsatt status

TMX: 53510 poster (88 nya och 32 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `44be548b4e77c865f0d3da652a3039601bc829b101dfd3a9d6cf0215685ca74f`.

Nästa position: **13478**. Core-granskningen fortsätter; omfattningen är inte färdig.
