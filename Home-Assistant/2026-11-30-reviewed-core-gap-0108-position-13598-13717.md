# Home Assistant Core, batch 108: position 13598–13717

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 91 direkta källmatchningar, 25 referenser och fyra historiska nycklar utan aktiv källväg. Alla fyra historiska källnycklarna var tidigare rapporterade; ytterligare sex aktiva nycklar hade tidigare fullnyckelgranskats.

8 ändringar sparades i Lokalise och API-lästes tillbaka. 108 aktiva värden behölls. Alla 25 aliasreferenser matchar efter livekontroll sina 19 ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell-SV kompletterades med ZoneMinder-körläge, callback-fråge/ID/data, inline-tangentbord och boostläge; 20 tester passerade, commit `e18dffe`. Endast uppräknade API-värden och ord i URL-platshållare flaggas. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 13598. `component::yeelight::selector::mode::options::last`
- Engelska: Last
- Befintlig svenska: Senaste
- Granskad svenska: Senaste
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13599. `component::yeelight::selector::mode::options::moonlight`
- Engelska: Moonlight
- Befintlig svenska: Månsken
- Granskad svenska: Månsken
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13600. `component::yeelight::selector::mode::options::normal`
- Engelska: Normal
- Befintlig svenska: Normal
- Granskad svenska: Normal
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13601. `component::yeelight::selector::mode::options::rgb`
- Engelska: RGB
- Befintlig svenska: RGB
- Granskad svenska: RGB
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13602. `component::yeelight::services::set_auto_delay_off_scene::description`
- Engelska: Turns the light on to the specified brightness and sets a timer to turn it back off after the given number of minutes. If the light is off, it will be turned on.
- Befintlig svenska: Tänder ljuset med angiven ljusstyrka och ställer in en timer så att det släcks igen efter det angivna antalet minuter. Om ljuset är släckt tänds det.
- Granskad svenska: Tänder ljuset med angiven ljusstyrka och ställer in en timer så att det släcks igen efter det angivna antalet minuter. Om ljuset är släckt tänds det.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13603. `component::yeelight::services::set_auto_delay_off_scene::fields::brightness::description`
- Engelska: The brightness value to set.
- Befintlig svenska: Ljusstyrkan som ska ställas in.
- Granskad svenska: Ljusstyrkan som ska ställas in.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13604. `component::yeelight::services::set_auto_delay_off_scene::fields::brightness::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13605. `component::yeelight::services::set_auto_delay_off_scene::fields::minutes::description`
- Engelska: The time to wait before automatically turning the light off.
- Befintlig svenska: Tiden att vänta innan lampan automatiskt släcks.
- Granskad svenska: Väntetiden innan lampan släcks automatiskt.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör beskrivningen idiomatisk.

### 13606. `component::yeelight::services::set_auto_delay_off_scene::fields::minutes::name`
- Engelska: Minutes
- Befintlig svenska: Minuter
- Granskad svenska: Minuter
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13607. `component::yeelight::services::set_auto_delay_off_scene::name`
- Engelska: Set auto delay off scene
- Befintlig svenska: Ställ in scen med automatisk släckning
- Granskad svenska: Ställ in scen med automatisk släckning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13608. `component::yeelight::services::set_color_flow_scene::description`
- Engelska: Starts a color flow. If the light is off, it will be turned on.
- Befintlig svenska: Startar ett färgflöde. Om lampan är släckt kommer den att tändas.
- Granskad svenska: Startar ett färgflöde. Om lampan är släckt kommer den att tändas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13609. `component::yeelight::services::set_color_flow_scene::fields::action::description`
- Engelska: The action to take after the flow stops.
- Befintlig svenska: Åtgärd som ska vidtas när flödet har upphört.
- Granskad svenska: Åtgärd som ska vidtas när flödet har upphört.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13610. `component::yeelight::services::set_color_flow_scene::fields::action::name`
- Engelska: Action
- Befintlig svenska: Åtgärd
- Granskad svenska: Åtgärd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13611. `component::yeelight::services::set_color_flow_scene::fields::count::description`
- Engelska: The number of times to run this flow (0 to run forever).
- Befintlig svenska: Antal gånger som flödet ska köras (0 för att köras för evigt).
- Granskad svenska: Antal gånger som flödet ska köras (0 för obegränsad körning).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör innebörden av noll tydlig utan den onaturliga formuleringen ”för evigt”.

### 13612. `component::yeelight::services::set_color_flow_scene::fields::count::name`
- Engelska: Count
- Befintlig svenska: Antal
- Granskad svenska: Antal
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13613. `component::yeelight::services::set_color_flow_scene::fields::transitions::description`
- Engelska: Array of transitions, for desired effect. Examples {examples_url}.
- Befintlig svenska: Matris med övergångar för önskad effekt. Exempel: {examples_url}.
- Granskad svenska: Lista med övergångar för önskad effekt. Exempel: {examples_url}.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: En lista med övergångar beskrivs tydligare som lista än som matematisk matris; platshållaren bevaras.

### 13614. `component::yeelight::services::set_color_flow_scene::fields::transitions::name`
- Engelska: Transitions
- Befintlig svenska: Övergångar
- Granskad svenska: Övergångar
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13615. `component::yeelight::services::set_color_flow_scene::name`
- Engelska: Set color flow scene
- Befintlig svenska: Ställ in färgflödesscen
- Granskad svenska: Ställ in färgflödesscen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13616. `component::yeelight::services::set_color_scene::description`
- Engelska: Changes the light to the specified RGB color and brightness. If the light is off, it will be turned on.
- Befintlig svenska: Ändrar ljuset till angiven RGB-färg och ljusstyrka. Om lampan är släckt kommer den att tändas.
- Granskad svenska: Ändrar ljuset till angiven RGB-färg och ljusstyrka. Om lampan är släckt kommer den att tändas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13617. `component::yeelight::services::set_color_scene::fields::brightness::description`
- Engelska: The brightness value to set.
- Befintlig svenska: Ljusstyrkan som ska ställas in.
- Granskad svenska: Ljusstyrkan som ska ställas in.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13618. `component::yeelight::services::set_color_scene::fields::brightness::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13619. `component::yeelight::services::set_color_scene::fields::rgb_color::description`
- Engelska: Color for the light in RGB format.
- Befintlig svenska: Färg för ljuset i RGB-format.
- Granskad svenska: Färg för ljuset i RGB-format.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13620. `component::yeelight::services::set_color_scene::fields::rgb_color::name`
- Engelska: RGB color
- Befintlig svenska: RGB-färg
- Granskad svenska: RGB-färg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13621. `component::yeelight::services::set_color_scene::name`
- Engelska: Set color scene
- Befintlig svenska: Ställ in färgscen
- Granskad svenska: Ställ in färgscen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13622. `component::yeelight::services::set_color_temp_scene::description`
- Engelska: Changes the light to the specified color temperature. If the light is off, it will be turned on.
- Befintlig svenska: Ändrar ljuset till den angivna färgtemperaturen. Om ljuset är släckt kommer det att tändas.
- Granskad svenska: Ändrar ljuset till den angivna färgtemperaturen. Om ljuset är släckt kommer det att tändas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13623. `component::yeelight::services::set_color_temp_scene::fields::brightness::description`
- Engelska: The brightness value to set.
- Befintlig svenska: Ljusstyrkan som ska ställas in.
- Granskad svenska: Ljusstyrkan som ska ställas in.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13624. `component::yeelight::services::set_color_temp_scene::fields::brightness::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13625. `component::yeelight::services::set_color_temp_scene::fields::kelvin::description`
- Engelska: Color temperature for the light in Kelvin.
- Befintlig svenska: Färgtemperatur för ljuset i Kelvin.
- Granskad svenska: Färgtemperatur för ljuset i Kelvin.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13626. `component::yeelight::services::set_color_temp_scene::fields::kelvin::name`
- Engelska: Kelvin
- Befintlig svenska: Kelvin
- Granskad svenska: Kelvin
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13627. `component::yeelight::services::set_color_temp_scene::name`
- Engelska: Set color temperature scene
- Befintlig svenska: Ställ in färgtemperaturscen
- Granskad svenska: Ställ in färgtemperaturscen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13628. `component::yeelight::services::set_hsv_scene::description`
- Engelska: Changes the light to the specified HSV color and brightness. If the light is off, it will be turned on.
- Befintlig svenska: Ändrar ljuset till angiven HSV-färg och ljusstyrka. Om ljuset är släckt kommer det att tändas.
- Granskad svenska: Ändrar ljuset till angiven HSV-färg och ljusstyrka. Om ljuset är släckt kommer det att tändas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13629. `component::yeelight::services::set_hsv_scene::fields::brightness::description`
- Engelska: The brightness value to set.
- Befintlig svenska: Ljusstyrkan som ska ställas in.
- Granskad svenska: Ljusstyrkan som ska ställas in.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13630. `component::yeelight::services::set_hsv_scene::fields::brightness::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13631. `component::yeelight::services::set_hsv_scene::fields::hs_color::description`
- Engelska: Color for the light in hue/sat format. Hue is 0-359 and Sat is 0-100.
- Befintlig svenska: Färg för ljuset i nyans-/mättnadsformat. Nyansen är 0–359 och mättnaden är 0–100.
- Granskad svenska: Färg för ljuset i nyans-/mättnadsformat. Nyansen är 0–359 och mättnaden är 0–100.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13632. `component::yeelight::services::set_hsv_scene::fields::hs_color::name`
- Engelska: Hue/sat color
- Befintlig svenska: Nyans-/mättnadsfärg
- Granskad svenska: Nyans-/mättnadsfärg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13633. `component::yeelight::services::set_hsv_scene::name`
- Engelska: Set HSV scene
- Befintlig svenska: Ställ in HSV-scen
- Granskad svenska: Ställ in HSV-scen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13634. `component::yeelight::services::set_mode::description`
- Engelska: Sets an operation mode.
- Befintlig svenska: Ställer in ett driftläge.
- Granskad svenska: Ställer in ett driftläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13635. `component::yeelight::services::set_mode::fields::mode::description`
- Engelska: Operation mode.
- Befintlig svenska: Driftläge.
- Granskad svenska: Driftläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13636. `component::yeelight::services::set_mode::fields::mode::name`
- Engelska: Mode
- Befintlig svenska: Läge
- Granskad svenska: Läge
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13637. `component::yeelight::services::set_mode::name`
- Engelska: Set mode
- Befintlig svenska: Ställ in driftläge
- Granskad svenska: Ställ in driftläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13638. `component::yeelight::services::set_music_mode::description`
- Engelska: Enables or disables music mode.
- Befintlig svenska: Aktiverar eller inaktiverar musikläget.
- Granskad svenska: Aktiverar eller inaktiverar musikläget.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13639. `component::yeelight::services::set_music_mode::fields::music_mode::description`
- Engelska: Whether to enable or disable music mode.
- Befintlig svenska: Om musikläget ska aktiveras eller inaktiveras.
- Granskad svenska: Om musikläget ska aktiveras eller inaktiveras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13640. `component::yeelight::services::set_music_mode::fields::music_mode::name`
- Engelska: Music mode
- Befintlig svenska: Musikläge
- Granskad svenska: Musikläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13641. `component::yeelight::services::set_music_mode::name`
- Engelska: Set music mode
- Befintlig svenska: Ställ in musikläge
- Granskad svenska: Ställ in musikläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13642. `component::yeelight::services::start_flow::description`
- Engelska: Starts a custom flow, using transitions from {flow_objects_urls}.
- Befintlig svenska: Startar ett anpassat flöde med övergångar från {flow_objects_urls}.
- Granskad svenska: Startar ett anpassat flöde med övergångar från {flow_objects_urls}.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13643. `component::yeelight::services::start_flow::fields::action::description`
- Engelska: The action to take after the flow stops.
- Befintlig svenska: Åtgärd som ska vidtas när flödet har upphört.
- Granskad svenska: Åtgärd som ska vidtas när flödet har upphört.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13644. `component::yeelight::services::start_flow::fields::action::name`
- Engelska: Action
- Befintlig svenska: Åtgärd
- Granskad svenska: Åtgärd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13645. `component::yeelight::services::start_flow::fields::count::description`
- Engelska: The number of times to run this flow (0 to run forever).
- Befintlig svenska: Antal gånger som flödet ska köras (0 för att köras för evigt).
- Granskad svenska: Antal gånger som flödet ska köras (0 för obegränsad körning).
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13646. `component::yeelight::services::start_flow::fields::count::name`
- Engelska: Count
- Befintlig svenska: Antal
- Granskad svenska: Antal
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13647. `component::yeelight::services::start_flow::fields::transitions::description`
- Engelska: Array of transitions, for desired effect. Examples {examples_url}.
- Befintlig svenska: Matris med övergångar för önskad effekt. Exempel: {examples_url}.
- Granskad svenska: Lista med övergångar för önskad effekt. Exempel: {examples_url}.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ägartexten uppdateras till listterminologi; referensen följer ägaren.

### 13648. `component::yeelight::services::start_flow::fields::transitions::name`
- Engelska: Transitions
- Befintlig svenska: Övergångar
- Granskad svenska: Övergångar
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13649. `component::yeelight::services::start_flow::name`
- Engelska: Start flow
- Befintlig svenska: Starta flöde
- Granskad svenska: Starta flöde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13650. `component::zoneminder::services::set_run_state::description`
- Engelska: Sets the ZoneMinder run state.
- Befintlig svenska: Ställer in ZoneMinder-körläge.
- Granskad svenska: Ställer in ZoneMinder-körläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13651. `component::zoneminder::services::set_run_state::fields::name::description`
- Engelska: The string name of the ZoneMinder run state to set as active.
- Befintlig svenska: Strängnamnet på det ZoneMinder-körläge som ska aktiveras.
- Granskad svenska: Namnet på det ZoneMinder-körläge som ska aktiveras.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort den tautologiska och oidiomatiska formuleringen ”strängnamnet”.

### 13652. `component::zoneminder::services::set_run_state::fields::name::name`
- Engelska: Name
- Befintlig svenska: Namn
- Granskad svenska: Namn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13653. `component::zoneminder::services::set_run_state::name`
- Engelska: Set run state
- Befintlig svenska: Ställ in körläge
- Granskad svenska: Ställ in körläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13654. `component::tado::services::set_climate_temperature_offset::description`
- Engelska: Sets the temperature offset of climate entities.
- Befintlig svenska: Ställer in temperaturförskjutning för klimatenheter.
- Granskad svenska: Ställer in temperaturförskjutning för klimatenheter.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13655. `component::tado::services::set_climate_temperature_offset::fields::offset::description`
- Engelska: Offset you would like (depending on your device).
- Befintlig svenska: Önskad förskjutning (beroende på enhet).
- Granskad svenska: Önskad förskjutning (beroende på enhet).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13656. `component::tado::services::set_climate_temperature_offset::fields::offset::name`
- Engelska: Offset
- Befintlig svenska: Förskjutning
- Granskad svenska: Förskjutning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13657. `component::tado::services::set_climate_temperature_offset::name`
- Engelska: Set climate temperature offset
- Befintlig svenska: Ställ in temperaturförskjutning
- Granskad svenska: Ställ in temperaturförskjutning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13658. `component::tado::services::set_climate_timer::description`
- Engelska: Turns on climate entities for a set time.
- Befintlig svenska: Slår på klimatentiteterna under en viss tid.
- Granskad svenska: Slår på klimatentiteterna under en viss tid.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13659. `component::tado::services::set_climate_timer::fields::requested_overlay::description`
- Engelska: Choose this or 'Time period'. Allows you to choose an overlay. MANUAL:=Overlay until user removes; NEXT_TIME_BLOCK:=Overlay until next timeblock; TADO_DEFAULT:=Overlay based on Tado app setting.
- Befintlig svenska: Välj detta eller 'Time period'. Du kan välja en överlagring. MANUAL:=Overlay until user removes; NEXT_TIME_BLOCK:=Overlay until next timeblock; TADO_DEFAULT:=Overlay based on Tado app setting.
- Granskad svenska: Välj det här alternativet eller ”Tidsperiod”. Styr när ändringen upphör: MANUAL gäller tills den tas bort; NEXT_TIME_BLOCK gäller till nästa tidsblock i schemat; TADO_DEFAULT använder inställningen i Tado-appen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter den tidigare oöversatta texten och beskriver de tre värdenas funktion enligt Home Assistants åtgärdsdokumentation.

### 13660. `component::tado::services::set_climate_timer::fields::requested_overlay::name`
- Engelska: Overlay
- Befintlig svenska: Överlagring
- Granskad svenska: Ändringens giltighet
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter fältnamnet efter vad valet styr: hur länge temperaturändringen ska gälla.

### 13661. `component::tado::services::set_climate_timer::fields::temperature::description`
- Engelska: Temperature to set climate entity to.
- Befintlig svenska: Temperatur som klimatentiteten ska ställas in på.
- Granskad svenska: Temperatur som klimatentiteten ska ställas in på.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13662. `component::tado::services::set_climate_timer::fields::temperature::name`
- Engelska: Temperature
- Befintlig svenska: Temperatur
- Granskad svenska: Temperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13663. `component::tado::services::set_climate_timer::fields::time_period::description`
- Engelska: Choose this or 'Overlay'. Set the time period for the change if you want to be specific.
- Befintlig svenska: Välj detta eller 'Overlay'. Ange tidsperioden för ändringen om du vill vara specifik.
- Granskad svenska: Välj det här alternativet eller ”Ändringens giltighet”. Ange en bestämd tidsperiod för ändringen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör valet av fast tidsperiod tydligt och synkroniserar benämningen med Tado-fältet.

### 13664. `component::tado::services::set_climate_timer::fields::time_period::name`
- Engelska: Time period
- Befintlig svenska: Tidsperiod
- Granskad svenska: Tidsperiod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13665. `component::tado::services::set_climate_timer::name`
- Engelska: Set climate timer
- Befintlig svenska: Ställ in klimattimer
- Granskad svenska: Ställ in klimattimer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13666. `component::tado::services::set_water_heater_timer::description`
- Engelska: Turns on water heater for a set time.
- Befintlig svenska: Slår på varmvattenberedaren under en viss tid.
- Granskad svenska: Slår på varmvattenberedaren under en viss tid.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13667. `component::tado::services::set_water_heater_timer::fields::temperature::description`
- Engelska: Temperature to set heater to.
- Befintlig svenska: Temperatur som varmvattenberedaren ska ställas in på.
- Granskad svenska: Temperatur som varmvattenberedaren ska ställas in på.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13668. `component::tado::services::set_water_heater_timer::fields::temperature::name`
- Engelska: Temperature
- Befintlig svenska: Temperatur
- Granskad svenska: Temperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13669. `component::tado::services::set_water_heater_timer::fields::time_period::description`
- Engelska: Set the time period for the boost.
- Befintlig svenska: Ställ in tidsperioden för boostläget.
- Granskad svenska: Ställ in tidsperioden för boostläget.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13670. `component::tado::services::set_water_heater_timer::fields::time_period::name`
- Engelska: Time period
- Befintlig svenska: Tidsperiod
- Granskad svenska: Tidsperiod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13671. `component::tado::services::set_water_heater_timer::name`
- Engelska: Set water heater timer
- Befintlig svenska: Ställ in timer för varmvattenberedare
- Granskad svenska: Ställ in timer för varmvattenberedare
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13674. `component::telegram_bot::services::answer_callback_query::description`
- Engelska: Responds to a callback query originated by clicking on an online keyboard button. The answer will be displayed to the user as a notification at the top of the chat screen or as an alert.
- Befintlig svenska: Svarar på en callback-fråga som utlöses genom att klicka på en knapp på ett inline-tangentbord. Svaret visas för användaren som en avisering högst upp på chattskärmen eller som en varning.
- Granskad svenska: Svarar på en callback-fråga som utlöses genom att klicka på en knapp på ett inline-tangentbord. Svaret visas för användaren som en avisering högst upp på chattskärmen eller som en varning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13675. `component::telegram_bot::services::answer_callback_query::fields::callback_query_id::description`
- Engelska: Unique ID of the callback response.
- Befintlig svenska: Unikt ID för callback-svaret.
- Granskad svenska: Unikt ID för callback-svaret.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13676. `component::telegram_bot::services::answer_callback_query::fields::callback_query_id::name`
- Engelska: Callback query ID
- Befintlig svenska: Callback-fråge-ID
- Granskad svenska: Callback-fråge-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13677. `component::telegram_bot::services::answer_callback_query::fields::message::description`
- Engelska: Unformatted text message body of the notification.
- Befintlig svenska: Oformaterad meddelandetext i aviseringen.
- Granskad svenska: Oformaterad meddelandetext i aviseringen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13678. `component::telegram_bot::services::answer_callback_query::fields::message::name`
- Engelska: Message
- Befintlig svenska: Meddelande
- Granskad svenska: Meddelande
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13679. `component::telegram_bot::services::answer_callback_query::fields::show_alert::description`
- Engelska: Show a permanent notification.
- Befintlig svenska: Visa en permanent avisering.
- Granskad svenska: Visa en permanent avisering.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13680. `component::telegram_bot::services::answer_callback_query::fields::show_alert::name`
- Engelska: Show alert
- Befintlig svenska: Visa varning
- Granskad svenska: Visa varning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13683. `component::telegram_bot::services::answer_callback_query::name`
- Engelska: Answer callback query
- Befintlig svenska: Svara på callback-fråga
- Granskad svenska: Svara på callback-fråga
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13684. `component::telegram_bot::services::delete_message::description`
- Engelska: Deletes a previously sent message.
- Befintlig svenska: Raderar ett tidigare skickat meddelande.
- Granskad svenska: Raderar ett tidigare skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13685. `component::telegram_bot::services::delete_message::fields::chat_id::description`
- Engelska: ID of the chat where to delete the message.
- Befintlig svenska: ID för den chatt där meddelandet ska raderas.
- Granskad svenska: ID för den chatt där meddelandet ska raderas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13686. `component::telegram_bot::services::delete_message::fields::chat_id::name`
- Engelska: Chat ID
- Befintlig svenska: Chatt-ID
- Granskad svenska: Chatt-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13687. `component::telegram_bot::services::delete_message::fields::message_id::description`
- Engelska: ID of the message to delete.
- Befintlig svenska: ID för det meddelande som ska raderas.
- Granskad svenska: ID för det meddelande som ska raderas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13688. `component::telegram_bot::services::delete_message::fields::message_id::name`
- Engelska: Message ID
- Befintlig svenska: Meddelande-ID
- Granskad svenska: Meddelande-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13689. `component::telegram_bot::services::delete_message::name`
- Engelska: Delete message
- Befintlig svenska: Radera meddelande
- Granskad svenska: Radera meddelande
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13690. `component::telegram_bot::services::edit_caption::description`
- Engelska: Edits the caption of a previously sent message.
- Befintlig svenska: Redigerar bildtexten i ett tidigare skickat meddelande.
- Granskad svenska: Redigerar bildtexten i ett tidigare skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13691. `component::telegram_bot::services::edit_caption::fields::caption::description`
- Engelska: Message body of the notification.
- Befintlig svenska: Meddelandetexten i aviseringen.
- Granskad svenska: Meddelandetexten i aviseringen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13692. `component::telegram_bot::services::edit_caption::fields::caption::name`
- Engelska: Caption
- Befintlig svenska: Bildtext
- Granskad svenska: Bildtext
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13693. `component::telegram_bot::services::edit_caption::fields::chat_id::description`
- Engelska: ID of the chat where to edit the caption.
- Befintlig svenska: ID för den chatt där bildtexten ska redigeras.
- Granskad svenska: ID för den chatt där bildtexten ska redigeras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13694. `component::telegram_bot::services::edit_caption::fields::chat_id::name`
- Engelska: Chat ID
- Befintlig svenska: Chatt-ID
- Granskad svenska: Chatt-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13695. `component::telegram_bot::services::edit_caption::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13696. `component::telegram_bot::services::edit_caption::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13697. `component::telegram_bot::services::edit_caption::fields::message_id::description`
- Engelska: ID of the message to edit.
- Befintlig svenska: ID för det meddelande som ska redigeras.
- Granskad svenska: ID för det meddelande som ska redigeras.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13698. `component::telegram_bot::services::edit_caption::fields::message_id::name`
- Engelska: Message ID
- Befintlig svenska: Meddelande-ID
- Granskad svenska: Meddelande-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13699. `component::telegram_bot::services::edit_caption::name`
- Engelska: Edit caption
- Befintlig svenska: Redigera bildtext
- Granskad svenska: Redigera bildtext
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13700. `component::telegram_bot::services::edit_message::description`
- Engelska: Edits a previously sent message.
- Befintlig svenska: Redigerar ett tidigare skickat meddelande.
- Granskad svenska: Redigerar ett tidigare skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13701. `component::telegram_bot::services::edit_message::fields::chat_id::description`
- Engelska: ID of the chat where to edit the message.
- Befintlig svenska: ID för den chatt där meddelandet ska redigeras.
- Granskad svenska: ID för den chatt där meddelandet ska redigeras.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13702. `component::telegram_bot::services::edit_message::fields::chat_id::name`
- Engelska: Chat ID
- Befintlig svenska: Chatt-ID
- Granskad svenska: Chatt-ID
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13703. `component::telegram_bot::services::edit_message::fields::disable_web_page_preview::description`
- Engelska: Disables link previews for links in the message.
- Befintlig svenska: Inaktiverar förhandsgranskning av länkar i meddelandet.
- Granskad svenska: Inaktiverar förhandsgranskning av länkar i meddelandet.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13704. `component::telegram_bot::services::edit_message::fields::disable_web_page_preview::name`
- Engelska: Disable web page preview
- Befintlig svenska: Inaktivera förhandsgranskning av webbsidor
- Granskad svenska: Inaktivera förhandsgranskning av webbsidor
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13705. `component::telegram_bot::services::edit_message::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13706. `component::telegram_bot::services::edit_message::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13707. `component::telegram_bot::services::edit_message::fields::message::description`
- Engelska: Message body of the notification.
- Befintlig svenska: Meddelandetexten i aviseringen.
- Granskad svenska: Meddelandetexten i aviseringen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13708. `component::telegram_bot::services::edit_message::fields::message::name`
- Engelska: Message
- Befintlig svenska: Meddelande
- Granskad svenska: Meddelande
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13709. `component::telegram_bot::services::edit_message::fields::message_id::description`
- Engelska: ID of the message to edit.
- Befintlig svenska: ID för det meddelande som ska redigeras.
- Granskad svenska: ID för det meddelande som ska redigeras.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13710. `component::telegram_bot::services::edit_message::fields::message_id::name`
- Engelska: Message ID
- Befintlig svenska: Meddelande-ID
- Granskad svenska: Meddelande-ID
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13711. `component::telegram_bot::services::edit_message::fields::parse_mode::description`
- Engelska: Parser for the message text.
See [formatting options]({formatting_options_url}) for more details.
- Befintlig svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Granskad svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13712. `component::telegram_bot::services::edit_message::fields::parse_mode::name`
- Engelska: Parse mode
- Befintlig svenska: Tolkningsläge
- Granskad svenska: Tolkningsläge
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13713. `component::telegram_bot::services::edit_message::fields::title::description`
- Engelska: Optional title for your notification. Will be composed as '%title
%message'.
- Befintlig svenska: Valfri titel för aviseringen. Sätts samman som %title
%message.
- Granskad svenska: Valfri titel för aviseringen. Sätts samman som %title
%message.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13714. `component::telegram_bot::services::edit_message::fields::title::name`
- Engelska: Title
- Befintlig svenska: Titel
- Granskad svenska: Titel
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13715. `component::telegram_bot::services::edit_message::name`
- Engelska: Edit message
- Befintlig svenska: Redigera meddelande
- Granskad svenska: Redigera meddelande
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13716. `component::telegram_bot::services::edit_replymarkup::description`
- Engelska: Edits the inline keyboard of a previously sent message.
- Befintlig svenska: Redigerar inline-tangentbordet i ett tidigare skickat meddelande.
- Granskad svenska: Redigerar inline-tangentbordet i ett tidigare skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13717. `component::telegram_bot::services::edit_replymarkup::fields::chat_id::description`
- Engelska: ID of the chat where to edit the reply markup.
- Befintlig svenska: ID för den chatt där inline-tangentbordet ska redigeras.
- Granskad svenska: ID för den chatt där inline-tangentbordet ska redigeras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

## Historiska nycklar utan aktuell källväg

- Position 13672: `component::telegram::services::reload::description` — `Reloads telegram notify services.` → `Laddar om Telegrams aviseringstjänster.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13673: `component::telegram::services::reload::name` — `Reload` → `Ladda om`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13681: `component::telegram_bot::services::answer_callback_query::fields::timeout::description` — `Timeout for sending the answer in seconds.` → `Tidsgräns för att skicka svaret, i sekunder.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13682: `component::telegram_bot::services::answer_callback_query::fields::timeout::name` — `Read timeout` → `Lästidsgräns`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

Uppföljning: verifiera fortfarande RainMachine-appens menyväg `Settings > Weather > Developer` mot enheten. Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; språktexterna är däremot sparade och API-återlästa.

Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; översättningstexterna är sparade och API-återlästa. Referensvärden synkades automatiskt med sina ägare.

## TMX och fortsatt status

TMX: 53679 poster (95 nya och 25 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `69eeee4f10b527fbddfe70fe29622d4880520422aec2fd84eaaa292e2d1445a7`.

Nästa position: **13718**. Core-granskningen fortsätter; omfattningen är inte färdig.
