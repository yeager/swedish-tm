# Home Assistant Core, batch 107: position 13478–13597

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 86 direkta källmatchningar, åtta referenser och 26 historiska nycklar utan aktiv källväg. Samtliga 26 historiskt saknade nycklar var tidigare rapporterade; befintliga ändringar upprepades inte.

10 ändringar sparades i Lokalise och API-lästes tillbaka. 84 aktiva värden behölls. Alla åtta aliasreferenser matchar efter livekontroll sina åtta ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell-SV granskades mot alla svenska mål; 20 tester passerade, commit `3391bc2`. Inga svenska målord saknas i Hunspell. Återstående träffar är produktnamnet EYECARE SMART LAMP 2, Yamaha-scenetiketter, API-värden och identifierare som HSV, RX-V437 och markörtangenter. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 13480. `component::xiaomi_miio::services::light_eyecare_mode_off::name`
- Engelska: Light eyecare mode off
- Befintlig svenska: Stäng av lampans ögonvårdsläge
- Granskad svenska: Stäng av lampans ögonvårdsläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13481. `component::xiaomi_miio::services::light_eyecare_mode_on::description`
- Engelska: Turns on the eyecare mode of a light (EYECARE SMART LAMP 2 ONLY).
- Befintlig svenska: Slår på ögonvårdsläget för en lampa (ENDAST EYECARE SMART LAMP 2).
- Granskad svenska: Slår på ögonvårdsläget för en lampa (ENDAST EYECARE SMART LAMP 2).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13484. `component::xiaomi_miio::services::light_eyecare_mode_on::name`
- Engelska: Light eyecare mode on
- Befintlig svenska: Slå på lampans ögonvårdsläge
- Granskad svenska: Slå på lampans ögonvårdsläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13485. `component::xiaomi_miio::services::light_night_light_mode_off::description`
- Engelska: Turns off the night light mode of a light (EYECARE SMART LAMP 2 ONLY).
- Befintlig svenska: Stänger av nattljusläget för en lampa (ENDAST EYECARE SMART LAMP 2).
- Granskad svenska: Stänger av nattljusläget för en lampa (ENDAST EYECARE SMART LAMP 2).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13488. `component::xiaomi_miio::services::light_night_light_mode_off::name`
- Engelska: Light night light mode off
- Befintlig svenska: Stäng av lampans nattljusläge
- Granskad svenska: Stäng av lampans nattljusläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13489. `component::xiaomi_miio::services::light_night_light_mode_on::description`
- Engelska: Turns on the night light mode of a light (EYECARE SMART LAMP 2 ONLY).
- Befintlig svenska: Slår på nattljusläget för en lampa (ENDAST EYECARE SMART LAMP 2).
- Granskad svenska: Slår på nattljusläget för en lampa (ENDAST EYECARE SMART LAMP 2).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13492. `component::xiaomi_miio::services::light_night_light_mode_on::name`
- Engelska: Light night light mode on
- Befintlig svenska: Slå på lampans nattljusläge
- Granskad svenska: Slå på lampans nattljusläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13493. `component::xiaomi_miio::services::light_reminder_off::description`
- Engelska: Disables the eye fatigue reminder/notification (EYECARE SMART LAMP 2 ONLY).
- Befintlig svenska: Inaktiverar påminnelsen eller aviseringen om ögontrötthet (ENDAST EYECARE SMART LAMP 2).
- Granskad svenska: Inaktiverar aviseringen om ögontrötthet (ENDAST EYECARE SMART LAMP 2).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort den redundanta dubbelformuleringen ”påminnelsen eller aviseringen”.

### 13496. `component::xiaomi_miio::services::light_reminder_off::name`
- Engelska: Light reminder off
- Befintlig svenska: Inaktivera påminnelse om ögontrötthet
- Granskad svenska: Inaktivera påminnelse om ögontrötthet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13497. `component::xiaomi_miio::services::light_reminder_on::description`
- Engelska: Enables the eye fatigue reminder/notification (EYECARE SMART LAMP 2 ONLY).
- Befintlig svenska: Aktiverar påminnelsen eller aviseringen om ögontrötthet (ENDAST EYECARE SMART LAMP 2).
- Granskad svenska: Aktiverar aviseringen om ögontrötthet (ENDAST EYECARE SMART LAMP 2).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort den redundanta dubbelformuleringen ”påminnelsen eller aviseringen”.

### 13500. `component::xiaomi_miio::services::light_reminder_on::name`
- Engelska: Light reminder on
- Befintlig svenska: Aktivera påminnelse om ögontrötthet
- Granskad svenska: Aktivera påminnelse om ögontrötthet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13501. `component::xiaomi_miio::services::light_set_delayed_turn_off::description`
- Engelska: Sets the delayed turning off of a light.
- Befintlig svenska: Ställer in fördröjd släckning av en lampa.
- Granskad svenska: Ställer in fördröjd släckning av en lampa.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13504. `component::xiaomi_miio::services::light_set_delayed_turn_off::fields::time_period::description`
- Engelska: Time period for the delayed turning off.
- Befintlig svenska: Tidsperiod för fördröjd avstängning.
- Granskad svenska: Tidsperiod för fördröjd avstängning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13505. `component::xiaomi_miio::services::light_set_delayed_turn_off::fields::time_period::name`
- Engelska: Time period
- Befintlig svenska: Tidsperiod
- Granskad svenska: Tidsperiod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13506. `component::xiaomi_miio::services::light_set_delayed_turn_off::name`
- Engelska: Light set delayed turn off
- Befintlig svenska: Ställ in fördröjd släckning av lampa
- Granskad svenska: Ställ in fördröjd släckning av lampa
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13507. `component::xiaomi_miio::services::light_set_scene::description`
- Engelska: Sets a fixed scene.
- Befintlig svenska: Ställer in en fast scen.
- Granskad svenska: Ställer in en fast scen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13510. `component::xiaomi_miio::services::light_set_scene::fields::scene::description`
- Engelska: Number of the fixed scene.
- Befintlig svenska: Nummer på den fasta scenen.
- Granskad svenska: Nummer på den fasta scenen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13511. `component::xiaomi_miio::services::light_set_scene::fields::scene::name`
- Engelska: Scene
- Befintlig svenska: Scen
- Granskad svenska: Scen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13512. `component::xiaomi_miio::services::light_set_scene::name`
- Engelska: Light set scene
- Befintlig svenska: Ställ in ljusscen
- Granskad svenska: Ställ in ljusscen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13513. `component::xiaomi_miio::services::remote_learn_command::description`
- Engelska: Learns an IR command. Select **Perform action**, point the remote at the IR device, and the learned command will be shown as a notification in Overview.
- Befintlig svenska: Lär in ett IR-kommando. Välj **Utför åtgärd**, rikta fjärrkontrollen mot IR-enheten, så visas det inlärda kommandot som en avisering i Översikt.
- Granskad svenska: Lär in ett IR-kommando. Välj **Utför åtgärd**, rikta fjärrkontrollen mot IR-enheten, så visas det inlärda kommandot som en avisering i Översikt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13514. `component::xiaomi_miio::services::remote_learn_command::fields::slot::description`
- Engelska: Define the slot used to save the IR command.
- Befintlig svenska: Ange platsen som används för att spara IR-kommandot.
- Granskad svenska: Ange platsen som används för att spara IR-kommandot.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13515. `component::xiaomi_miio::services::remote_learn_command::fields::slot::name`
- Engelska: Slot
- Befintlig svenska: Plats
- Granskad svenska: Plats
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13516. `component::xiaomi_miio::services::remote_learn_command::fields::timeout::description`
- Engelska: Define the timeout before which the command must be learned.
- Befintlig svenska: Ange tidsgränsen innan kommandot måste läras in.
- Granskad svenska: Ange hur länge inlärningen av IR-kommandot får pågå.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Timeout anger den tillåtna tidslängden för inlärningen, inte en tidpunkt före vilken den måste vara klar.

### 13517. `component::xiaomi_miio::services::remote_learn_command::fields::timeout::name`
- Engelska: Timeout
- Befintlig svenska: Tidsgräns
- Granskad svenska: Tidsgräns
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13518. `component::xiaomi_miio::services::remote_learn_command::name`
- Engelska: Remote learn command
- Befintlig svenska: Lär in IR-kommando
- Granskad svenska: Lär in IR-kommando
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13519. `component::xiaomi_miio::services::remote_set_led_off::description`
- Engelska: Turns off the remote’s blue LED.
- Befintlig svenska: Stänger av fjärrkontrollens blå LED.
- Granskad svenska: Stänger av fjärrkontrollens blå LED.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13520. `component::xiaomi_miio::services::remote_set_led_off::name`
- Engelska: Remote set LED off
- Befintlig svenska: Stäng av fjärrkontrollens LED
- Granskad svenska: Stäng av fjärrkontrollens LED
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13521. `component::xiaomi_miio::services::remote_set_led_on::description`
- Engelska: Turns on the remote’s blue LED.
- Befintlig svenska: Tänder fjärrkontrollens blå LED.
- Granskad svenska: Tänder fjärrkontrollens blå LED.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13522. `component::xiaomi_miio::services::remote_set_led_on::name`
- Engelska: Remote set LED on
- Befintlig svenska: Slå på fjärrkontrollens LED
- Granskad svenska: Slå på fjärrkontrollens LED
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13523. `component::xiaomi_miio::services::switch_set_power_mode::description`
- Engelska: Sets the power mode.
- Befintlig svenska: Ställer in strömläget.
- Granskad svenska: Ställer in strömläget.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13526. `component::xiaomi_miio::services::switch_set_power_mode::fields::mode::description`
- Engelska: Power mode.
- Befintlig svenska: Strömläge.
- Granskad svenska: Strömläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13527. `component::xiaomi_miio::services::switch_set_power_mode::fields::mode::name`
- Engelska: Mode
- Befintlig svenska: Läge
- Granskad svenska: Läge
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13528. `component::xiaomi_miio::services::switch_set_power_mode::name`
- Engelska: Switch set power mode
- Befintlig svenska: Ställ in strömläge
- Granskad svenska: Ställ in strömläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13529. `component::xiaomi_miio::services::switch_set_power_price::description`
- Engelska: Sets the power price.
- Befintlig svenska: Ställer in elpriset.
- Granskad svenska: Ställer in elpriset.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13534. `component::xiaomi_miio::services::switch_set_power_price::name`
- Engelska: Switch set power price
- Befintlig svenska: Ställ in elpris
- Granskad svenska: Ställ in elpris
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13535. `component::xiaomi_miio::services::switch_set_wifi_led_off::description`
- Engelska: Turns off the Wi-Fi LED of a switch.
- Befintlig svenska: Slår av strömbrytarens Wi-Fi-LED.
- Granskad svenska: Slår av strömbrytarens Wi-Fi-LED.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13538. `component::xiaomi_miio::services::switch_set_wifi_led_off::name`
- Engelska: Switch set Wi-Fi LED off
- Befintlig svenska: Stäng av strömbrytarens Wi-Fi-LED
- Granskad svenska: Stäng av strömbrytarens Wi-Fi-LED
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13539. `component::xiaomi_miio::services::switch_set_wifi_led_on::description`
- Engelska: Turns on the Wi-Fi LED of a switch.
- Befintlig svenska: Slår på strömbrytarens Wi-Fi-LED.
- Granskad svenska: Slår på strömbrytarens Wi-Fi-LED.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13542. `component::xiaomi_miio::services::switch_set_wifi_led_on::name`
- Engelska: Switch set Wi-Fi LED on
- Befintlig svenska: Slå på strömbrytarens Wi-Fi-LED
- Granskad svenska: Slå på strömbrytarens Wi-Fi-LED
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13543. `component::xiaomi_miio::services::vacuum_clean_segment::description`
- Engelska: Starts cleaning of the specified segments/rooms.
- Befintlig svenska: Startar städning av de angivna segmenten/rummen.
- Granskad svenska: Startar städning av de angivna segmenten eller rummen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter snedstrecket med ett naturligt ”eller” och behåller båda möjliga benämningarna.

### 13544. `component::xiaomi_miio::services::vacuum_clean_segment::fields::segments::description`
- Engelska: The segment/room number(s) to clean.
- Befintlig svenska: Det eller de segment/rumsnummer som ska städas.
- Granskad svenska: Numren på de segment eller rum som ska städas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör fältbeskrivningen idiomatisk och tydlig för ett eller flera val.

### 13545. `component::xiaomi_miio::services::vacuum_clean_segment::fields::segments::name`
- Engelska: Segments
- Befintlig svenska: Segment
- Granskad svenska: Segment
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13546. `component::xiaomi_miio::services::vacuum_clean_segment::name`
- Engelska: Vacuum clean segment
- Befintlig svenska: Städa segment med dammsugare
- Granskad svenska: Städa valda segment
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Kortar det onaturliga ”Städa segment med dammsugare”; tjänstens komponent anger redan dammsugaren.

### 13547. `component::xiaomi_miio::services::vacuum_clean_zone::description`
- Engelska: Starts the cleaning operation in the selected areas for the number of repeats indicated.
- Befintlig svenska: Startar rengöringen i de valda områdena för det antal upprepningar som anges.
- Granskad svenska: Startar rengöringen i de valda områdena för det antal upprepningar som anges.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13548. `component::xiaomi_miio::services::vacuum_clean_zone::fields::repeats::description`
- Engelska: Number of cleaning repeats for each zone.
- Befintlig svenska: Antal städningar i varje zon.
- Granskad svenska: Antal städningar i varje zon.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13549. `component::xiaomi_miio::services::vacuum_clean_zone::fields::repeats::name`
- Engelska: Repeats
- Befintlig svenska: Upprepningar
- Granskad svenska: Upprepningar
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13550. `component::xiaomi_miio::services::vacuum_clean_zone::fields::zone::description`
- Engelska: Array of zones. Each zone is an array of 4 integer values.
- Befintlig svenska: Matris med zoner. Varje zon är en matris med 4 heltalsvärden.
- Granskad svenska: Lista med zoner. Varje zon anges som en lista med fyra heltalsvärden.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: I detta YAML-fält är ”lista” tydligare än den matematiskt specifika termen ”matris”.

### 13551. `component::xiaomi_miio::services::vacuum_clean_zone::fields::zone::name`
- Engelska: Zone
- Befintlig svenska: Zon
- Granskad svenska: Zon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13552. `component::xiaomi_miio::services::vacuum_clean_zone::name`
- Engelska: Vacuum clean zone
- Befintlig svenska: Städa zon med dammsugare
- Granskad svenska: Städa valda zoner
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tjänstens namn naturligt och anger att zonerna väljs i fältet.

### 13553. `component::xiaomi_miio::services::vacuum_goto::description`
- Engelska: Sends the robot to the specified coordinates.
- Befintlig svenska: Skickar roboten till de angivna koordinaterna.
- Granskad svenska: Skickar roboten till de angivna koordinaterna.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13554. `component::xiaomi_miio::services::vacuum_goto::fields::x_coord::description`
- Engelska: X-coordinate.
- Befintlig svenska: X-koordinat.
- Granskad svenska: X-koordinat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13555. `component::xiaomi_miio::services::vacuum_goto::fields::x_coord::name`
- Engelska: X coordinate
- Befintlig svenska: X-koordinat
- Granskad svenska: X-koordinat
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13556. `component::xiaomi_miio::services::vacuum_goto::fields::y_coord::description`
- Engelska: Y-coordinate.
- Befintlig svenska: Y-koordinat.
- Granskad svenska: Y-koordinat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13557. `component::xiaomi_miio::services::vacuum_goto::fields::y_coord::name`
- Engelska: Y coordinate
- Befintlig svenska: Y-koordinat
- Granskad svenska: Y-koordinat
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13558. `component::xiaomi_miio::services::vacuum_goto::name`
- Engelska: Vacuum go to
- Befintlig svenska: Skicka dammsugaren till plats
- Granskad svenska: Kör dammsugaren till angivna koordinater
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att åtgärden skickar roboten till koordinaterna.

### 13559. `component::xiaomi_miio::services::vacuum_remote_control_move::description`
- Engelska: Remote controls the vacuum cleaner, make sure you first set it in remote control mode with the 'Vacuum remote control start' action.
- Befintlig svenska: Fjärrstyr dammsugaren. Se till att du först ställer in den i fjärrstyrningsläge med åtgärden ”Starta fjärrstyrning av dammsugare”.
- Granskad svenska: Fjärrstyr dammsugaren. Se till att du först ställer in den i fjärrstyrningsläge med åtgärden ”Starta fjärrstyrning av dammsugare”.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13560. `component::xiaomi_miio::services::vacuum_remote_control_move::fields::duration::description`
- Engelska: Duration of the movement.
- Befintlig svenska: Rörelsens varaktighet.
- Granskad svenska: Rörelsens varaktighet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13561. `component::xiaomi_miio::services::vacuum_remote_control_move::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13562. `component::xiaomi_miio::services::vacuum_remote_control_move::fields::rotation::description`
- Engelska: Rotation, between -179 degrees and 179 degrees.
- Befintlig svenska: Rotation mellan −179° och 179°.
- Granskad svenska: Rotation mellan −179° och 179°.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13563. `component::xiaomi_miio::services::vacuum_remote_control_move::fields::rotation::name`
- Engelska: Rotation
- Befintlig svenska: Rotation
- Granskad svenska: Rotation
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13564. `component::xiaomi_miio::services::vacuum_remote_control_move::fields::velocity::description`
- Engelska: Speed.
- Befintlig svenska: Hastighet.
- Granskad svenska: Hastighet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13565. `component::xiaomi_miio::services::vacuum_remote_control_move::fields::velocity::name`
- Engelska: Velocity
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13566. `component::xiaomi_miio::services::vacuum_remote_control_move::name`
- Engelska: Vacuum remote control move
- Befintlig svenska: Fjärrstyr dammsugaren
- Granskad svenska: Fjärrstyr dammsugaren
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13567. `component::xiaomi_miio::services::vacuum_remote_control_move_step::description`
- Engelska: Remote controls the vacuum cleaner, only makes one move and then stops.
- Befintlig svenska: Fjärrstyr dammsugaren, utför endast en rörelse och stannar sedan.
- Granskad svenska: Fjärrstyr dammsugaren, utför endast en rörelse och stannar sedan.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13568. `component::xiaomi_miio::services::vacuum_remote_control_move_step::fields::duration::description`
- Engelska: Duration of the movement.
- Befintlig svenska: Rörelsens varaktighet.
- Granskad svenska: Rörelsens varaktighet.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13569. `component::xiaomi_miio::services::vacuum_remote_control_move_step::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13570. `component::xiaomi_miio::services::vacuum_remote_control_move_step::fields::rotation::description`
- Engelska: Rotation.
- Befintlig svenska: Rotation.
- Granskad svenska: Rotation.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13571. `component::xiaomi_miio::services::vacuum_remote_control_move_step::fields::rotation::name`
- Engelska: Rotation
- Befintlig svenska: Rotation
- Granskad svenska: Rotation
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13572. `component::xiaomi_miio::services::vacuum_remote_control_move_step::fields::velocity::description`
- Engelska: Speed.
- Befintlig svenska: Hastighet.
- Granskad svenska: Hastighet.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13573. `component::xiaomi_miio::services::vacuum_remote_control_move_step::fields::velocity::name`
- Engelska: Velocity
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13574. `component::xiaomi_miio::services::vacuum_remote_control_move_step::name`
- Engelska: Vacuum remote control move step
- Befintlig svenska: Fjärrstyr dammsugaren ett steg
- Granskad svenska: Fjärrstyr dammsugaren ett steg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13575. `component::xiaomi_miio::services::vacuum_remote_control_start::description`
- Engelska: Starts remote control of the vacuum cleaner. You can then move it with the 'Vacuum remote control move' action, when done use 'Vacuum remote control stop'.
- Befintlig svenska: Startar fjärrstyrning av dammsugaren. Du kan sedan flytta den med åtgärden ”Fjärrstyr dammsugaren”. När du är klar använder du åtgärden ”Stoppa fjärrstyrning av dammsugare”.
- Granskad svenska: Startar fjärrstyrning av dammsugaren. Du kan sedan flytta den med åtgärden ”Fjärrstyr dammsugaren”. När du är klar använder du åtgärden ”Stoppa fjärrstyrning av dammsugare”.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13576. `component::xiaomi_miio::services::vacuum_remote_control_start::name`
- Engelska: Vacuum remote control start
- Befintlig svenska: Starta fjärrstyrning av dammsugare
- Granskad svenska: Starta fjärrstyrning av dammsugare
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13577. `component::xiaomi_miio::services::vacuum_remote_control_stop::description`
- Engelska: Stops remote control mode of the vacuum cleaner.
- Befintlig svenska: Stoppar dammsugarens fjärrstyrningsläge.
- Granskad svenska: Stoppar dammsugarens fjärrstyrningsläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13578. `component::xiaomi_miio::services::vacuum_remote_control_stop::name`
- Engelska: Vacuum remote control stop
- Befintlig svenska: Stoppa fjärrstyrning av dammsugare
- Granskad svenska: Stoppa fjärrstyrning av dammsugare
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13579. `component::yamaha::services::enable_output::description`
- Engelska: Enables or disables an output port.
- Befintlig svenska: Aktiverar eller inaktiverar en utgång.
- Granskad svenska: Aktiverar eller inaktiverar en utgång.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13580. `component::yamaha::services::enable_output::fields::enabled::description`
- Engelska: Indicate if port should be enabled or not.
- Befintlig svenska: Ange om utgången ska vara aktiverad eller inte.
- Granskad svenska: Ange om utgången ska vara aktiverad eller inte.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13581. `component::yamaha::services::enable_output::fields::enabled::name`
- Engelska: Enabled
- Befintlig svenska: Aktiverad
- Granskad svenska: Aktiverad
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13582. `component::yamaha::services::enable_output::fields::port::description`
- Engelska: Name of port to enable/disable.
- Befintlig svenska: Namn på den utgång som ska aktiveras/inaktiveras.
- Granskad svenska: Namnet på utgången som ska aktiveras eller inaktiveras.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör instruktionen idiomatisk och tar bort snedstrecket.

### 13583. `component::yamaha::services::enable_output::fields::port::name`
- Engelska: Port
- Befintlig svenska: Port
- Granskad svenska: Port
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13584. `component::yamaha::services::enable_output::name`
- Engelska: Enable output
- Befintlig svenska: Aktivera utgång
- Granskad svenska: Aktivera utgång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13585. `component::yamaha::services::menu_cursor::description`
- Engelska: Controls the cursor in a menu.
- Befintlig svenska: Styr markören i en meny.
- Granskad svenska: Styr markören i en meny.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13586. `component::yamaha::services::menu_cursor::fields::cursor::description`
- Engelska: Name of the cursor key to press ('up', 'down', 'left', 'right', 'select', 'return').
- Befintlig svenska: Namnet på den markörtangent som ska tryckas ('up', 'down', 'left', 'right', 'select', 'return').
- Granskad svenska: Namnet på den markörtangent som ska tryckas ('up', 'down', 'left', 'right', 'select', 'return').
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13587. `component::yamaha::services::menu_cursor::fields::cursor::name`
- Engelska: Cursor
- Befintlig svenska: Markör
- Granskad svenska: Markör
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13588. `component::yamaha::services::menu_cursor::name`
- Engelska: Menu cursor
- Befintlig svenska: Menymarkör
- Granskad svenska: Menymarkör
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13589. `component::yamaha::services::select_scene::description`
- Engelska: Selects a scene on the receiver.
- Befintlig svenska: Väljer en scen på mottagaren.
- Granskad svenska: Väljer en scen på mottagaren.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13590. `component::yamaha::services::select_scene::fields::scene::description`
- Engelska: Name of the scene. Standard for RX-V437 is 'BD/DVD Movie Viewing', 'TV Viewing', 'NET Audio Listening' or 'Radio Listening'.
- Befintlig svenska: Namn på scenen. Standard för RX-V437 är 'BD/DVD Movie Viewing', 'TV Viewing', 'NET Audio Listening' eller 'Radio Listening'.
- Granskad svenska: Namn på scenen. Standard för RX-V437 är 'BD/DVD Movie Viewing', 'TV Viewing', 'NET Audio Listening' eller 'Radio Listening'.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13591. `component::yamaha::services::select_scene::fields::scene::name`
- Engelska: Scene
- Befintlig svenska: Scen
- Granskad svenska: Scen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13592. `component::yamaha::services::select_scene::name`
- Engelska: Select scene
- Befintlig svenska: Välj scen
- Granskad svenska: Välj scen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13593. `component::yeelight::selector::action::options::off`
- Engelska: Off
- Befintlig svenska: Av
- Granskad svenska: Av
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13594. `component::yeelight::selector::action::options::recover`
- Engelska: Recover
- Befintlig svenska: Återställ
- Granskad svenska: Återställ
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13595. `component::yeelight::selector::action::options::stay`
- Engelska: Stay
- Befintlig svenska: Stanna
- Granskad svenska: Stanna
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13596. `component::yeelight::selector::mode::options::color_flow`
- Engelska: Color flow
- Befintlig svenska: Färgflöde
- Granskad svenska: Färgflöde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13597. `component::yeelight::selector::mode::options::hsv`
- Engelska: HSV
- Befintlig svenska: HSV
- Granskad svenska: HSV
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

## Historiska nycklar utan aktuell källväg

- Position 13478: `component::xiaomi_miio::services::light_eyecare_mode_off::fields::entity_id::description` — `Name of the entity to act on.` → `Namn på entiteten som åtgärden ska utföras på.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13479: `component::xiaomi_miio::services::light_eyecare_mode_off::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13482: `component::xiaomi_miio::services::light_eyecare_mode_on::fields::entity_id::description` — `Name of the entity to act on.` → `Namn på entiteten som åtgärden ska utföras på.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13483: `component::xiaomi_miio::services::light_eyecare_mode_on::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13486: `component::xiaomi_miio::services::light_night_light_mode_off::fields::entity_id::description` — `Name of the entity to act on.` → `Namn på entiteten som åtgärden ska utföras på.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13487: `component::xiaomi_miio::services::light_night_light_mode_off::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13490: `component::xiaomi_miio::services::light_night_light_mode_on::fields::entity_id::description` — `Name of the entity to act on.` → `Namn på entiteten som åtgärden ska utföras på.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13491: `component::xiaomi_miio::services::light_night_light_mode_on::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13494: `component::xiaomi_miio::services::light_reminder_off::fields::entity_id::description` — `Name of the entity to act on.` → `Namn på entiteten som åtgärden ska utföras på.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13495: `component::xiaomi_miio::services::light_reminder_off::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13498: `component::xiaomi_miio::services::light_reminder_on::fields::entity_id::description` — `Name of the entity to act on.` → `Namn på entiteten som åtgärden ska utföras på.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13499: `component::xiaomi_miio::services::light_reminder_on::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13502: `component::xiaomi_miio::services::light_set_delayed_turn_off::fields::entity_id::description` — `Name of the light entity.` → `Namn på lampentiteten.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13503: `component::xiaomi_miio::services::light_set_delayed_turn_off::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13508: `component::xiaomi_miio::services::light_set_scene::fields::entity_id::description` — `Name of the light entity.` → `Namn på lampentiteten.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13509: `component::xiaomi_miio::services::light_set_scene::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13524: `component::xiaomi_miio::services::switch_set_power_mode::fields::entity_id::description` — `Name of the Xiaomi Home entity.` → `Namn på Xiaomi Home-entiteten.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13525: `component::xiaomi_miio::services::switch_set_power_mode::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13530: `component::xiaomi_miio::services::switch_set_power_price::fields::entity_id::description` — `Name of the Xiaomi Home entity.` → `Namn på Xiaomi Home-entiteten.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13531: `component::xiaomi_miio::services::switch_set_power_price::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13532: `component::xiaomi_miio::services::switch_set_power_price::fields::mode::description` — `Power price.` → `Elpris.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13533: `component::xiaomi_miio::services::switch_set_power_price::fields::mode::name` — `Mode` → `Läge`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13536: `component::xiaomi_miio::services::switch_set_wifi_led_off::fields::entity_id::description` — `Name of the Xiaomi Home entity.` → `Namn på Xiaomi Home-entiteten.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13537: `component::xiaomi_miio::services::switch_set_wifi_led_off::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13540: `component::xiaomi_miio::services::switch_set_wifi_led_on::fields::entity_id::description` — `Name of the Xiaomi Home entity.` → `Namn på Xiaomi Home-entiteten.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13541: `component::xiaomi_miio::services::switch_set_wifi_led_on::fields::entity_id::name` — `Entity ID` → `Entitets-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

Uppföljning: verifiera fortfarande RainMachine-appens menyväg `Settings > Weather > Developer` mot enheten. Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; språktexterna är däremot sparade och API-återlästa.

Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; översättningstexterna är sparade och API-återlästa. Referensvärden synkades automatiskt med sina ägare.

## TMX och fortsatt status

TMX: 53584 poster (74 nya och 46 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `1bc5a5897676321c3f658ed9d204ac2507f53c94ba1850ad2efa54a02598b1f3`.

Nästa position: **13598**. Core-granskningen fortsätter; omfattningen är inte färdig.
