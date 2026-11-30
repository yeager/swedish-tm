# Home Assistant Core, batch 128: position 15998–16117

## Omfattning och verifiering

Alla 120 poster matchar aktiva strängar i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`; intervallet innehåller inga aliasreferenser eller historiska rader utan källväg. 47 ändringar sparades i Lokalise och API-lästes tillbaka. Platshållare 120/120, tomma mål 0, pluralposter 0.

## Ändringar sparade i Lokalise

### `component::airvisual_pro::entity::sensor::pm01::name`
- Engelska: PM0.1
- Före: PM0,1
- Efter: PM0.1
- Motivering: PM0.1 är en beteckning för partikelstorleken och ska behålla decimalpunkten; kommat ändrar den tekniska beteckningen.

### `component::whois::entity::sensor::registrant::name`
- Engelska: Registrant
- Före: Registrant
- Efter: Domäninnehavare
- Motivering: Använder svensk domänterminologi för registrant.

### `component::whois::entity::sensor::registrar::name`
- Engelska: Registrar
- Före: Registrar
- Efter: Domänombud
- Motivering: Återger registrar som ombud för domännamnsförvaltning.

### `component::nextcloud::entity::sensor::nextcloud_activeusers_last24hours::name`
- Engelska: Amount of active users last day
- Före: Antal aktiva användare senaste dagen
- Efter: Antal aktiva användare det senaste dygnet
- Motivering: Gör tidsperioden idiomatisk och tydlig.

### `component::nextcloud::entity::sensor::nextcloud_server_php_max_execution_time::name`
- Engelska: PHP max execution time
- Före: PHP max exekveringstid
- Efter: PHP:s maximala körningstid
- Motivering: Rättar ordställningen och genitivformen.

### `component::nextcloud::entity::sensor::nextcloud_server_php_memory_limit::name`
- Engelska: PHP memory limit
- Före: PHP minnesgräns
- Efter: Minnesgräns för PHP
- Motivering: Gör tekniknamnet till en tydlig bestämning.

### `component::nextcloud::entity::sensor::nextcloud_server_php_upload_max_filesize::name`
- Engelska: PHP upload maximum filesize
- Före: PHP uppladdning maximal filstorlek
- Efter: PHP: maximal filstorlek för uppladdning
- Motivering: Rättar den oidiomatiska ordställningen.

### `component::nextcloud::entity::sensor::nextcloud_shares_num_fed_shares_received::name`
- Engelska: Amount of shares received
- Före: Antal delningar mottagna
- Efter: Antal mottagna delningar
- Motivering: Rättar participets placering.

### `component::nextcloud::entity::sensor::nextcloud_shares_num_fed_shares_sent::name`
- Engelska: Amount of shares sent
- Före: Antal delningar skickade
- Efter: Antal skickade delningar
- Motivering: Rättar participets placering.

### `component::nextcloud::entity::sensor::nextcloud_shares_num_shares_link_no_password::name`
- Engelska: Amount of passwordless link shares
- Före: Mängd lösenordsfria länkdelningar
- Efter: Antal lösenordsfria länkdelningar
- Motivering: Använder antal för räknade objekt i stället för mängd.

### `component::nextcloud::entity::sensor::nextcloud_shares_num_shares_mail::name`
- Engelska: Amount of mail shares
- Före: Antal epost-delningar
- Efter: Antal e-postdelningar
- Motivering: Rättar stavningen av e-post.

### `component::nextcloud::entity::sensor::nextcloud_storage_num_storages_other::name`
- Engelska: Amount of other storages
- Före: Antal lagringsutrymmen övriga
- Efter: Antal övriga lagringsutrymmen
- Motivering: Rättar den felaktiga ordföljden.

### `component::nextcloud::entity::sensor::nextcloud_system_apps_num_installed::name`
- Engelska: Apps installed
- Före: Appar installerade
- Efter: Installerade appar
- Motivering: Använder naturlig svensk ordföljd.

### `component::nextcloud::entity::sensor::nextcloud_system_apps_num_updates_available::name`
- Engelska: Updates available
- Före: Uppdateringar tillgängliga
- Efter: Tillgängliga uppdateringar
- Motivering: Använder naturlig svensk ordföljd.

### `component::nextcloud::entity::sensor::nextcloud_system_memcache_distributed::name`
- Engelska: System memcache distributed
- Före: System memcache distribuerad
- Efter: Systemets distribuerade Memcache
- Motivering: Rättar adjektivets placering och behåller tekniknamnet.

### `component::nextcloud::entity::sensor::nextcloud_system_memcache_local::name`
- Engelska: System memcache local
- Före: System memcache lokal
- Efter: Systemets lokala Memcache
- Motivering: Rättar adjektivets placering och behåller tekniknamnet.

### `component::nextcloud::entity::sensor::nextcloud_system_memcache_locking::name`
- Engelska: System memcache locking
- Före: System memcache låsning
- Efter: Systemets Memcache för låsning
- Motivering: Gör Memcache-funktionens roll begriplig.

### `component::nextcloud::entity::sensor::nextcloud_system_swap_free::name`
- Engelska: Free swap memory
- Före: Ledigt virtuellt minne
- Efter: Ledigt växlingsminne
- Motivering: Översätter swapminne utan att blanda ihop det med virtuellt minne.

### `component::nextcloud::entity::sensor::nextcloud_system_swap_total::name`
- Engelska: Total swap memory
- Före: Totalt virtuellt minne
- Efter: Totalt växlingsminne
- Motivering: Översätter swapminne utan att blanda ihop det med virtuellt minne.

### `component::vallox::entity::number::supply_air_target_away::name`
- Engelska: Supply air temperature (Away)
- Före: Tilluftstemperatur (Borta)
- Efter: Tilluftstemperatur (bortaläge)
- Motivering: Gör profilen till ett naturligt svenskt sammansatt ord.

### `component::vallox::entity::number::supply_air_target_boost::name`
- Engelska: Supply air temperature (Boost)
- Före: Tilluftstemperatur (Boost)
- Efter: Tilluftstemperatur (forcerat läge)
- Motivering: Översätter Vallox-profilen Boost enligt dess funktion.

### `component::vallox::entity::number::supply_air_target_home::name`
- Engelska: Supply air temperature (Home)
- Före: Tilluftstemperatur (Hemma)
- Efter: Tilluftstemperatur (hemmaläge)
- Motivering: Gör profilen till ett naturligt svenskt sammansatt ord.

### `component::vallox::entity::sensor::cell_state::name`
- Engelska: Cell state
- Före: Celltillstånd
- Efter: Värmeväxlarens läge
- Motivering: Anger den funktion som cellens tillstånd beskriver.

### `component::vallox::entity::sensor::efficiency::name`
- Engelska: Efficiency
- Före: Effektivitet
- Efter: Verkningsgrad
- Motivering: Använder korrekt teknisk term för värmeåtervinning.

### `component::vallox::entity::sensor::exhaust_air::name`
- Engelska: Exhaust air
- Före: Frånluft
- Efter: Avluft
- Motivering: Exhaust air är luft som lämnar aggregatet; det är inte frånluft.

### `component::vallox::entity::sensor::extract_air::name`
- Engelska: Extract air
- Före: Utsugsluft
- Efter: Frånluft
- Motivering: Extract air är luft som sugs ut från rummen.

### `component::vallox::entity::sensor::extract_fan_speed::name`
- Engelska: Extract fan speed
- Före: Utsug fläkthastighet
- Efter: Frånluftsfläktens varvtal
- Motivering: Rättar sammansättningen och anger ventilationsfläktens hastighet.

### `component::vallox::entity::sensor::remaining_time_for_filter::name`
- Engelska: Remaining time for filter
- Före: Återstående tid för filter
- Efter: Återstående filtertid
- Motivering: Gör etiketten mer naturlig.

### `component::vallox::entity::sensor::supply_cell_air::name`
- Engelska: Supply cell air
- Före: Tilluftscell
- Efter: Tilluft efter värmeväxlaren
- Motivering: Förtydligar temperaturgivaren efter värmeväxlarcellen.

### `component::vallox::entity::sensor::supply_fan_speed::name`
- Engelska: Supply fan speed
- Före: Tilluft fläkthastighet
- Efter: Tilluftsfläktens varvtal
- Motivering: Rättar sammansättningen och anger ventilationsfläktens hastighet.

### `component::vallox::entity::switch::bypass_locked::name`
- Engelska: Bypass locked
- Före: Bypass låst
- Efter: Förbikoppling spärrad
- Motivering: Översätter ventilationssystemets bypassfunktion till begriplig svenska.

### `component::forecast_solar::entity::sensor::energy_production_today_remaining::name`
- Engelska: Estimated energy production - remaining today
- Före: Beräknad elproduktion – kvar i dag
- Efter: Beräknad elproduktion som återstår i dag
- Motivering: Förtydligar att det är dagens återstående produktion.

### `component::forecast_solar::entity::sensor::power_highest_peak_time_today::name`
- Engelska: Highest power peak time - today
- Före: Tidpunkt för högsta effekttopp – i dag
- Efter: Tidpunkt för dagens högsta effekttopp
- Motivering: Gör tidsangivelsen naturlig.

### `component::forecast_solar::entity::sensor::power_highest_peak_time_tomorrow::name`
- Engelska: Highest power peak time - tomorrow
- Före: Tidpunkt för högsta effekttopp – i morgon
- Efter: Tidpunkt för morgondagens högsta effekttopp
- Motivering: Gör tidsangivelsen naturlig.

### `component::tautulli::entity::sensor::progress::name`
- Engelska: Progress
- Före: Status
- Efter: Uppspelningsförlopp
- Motivering: Progress är procentuell förloppssensor för en mediasession, inte allmän status.

### `component::tautulli::entity::sensor::top_movies::name`
- Engelska: Top movie
- Före: Populäraste film
- Efter: Populäraste filmen
- Motivering: Lägger till bestämd form i entitetsnamnet.

### `component::tautulli::entity::sensor::top_tv::name`
- Engelska: Top TV show
- Före: Populäraste TV-program
- Efter: Populäraste tv-serien
- Motivering: Översätter TV show korrekt i Tautulli-sammanhang.

### `component::tautulli::entity::sensor::top_user::name`
- Engelska: Top user
- Före: Populäraste användare
- Efter: Populäraste användaren
- Motivering: Lägger till bestämd form i entitetsnamnet.

### `component::tautulli::entity::sensor::watching_count::name`
- Engelska: Watching
- Före: Tittar
- Efter: Aktiva strömmar
- Motivering: Anger vad Tautulli räknar i denna sensor: pågående strömmar.

### `component::tesla_wall_connector::entity::binary_sensor::contactor_closed::name`
- Engelska: Contactor closed
- Före: Kontaktor stängd
- Efter: Kontaktorn är sluten
- Motivering: Gör tillståndsnamnet till en naturlig svensk fras.

### `component::tesla_wall_connector::entity::sensor::current_a_a::name`
- Engelska: Phase A current
- Före: Ström, fas A
- Efter: Ström på fas A
- Motivering: Gör etiketten idiomatisk.

### `component::tesla_wall_connector::entity::sensor::current_b_a::name`
- Engelska: Phase B current
- Före: Ström, fas B
- Efter: Ström på fas B
- Motivering: Gör etiketten idiomatisk.

### `component::tesla_wall_connector::entity::sensor::current_c_a::name`
- Engelska: Phase C current
- Före: Ström, fas C
- Efter: Ström på fas C
- Motivering: Gör etiketten idiomatisk.

### `component::tesla_wall_connector::entity::sensor::handle_temp_c::name`
- Engelska: Handle temperature
- Före: Handtagets temperatur
- Efter: Handtagstemperatur
- Motivering: Använder sammansättning för temperaturgivaren i laddningshandtaget.

### `component::tesla_wall_connector::entity::sensor::voltage_a_v::name`
- Engelska: Phase A voltage
- Före: Spänning, fas A
- Efter: Spänning på fas A
- Motivering: Gör etiketten idiomatisk.

### `component::tesla_wall_connector::entity::sensor::voltage_b_v::name`
- Engelska: Phase B voltage
- Före: Spänning, fas B
- Efter: Spänning på fas B
- Motivering: Gör etiketten idiomatisk.

### `component::tesla_wall_connector::entity::sensor::voltage_c_v::name`
- Engelska: Phase C voltage
- Före: Spänning, fas C
- Efter: Spänning på fas C
- Motivering: Gör etiketten idiomatisk.

## Granskade nycklar utan ändring

- `component::yolink::entity::switch::plug_3::name` — `Plug 3` → `Kontakt 3`
- `component::yolink::entity::switch::plug_4::name` — `Plug 4` → `Kontakt 4`
- `component::yolink::entity::switch::usb_ports::name` — `USB ports` → `USB-portar`
- `component::whois::entity::sensor::admin::name` — `Admin` → `Administratör`
- `component::whois::entity::sensor::creation_date::name` — `Created` → `Skapad`
- `component::whois::entity::sensor::days_until_expiration::name` — `Days until expiration` → `Dagar till förfallodatum`
- `component::whois::entity::sensor::expiration_date::name` — `Expires` → `Förfaller`
- `component::whois::entity::sensor::last_updated::name` — `Last updated` → `Senast uppdaterad`
- `component::whois::entity::sensor::owner::name` — `Owner` → `Ägare`
- `component::whois::entity::sensor::reseller::name` — `Reseller` → `Återförsäljare`
- `component::nextcloud::entity::binary_sensor::nextcloud_system_debug::name` — `Debug enabled` → `Felsökning aktiverad`
- `component::nextcloud::entity::binary_sensor::nextcloud_system_enable_avatars::name` — `Avatars enabled` → `Avatarer aktiverade`
- `component::nextcloud::entity::binary_sensor::nextcloud_system_enable_previews::name` — `Previews enabled` → `Förhandsvisningar aktiverade`
- `component::nextcloud::entity::binary_sensor::nextcloud_system_filelocking_enabled::name` — `Filelocking enabled` → `Fillåsning aktiverad`
- `component::nextcloud::entity::sensor::nextcloud_activeusers_last1hour::name` — `Amount of active users last hour` → `Antal aktiva användare senaste timmen`
- `component::nextcloud::entity::sensor::nextcloud_activeusers_last5minutes::name` — `Amount of active users last 5 minutes` → `Antal aktiva användare de senaste 5 minuterna`
- `component::nextcloud::entity::sensor::nextcloud_database_type::name` — `Database type` → `Databastyp`
- `component::nextcloud::entity::sensor::nextcloud_database_version::name` — `Database version` → `Databasversion`
- `component::nextcloud::entity::sensor::nextcloud_server_php_version::name` — `PHP version` → `PHP-version`
- `component::nextcloud::entity::sensor::nextcloud_server_webserver::name` — `Webserver` → `Webbserver`
- `component::nextcloud::entity::sensor::nextcloud_shares_num_shares::name` — `Amount of shares` → `Antal delningar`
- `component::nextcloud::entity::sensor::nextcloud_shares_num_shares_groups::name` — `Amount of group shares` → `Antal gruppdelningar`
- `component::nextcloud::entity::sensor::nextcloud_shares_num_shares_link::name` — `Amount of link shares` → `Antal länkdelningar`
- `component::nextcloud::entity::sensor::nextcloud_shares_num_shares_room::name` — `Amount of room shares` → `Antal rumsdelningar`
- `component::nextcloud::entity::sensor::nextcloud_shares_num_shares_user::name` — `Amount of user shares` → `Antal användardelningar`
- `component::nextcloud::entity::sensor::nextcloud_shares_permissions_3_1::name` — `Permissions 3.1` → `Behörigheter 3.1`
- `component::nextcloud::entity::sensor::nextcloud_storage_num_files::name` — `Amount of files` → `Antal filer`
- `component::nextcloud::entity::sensor::nextcloud_storage_num_storages::name` — `Amount of storages` → `Antal lagringsutrymmen`
- `component::nextcloud::entity::sensor::nextcloud_storage_num_storages_home::name` — `Amount of storages at home` → `Antal lagringsutrymmen hemma`
- `component::nextcloud::entity::sensor::nextcloud_storage_num_storages_local::name` — `Amount of local storages` → `Antal lagringsutrymmen lokalt`
- `component::nextcloud::entity::sensor::nextcloud_storage_num_users::name` — `Amount of user` → `Antal användare`
- `component::nextcloud::entity::sensor::nextcloud_system_apps_app_updates_calendar::name` — `Calendar updates` → `Kalenderuppdateringar`
- `component::nextcloud::entity::sensor::nextcloud_system_apps_app_updates_contacts::name` — `Contact updates` → `Kontaktuppdateringar`
- `component::nextcloud::entity::sensor::nextcloud_system_apps_app_updates_tasks::name` — `Task updates` → `Uppgiftsuppdateringar`
- `component::nextcloud::entity::sensor::nextcloud_system_apps_app_updates_twofactor_totp::name` — `Two-factor authentication updates` → `Uppdateringar av tvåfaktorsautentisering`
- `component::nextcloud::entity::sensor::nextcloud_system_freespace::name` — `Free space` → `Ledigt utrymme`
- `component::nextcloud::entity::sensor::nextcloud_system_mem_free::name` — `Free memory` → `Ledigt minne`
- `component::nextcloud::entity::sensor::nextcloud_system_mem_total::name` — `Total memory` → `Totalt minne`
- `component::nextcloud::entity::sensor::nextcloud_system_theme::name` — `System theme` → `Systemets tema`
- `component::nextcloud::entity::sensor::nextcloud_system_version::name` — `System version` → `Systemversion`
- `component::tradfri::entity::sensor::aqi::name` — `Air quality` → `Luftkvalitet`
- `component::tradfri::entity::sensor::filter_life_remaining::name` — `Filter time left` → `Filtertid kvar`
- `component::vallox::entity::binary_sensor::post_heater::name` — `Post-heater` → `Eftervärmare`
- `component::vallox::entity::sensor::current_profile::name` — `Current profile` → `Aktuell profil`
- `component::vallox::entity::sensor::fan_speed::name` — `Fan speed` → `Fläkthastighet`
- `component::vallox::entity::sensor::optional_air::name` — `Optional air` → `Valfri luft`
- `component::vallox::entity::sensor::outdoor_air::name` — `Outdoor air` → `Uteluft`
- `component::vallox::entity::sensor::supply_air::name` — `Supply air` → `Tilluft`
- `component::forecast_solar::entity::sensor::energy_current_hour::name` — `Estimated energy production - this hour` → `Beräknad elproduktion – denna timme`
- `component::forecast_solar::entity::sensor::energy_next_hour::name` — `Estimated energy production - next hour` → `Beräknad elproduktion – nästa timme`
- `component::forecast_solar::entity::sensor::energy_production_today::name` — `Estimated energy production - today` → `Beräknad elproduktion – i dag`
- `component::forecast_solar::entity::sensor::energy_production_tomorrow::name` — `Estimated energy production - tomorrow` → `Beräknad elproduktion – i morgon`
- `component::forecast_solar::entity::sensor::power_production_next_12hours::name` — `Estimated power production - in 12 hours` → `Beräknad effektproduktion – om 12 timmar`
- `component::forecast_solar::entity::sensor::power_production_next_24hours::name` — `Estimated power production - in 24 hours` → `Beräknad effektproduktion – om 24 timmar`
- `component::forecast_solar::entity::sensor::power_production_next_hour::name` — `Estimated power production - in 1 hour` → `Beräknad effektproduktion – om 1 timme`
- `component::forecast_solar::entity::sensor::power_production_now::name` — `Estimated power production - now` → `Beräknad effektproduktion – nu`
- `component::tautulli::entity::sensor::full_title::name` — `Full title` → `Fullständig titel`
- `component::tautulli::entity::sensor::lan_bandwidth::name` — `LAN bandwidth` → `Bandbredd för LAN`
- `component::tautulli::entity::sensor::session_thumb::name` — `Session thumbnail` → `Miniatyrbild för session`
- `component::tautulli::entity::sensor::state::name` — `State` → `Tillstånd`
- `component::tautulli::entity::sensor::stream_count_direct_play::name` — `Direct plays` → `Direkta uppspelningar`
- `component::tautulli::entity::sensor::stream_count_direct_stream::name` — `Direct streams` → `Direkta strömningar`
- `component::tautulli::entity::sensor::stream_count_transcode::name` — `Transcodes` → `Omkodningar`
- `component::tautulli::entity::sensor::stream_resolution::name` — `Stream resolution` → `Strömmens upplösning`
- `component::tautulli::entity::sensor::total_bandwidth::name` — `Total bandwidth` → `Total bandbredd`
- `component::tautulli::entity::sensor::transcode_decision::name` — `Transcode decision` → `Beslut om omkodning`
- `component::tautulli::entity::sensor::video_resolution::name` — `Video resolution` → `Videoupplösning`
- `component::tautulli::entity::sensor::wan_bandwidth::name` — `WAN bandwidth` → `Bandbredd för WAN`
- `component::tesla_wall_connector::entity::binary_sensor::vehicle_connected::name` — `Vehicle connected` → `Fordon anslutet`
- `component::tesla_wall_connector::entity::sensor::grid_hz::name` — `Grid frequency` → `Elnätets frekvens`
- `component::tesla_wall_connector::entity::sensor::grid_v::name` — `Grid voltage` → `Elnätets spänning`
- `component::islamic_prayer_times::entity::sensor::asr::name` — `Asr prayer` → `Asr-bönen`
- `component::islamic_prayer_times::entity::sensor::dhuhr::name` — `Dhuhr prayer` → `Dhuhr-bönen`

## Källkod och uppföljning

- Källtexten `Amount of user` i `component::nextcloud::entity::sensor::nextcloud_storage_num_users::name` har ett grammatikfel; föreslagen källrättning är `Amount of users`. Den svenska måltexten är `Antal användare`.
- `component::vallox::entity::sensor::optional_air::name` är kvar som `Valfri luft`; källkoden mappar den till `A_CYC_TEMP_OPTIONAL` utan att förklara vilken luftström det gäller. Målbetydelsen behöver verifieras när Vallox-dokumentation eller enhetsspecifik kontext finns.
- WHOIS-etiketterna `Registrant` och `Registrar` har översatts till `Domäninnehavare` och `Domänombud`, i linje med [Internetstiftelsens domänterminologi](https://internetstiftelsen.se/docs/FAQ_Registrar_-_Ackreditering_-_v002_-_2009-02-13.pdf).
- Valloxens `extract air`/`exhaust air` har skilts åt som `frånluft`/`avluft` enligt [Vallox om temperaturerna](https://www.vallox.com/en/what-should-you-know-about-the-supply-air-temperature/); Tilluftscellens givare har fått etiketten `Tilluft efter värmeväxlaren`.
- `PM0.1` återställdes med decimalpunkt eftersom det är en partikelstorleksbeteckning, inte ett decimalvärde.

## Verktyg och verifiering

`svlang skrivregler` hittade inga fel och de 47 ändrade strängarna fick 10,0/10 i naturlighetskontrollen. Hunspell-SV kompletterades med `avluft`/`avluften` och `Memcache` (commit `83ca6f8`). Regressionsordlistan saknar stavningsflaggor i båda lexikonen. Den enda flaggan kvar i de ändrade strängarna är den tekniska beteckningen `PM0.1`.

## TMX och fortsättning

TMX-valideringen godkändes med 55 794 poster (+112 nya; 8 ersatta/återverifierade). Kanonisk TMX före batchen: 55 682 poster, SHA-256 `97a8b29624245e228b946ab6084d299f03981794ae89a7bd71acf4b9844f1d9a`. Nästa position: **16118**. Alla ändringar är sparade och GET-lästa tillbaka; granskningen fortsätter.
