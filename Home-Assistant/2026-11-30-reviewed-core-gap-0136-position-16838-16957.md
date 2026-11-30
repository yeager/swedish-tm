# Home Assistant Core, batch 136: position 16838–16957

## Omfattning och kontroll

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 87 direkta källmatchningar, 22 aliasreferenser och 11 historiska rader utan aktiv källväg (alla 11 tidigare rapporterade). Alla 22 referenser jämfördes med sina ägare; en Sensibo-alias var föråldrad och rättades, varefter alla matchar. 20 ändringar sparades och API-lästes tillbaka. Tomma 0, pluralposter 0, platshållarmismatch 0. `svlang skrivregler` och anglicismkontroll utan fynd. Hunspell-SV: 20 tester och 323 deltester passerade; inga nya ord behövdes.

## Ändringar sparade i Lokalise

### `component::moon::entity::sensor::phase::name`
- Engelska: Phase
- Före: Fas
- Efter: Månfas
- Kommentar: Sensorvärdet är månens fas; ”Fas” är för vagt och termbanken rekommenderar Månfas.

### `component::enphase_envoy::entity::sensor::current_power_consumption::name`
- Engelska: Current power consumption
- Före: Aktuell elförbrukning
- Efter: Aktuell effektförbrukning
- Kommentar: Core anger watt och SensorDeviceClass.POWER, alltså momentan effektförbrukning, inte energi.

### `component::enphase_envoy::entity::sensor::current_power_production::name`
- Engelska: Current power production
- Före: Aktuell elproduktion
- Efter: Aktuell effektproduktion
- Kommentar: Core anger watt och SensorDeviceClass.POWER, alltså momentan effektproduktion.

### `component::enphase_envoy::entity::sensor::lifetime_consumption::name`
- Engelska: Lifetime energy consumption
- Före: Elkonsumtion total livstid
- Efter: Total elenergiförbrukning
- Kommentar: Källan avser ackumulerad energi över enhetens livstid, inte en tidsperiod som uttrycket total livstid antyder.

### `component::enphase_envoy::entity::sensor::lifetime_production::name`
- Engelska: Lifetime energy production
- Före: Elproduktion total livstid
- Efter: Total elenergiproduktion
- Kommentar: Källan avser ackumulerad energi över enhetens livstid; rättar den oidiomatiska frasen total livstid.

### `component::enphase_envoy::entity::sensor::seven_days_consumption::name`
- Engelska: Energy consumption last seven days
- Före: Elkonsumtion senaste sju dagarna
- Efter: Elenergiförbrukning de senaste sju dagarna
- Kommentar: Lägger till el- och energibetydelsen tydligt och rättar ordföljden.

### `component::enphase_envoy::entity::sensor::seven_days_production::name`
- Engelska: Energy production last seven days
- Före: Elproduktion senaste sju dagarna
- Efter: Elenergiproduktion de senaste sju dagarna
- Kommentar: Lägger till el- och energibetydelsen tydligt och rättar ordföljden.

### `component::trafikverket_train::entity::sensor::delayed_time::name`
- Engelska: Delayed time
- Före: Försenad tid
- Efter: Förseningstid
- Kommentar: Sensorn visar ett tidsvärde i sekunder för försening; Försenad tid är missvisande som namn på ett värde.

### `component::reolink::issues::ssl::description`
- Engelska: Global SSL certificate configured in the [configuration.yaml under http]({ssl_link}) while a local HTTP address `{base_url}` is configured under "Home Assistant URL" in the [network settings]({network_link}). Therefore, the Reolink device {name} cannot reach Home Assistant to push its motion/AI events. Please make sure the local HTTP address is not covered by the SSL certificate by, for instance, using the [NGINX app for Home Assistant]({nginx_link}) instead of a globally enforced SSL certificate.
- Före: Ett globalt SSL-certifikat har konfigurerats i [configuration.yaml under http]({ssl_link}), medan en lokal HTTP-adress `{base_url}` har konfigurerats under ”Home Assistant URL” i [nätverksinställningarna]({network_link}). Därför kan Reolink-enheten {name} inte nå Home Assistant för att skicka sina rörelse-/AI-händelser. Se till att den lokala HTTP-adressen inte omfattas av SSL-certifikatet, till exempel genom att använda [NGINX-appen för Home Assistant]({nginx_link}) istället för ett globalt tillämpat SSL-certifikat.
- Efter: Ett globalt SSL-certifikat har konfigurerats i [configuration.yaml under http]({ssl_link}), samtidigt som en lokal HTTP-adress `{base_url}` har angetts under ”Home Assistant URL” i [nätverksinställningarna]({network_link}). Därför kan Reolink-enheten {name} inte nå Home Assistant för att skicka rörelse- och AI-händelser. Se till att SSL-certifikatet inte omfattar den lokala HTTP-adressen. Du kan till exempel använda [NGINX-appen för Home Assistant]({nginx_link}) i stället för ett globalt tillämpat SSL-certifikat.
- Kommentar: Rättar det långa satsflödet, ersätter snedstreck med svensk konjunktion, ”istället” med ”i stället” och bevarar samtliga länkar och platshållare.

### `component::reolink::issues::ssl::title`
- Engelska: Reolink incompatible with global SSL certificate
- Före: Reolink är inkompatibelt med globalt SSL-certifikat
- Efter: Reolink är inte kompatibelt med ett globalt SSL-certifikat
- Kommentar: Naturligare svensk konstruktion och artikel.

### `component::weather::selector::forecast_type::options::daily`
- Engelska: Daily
- Före: Daglig
- Efter: Dagligen
- Kommentar: Daglig är adjektivform; alternativet i prognosintervall är frekvens/adverb.

### `component::weather::selector::forecast_type::options::twice_daily`
- Engelska: Twice daily
- Före: Två gånger dagligen
- Efter: Två gånger per dag
- Kommentar: Naturligare frekvensfras än dagligen i dubblerad form.

### `component::neato::entity::button::dismiss_alert::name`
- Engelska: Dismiss alert
- Före: Avfärda
- Efter: Avvisa avisering
- Kommentar: Knappen avfärdar Neatos aktuella alert; gör det tydligt vad som avfärdas.

### `component::ambient_station::entity::binary_sensor::co2_battery::name`
- Engelska: Carbon dioxide battery
- Före: Koldioxidbatteri
- Efter: Batteri för koldioxidsensor
- Kommentar: Koldioxidbatteri är felaktigt sammansatt och låter som batteri av koldioxid; sensorn är för CO₂.

### `component::ambient_station::entity::binary_sensor::interior_battery::name`
- Engelska: Interior battery
- Före: Invändigt batteri
- Efter: Batteri inomhus
- Kommentar: Avser batteristatus för en inomhusenhet, inte något ”invändigt” i en produkt.

### `component::ambient_station::entity::binary_sensor::pm25_indoor_battery::name`
- Engelska: PM25 indoor battery
- Före: PM2,5 inomhusbatteri
- Efter: Inomhuspartiklar PM2,5
- Kommentar: Lägger till saknat huvudord partiklar; sensorn mäter PM2.5 inomhus.

### `component::ambient_station::entity::binary_sensor::soil_monitor_battery_1::name`
- Engelska: Soil monitor battery 1
- Före: Batteri för markövervakning 1
- Efter: Batteri för markfuktighetssensor 1
- Kommentar: Soil monitor avser miljösensor för marken, inte generell ”markövervakning”; specificerar batteriägaren.

### `component::ambient_station::entity::sensor::24_hour_rain::name`
- Engelska: Rain 24 hours
- Före: Nederbörd senaste 24 timmarna
- Efter: Nederbörd under de senaste 24 timmarna
- Kommentar: Rättar svensk nominalfras och anger rullande 24-timmarsperiod.

### `component::ambient_station::entity::sensor::event_rain::name`
- Engelska: Event rain
- Före: Nederbörd under händelse
- Efter: Nederbörd under regnperioden
- Kommentar: Event rain avser nederbördsmängd under aktuell regnhändelse/period, inte en ospecificerad händelse.

### `component::sensibo::entity::climate::climate_device::state_attributes::swing_mode::state::rangefull`
- Engelska: Range full
- Före: Räckvidd hela
- Efter: Hela svängområdet
- Kommentar: Ägarsträngen är redan granskad i batch 134 och TM anger ”Hela svängområdet”; rättar inaktuellt alias som inte är synkroniserat med sin referens.

## Oförändrade rader och TM

Övriga aktiva rader granskades och behölls; alla referenser matchar nu sina ägare. De 11 inaktiva källraderna listas i `*-source-absent.json` og är kända uppföljningar.

Kanonisk TMX validerad: 56 567 poster (109 nya eller ersatta). SHA-256: `dadde811a3fb30b8328f57ee657b35c0a636811275af5e05fa3c4e5e072e4d5a`. Nästa position: **16958**. Granskningen fortsätter.
