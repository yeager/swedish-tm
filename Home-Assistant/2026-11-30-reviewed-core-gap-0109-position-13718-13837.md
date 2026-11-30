# Home Assistant Core, batch 109: position 13718–13837

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 42 direkta källmatchningar, 62 referenser och 16 historiska nycklar utan aktiv källväg. Samtliga 16 historiska källnycklarna var tidigare rapporterade; ytterligare 18 aktiva nycklar hade tidigare fullnyckelgranskats.

Fem värden i intervallet korrigerades och API-lästes tillbaka: en ägarsträng och fyra automatiskt synkade referenser. En ytterligare ägarsträng utanför intervallet uppdaterades via API och ingår i TMX. 99 aktiva värden behölls. Alla 62 aliasreferenser matchar sina 26 ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell-SV kompletterades med Bearer-token och böjningar av förgodkänd; 20 tester passerade, commit `c86ade1`. Endast API-enumvärden, codec-namn och URL-platshållarfragment flaggas. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 13718. `component::telegram_bot::services::edit_replymarkup::fields::chat_id::name`
- Engelska: Chat ID
- Befintlig svenska: Chatt-ID
- Granskad svenska: Chatt-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13719. `component::telegram_bot::services::edit_replymarkup::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13720. `component::telegram_bot::services::edit_replymarkup::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13721. `component::telegram_bot::services::edit_replymarkup::fields::message_id::description`
- Engelska: ID of the message to edit.
- Befintlig svenska: ID för det meddelande som ska redigeras.
- Granskad svenska: ID för det meddelande som ska redigeras.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13722. `component::telegram_bot::services::edit_replymarkup::fields::message_id::name`
- Engelska: Message ID
- Befintlig svenska: Meddelande-ID
- Granskad svenska: Meddelande-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13723. `component::telegram_bot::services::edit_replymarkup::name`
- Engelska: Edit reply markup
- Befintlig svenska: Redigera inline-tangentbord
- Granskad svenska: Redigera inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13724. `component::telegram_bot::services::send_animation::description`
- Engelska: Sends an animation.
- Befintlig svenska: Skickar en animation.
- Granskad svenska: Skickar en animation.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13725. `component::telegram_bot::services::send_animation::fields::authentication::description`
- Engelska: Define which authentication method to use. Set to 'Basic' for HTTP basic authentication, 'Digest' for HTTP digest authentication, or 'Bearer token' for OAuth 2.0 bearer token authentication.
- Befintlig svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med bearertoken.
- Granskad svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med Bearer-token.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer den aktiva Bearer-token-ägarsträngen; Lokalise synkade referensen automatiskt.

### 13726. `component::telegram_bot::services::send_animation::fields::authentication::name`
- Engelska: Authentication method
- Befintlig svenska: Autentiseringsmetod
- Granskad svenska: Autentiseringsmetod
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13727. `component::telegram_bot::services::send_animation::fields::caption::description`
- Engelska: The title of the media.
Can't parse entities? Format your message according to the [formatting options]({formatting_options_url}).
- Befintlig svenska: Mediets rubrik.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Granskad svenska: Mediets rubrik.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13728. `component::telegram_bot::services::send_animation::fields::caption::name`
- Engelska: Caption
- Befintlig svenska: Bildtext
- Granskad svenska: Bildtext
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13729. `component::telegram_bot::services::send_animation::fields::disable_notification::description`
- Engelska: Sends the message silently. iOS users and Web users will not receive a notification, Android users will receive a notification with no sound.
- Befintlig svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Granskad svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13730. `component::telegram_bot::services::send_animation::fields::disable_notification::name`
- Engelska: Disable notification
- Befintlig svenska: Inaktivera avisering
- Granskad svenska: Inaktivera avisering
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13731. `component::telegram_bot::services::send_animation::fields::file::description`
- Engelska: Local path to a GIF or H.264/MPEG-4 AVC video without sound.
- Befintlig svenska: Lokal sökväg till en GIF eller H.264/MPEG-4 AVC-video utan ljud.
- Granskad svenska: Lokal sökväg till en GIF eller H.264/MPEG-4 AVC-video utan ljud.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13732. `component::telegram_bot::services::send_animation::fields::file::name`
- Engelska: File
- Befintlig svenska: Fil
- Granskad svenska: Fil
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13733. `component::telegram_bot::services::send_animation::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13734. `component::telegram_bot::services::send_animation::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13735. `component::telegram_bot::services::send_animation::fields::keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom keyboard.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13736. `component::telegram_bot::services::send_animation::fields::keyboard::name`
- Engelska: Keyboard
- Befintlig svenska: Tangentbord
- Granskad svenska: Tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13737. `component::telegram_bot::services::send_animation::fields::parse_mode::description`
- Engelska: Parser for the message text.
See [formatting options]({formatting_options_url}) for more details.
- Befintlig svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Granskad svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13738. `component::telegram_bot::services::send_animation::fields::parse_mode::name`
- Engelska: Parse Mode
- Befintlig svenska: Tolkningsläge
- Granskad svenska: Tolkningsläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13739. `component::telegram_bot::services::send_animation::fields::password::description`
- Engelska: Password (or bearer token) for a URL that requires authentication.
- Befintlig svenska: Lösenord (eller bearertoken) för en URL som kräver autentisering.
- Granskad svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer den aktiva Bearer-token-ägarsträngen; Lokalise synkade referensen automatiskt.

### 13740. `component::telegram_bot::services::send_animation::fields::password::name`
- Engelska: Password
- Befintlig svenska: Lösenord
- Granskad svenska: Lösenord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13745. `component::telegram_bot::services::send_animation::fields::url::description`
- Engelska: Remote path to a GIF or H.264/MPEG-4 AVC video without sound.
- Befintlig svenska: Fjärrsökväg till en GIF- eller H.264/MPEG-4 AVC-video utan ljud.
- Granskad svenska: Fjärrsökväg till en GIF- eller H.264/MPEG-4 AVC-video utan ljud.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13746. `component::telegram_bot::services::send_animation::fields::url::name`
- Engelska: URL
- Befintlig svenska: URL
- Granskad svenska: URL
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13747. `component::telegram_bot::services::send_animation::fields::username::description`
- Engelska: Username for a URL that requires 'Basic' or 'Digest' authentication.
- Befintlig svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Granskad svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13748. `component::telegram_bot::services::send_animation::fields::username::name`
- Engelska: Username
- Befintlig svenska: Användarnamn
- Granskad svenska: Användarnamn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13749. `component::telegram_bot::services::send_animation::fields::verify_ssl::description`
- Engelska: Enable or disable SSL certificate verification. Disable if you're downloading the file from a URL and you don't want to validate the SSL certificate of the server.
- Befintlig svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Granskad svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13750. `component::telegram_bot::services::send_animation::fields::verify_ssl::name`
- Engelska: Verify SSL
- Befintlig svenska: Verifiera SSL
- Granskad svenska: Verifiera SSL
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13751. `component::telegram_bot::services::send_animation::name`
- Engelska: Send animation
- Befintlig svenska: Skicka animation
- Granskad svenska: Skicka animation
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13752. `component::telegram_bot::services::send_document::description`
- Engelska: Sends a document.
- Befintlig svenska: Skickar ett dokument.
- Granskad svenska: Skickar ett dokument.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13753. `component::telegram_bot::services::send_document::fields::authentication::description`
- Engelska: Define which authentication method to use. Set to 'Basic' for HTTP basic authentication, 'Digest' for HTTP digest authentication, or 'Bearer token' for OAuth 2.0 bearer token authentication.
- Befintlig svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med bearertoken.
- Granskad svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med Bearer-token.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer den aktiva Bearer-token-ägarsträngen; Lokalise synkade referensen automatiskt.

### 13754. `component::telegram_bot::services::send_document::fields::authentication::name`
- Engelska: Authentication method
- Befintlig svenska: Autentiseringsmetod
- Granskad svenska: Autentiseringsmetod
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13755. `component::telegram_bot::services::send_document::fields::caption::description`
- Engelska: The title of the media.
Can't parse entities? Format your message according to the [formatting options]({formatting_options_url}).
- Befintlig svenska: Mediets rubrik.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Granskad svenska: Mediets rubrik.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13756. `component::telegram_bot::services::send_document::fields::caption::name`
- Engelska: Caption
- Befintlig svenska: Bildtext
- Granskad svenska: Bildtext
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13757. `component::telegram_bot::services::send_document::fields::disable_notification::description`
- Engelska: Sends the message silently. iOS users and Web users will not receive a notification, Android users will receive a notification with no sound.
- Befintlig svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Granskad svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13758. `component::telegram_bot::services::send_document::fields::disable_notification::name`
- Engelska: Disable notification
- Befintlig svenska: Inaktivera avisering
- Granskad svenska: Inaktivera avisering
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13759. `component::telegram_bot::services::send_document::fields::file::description`
- Engelska: Local path to a document.
- Befintlig svenska: Lokal sökväg till ett dokument.
- Granskad svenska: Lokal sökväg till ett dokument.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13760. `component::telegram_bot::services::send_document::fields::file::name`
- Engelska: File
- Befintlig svenska: Fil
- Granskad svenska: Fil
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13761. `component::telegram_bot::services::send_document::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13762. `component::telegram_bot::services::send_document::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13763. `component::telegram_bot::services::send_document::fields::keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom keyboard.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13764. `component::telegram_bot::services::send_document::fields::keyboard::name`
- Engelska: Keyboard
- Befintlig svenska: Tangentbord
- Granskad svenska: Tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13765. `component::telegram_bot::services::send_document::fields::message_tag::description`
- Engelska: Tag for sent message.
- Befintlig svenska: Tagg för skickat meddelande.
- Granskad svenska: Tagg för skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13766. `component::telegram_bot::services::send_document::fields::message_tag::name`
- Engelska: Message tag
- Befintlig svenska: Meddelandetagg
- Granskad svenska: Meddelandetagg
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13767. `component::telegram_bot::services::send_document::fields::parse_mode::description`
- Engelska: Parser for the message text.
See [formatting options]({formatting_options_url}) for more details.
- Befintlig svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Granskad svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13768. `component::telegram_bot::services::send_document::fields::parse_mode::name`
- Engelska: Parse mode
- Befintlig svenska: Tolkningsläge
- Granskad svenska: Tolkningsläge
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13769. `component::telegram_bot::services::send_document::fields::password::description`
- Engelska: Password (or bearer token) for a URL that requires authentication.
- Befintlig svenska: Lösenord (eller bearertoken) för en URL som kräver autentisering.
- Granskad svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer den aktiva Bearer-token-ägarsträngen; Lokalise synkade referensen automatiskt.

### 13770. `component::telegram_bot::services::send_document::fields::password::name`
- Engelska: Password
- Befintlig svenska: Lösenord
- Granskad svenska: Lösenord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13775. `component::telegram_bot::services::send_document::fields::url::description`
- Engelska: Remote path to a document.
- Befintlig svenska: Fjärrsökväg till ett dokument.
- Granskad svenska: Fjärrsökväg till ett dokument.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13776. `component::telegram_bot::services::send_document::fields::url::name`
- Engelska: URL
- Befintlig svenska: URL
- Granskad svenska: URL
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13777. `component::telegram_bot::services::send_document::fields::username::description`
- Engelska: Username for a URL that requires 'Basic' or 'Digest' authentication.
- Befintlig svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Granskad svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13778. `component::telegram_bot::services::send_document::fields::username::name`
- Engelska: Username
- Befintlig svenska: Användarnamn
- Granskad svenska: Användarnamn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13779. `component::telegram_bot::services::send_document::fields::verify_ssl::description`
- Engelska: Enable or disable SSL certificate verification. Disable if you're downloading the file from a URL and you don't want to validate the SSL certificate of the server.
- Befintlig svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Granskad svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13780. `component::telegram_bot::services::send_document::fields::verify_ssl::name`
- Engelska: Verify SSL
- Befintlig svenska: Verifiera SSL
- Granskad svenska: Verifiera SSL
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13781. `component::telegram_bot::services::send_document::name`
- Engelska: Send document
- Befintlig svenska: Skicka dokument
- Granskad svenska: Skicka dokument
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13782. `component::telegram_bot::services::send_location::description`
- Engelska: Sends a location.
- Befintlig svenska: Skickar en plats.
- Granskad svenska: Skickar en plats.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13783. `component::telegram_bot::services::send_location::fields::disable_notification::description`
- Engelska: Sends the message silently. iOS users and Web users will not receive a notification, Android users will receive a notification with no sound.
- Befintlig svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Granskad svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13784. `component::telegram_bot::services::send_location::fields::disable_notification::name`
- Engelska: Disable notification
- Befintlig svenska: Inaktivera avisering
- Granskad svenska: Inaktivera avisering
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13785. `component::telegram_bot::services::send_location::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13786. `component::telegram_bot::services::send_location::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13787. `component::telegram_bot::services::send_location::fields::keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom keyboard.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13788. `component::telegram_bot::services::send_location::fields::keyboard::name`
- Engelska: Keyboard
- Befintlig svenska: Tangentbord
- Granskad svenska: Tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13789. `component::telegram_bot::services::send_location::fields::latitude::description`
- Engelska: The latitude to send.
- Befintlig svenska: Latitud som ska skickas.
- Granskad svenska: Latitud som ska skickas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13790. `component::telegram_bot::services::send_location::fields::latitude::name`
- Engelska: Latitude
- Befintlig svenska: Latitud
- Granskad svenska: Latitud
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13791. `component::telegram_bot::services::send_location::fields::longitude::description`
- Engelska: The longitude to send.
- Befintlig svenska: Longitud som ska skickas.
- Granskad svenska: Longitud som ska skickas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13792. `component::telegram_bot::services::send_location::fields::longitude::name`
- Engelska: Longitude
- Befintlig svenska: Longitud
- Granskad svenska: Longitud
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13793. `component::telegram_bot::services::send_location::fields::message_tag::description`
- Engelska: Tag for sent message.
- Befintlig svenska: Tagg för skickat meddelande.
- Granskad svenska: Tagg för skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13794. `component::telegram_bot::services::send_location::fields::message_tag::name`
- Engelska: Message tag
- Befintlig svenska: Meddelandetagg
- Granskad svenska: Meddelandetagg
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13799. `component::telegram_bot::services::send_location::name`
- Engelska: Send location
- Befintlig svenska: Skicka plats
- Granskad svenska: Skicka plats
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13800. `component::telegram_bot::services::send_message::description`
- Engelska: Sends a notification.
- Befintlig svenska: Skickar en avisering.
- Granskad svenska: Skickar en avisering.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13801. `component::telegram_bot::services::send_message::fields::disable_notification::description`
- Engelska: Sends the message silently. iOS users and Web users will not receive a notification, Android users will receive a notification with no sound.
- Befintlig svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Granskad svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13802. `component::telegram_bot::services::send_message::fields::disable_notification::name`
- Engelska: Disable notification
- Befintlig svenska: Inaktivera avisering
- Granskad svenska: Inaktivera avisering
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13803. `component::telegram_bot::services::send_message::fields::disable_web_page_preview::description`
- Engelska: Disables link previews for links in the message.
- Befintlig svenska: Inaktiverar förhandsgranskning av länkar i meddelandet.
- Granskad svenska: Inaktiverar förhandsgranskning av länkar i meddelandet.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13804. `component::telegram_bot::services::send_message::fields::disable_web_page_preview::name`
- Engelska: Disable web page preview
- Befintlig svenska: Inaktivera förhandsgranskning av webbsidor
- Granskad svenska: Inaktivera förhandsgranskning av webbsidor
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13805. `component::telegram_bot::services::send_message::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13806. `component::telegram_bot::services::send_message::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13807. `component::telegram_bot::services::send_message::fields::keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom keyboard. Empty list clears a previously set keyboard.
- Befintlig svenska: Kommaseparerad lista med rader av kommandon för att skapa ett anpassat tangentbord. Tom lista rensar ett tidigare inställt tangentbord.
- Granskad svenska: Kommaseparerad lista med rader av kommandon för att skapa ett anpassat tangentbord. Tom lista rensar ett tidigare inställt tangentbord.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13808. `component::telegram_bot::services::send_message::fields::keyboard::name`
- Engelska: Keyboard
- Befintlig svenska: Tangentbord
- Granskad svenska: Tangentbord
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13809. `component::telegram_bot::services::send_message::fields::message::description`
- Engelska: Message body of the notification.
Can't parse entities? Format your message according to the [formatting options]({formatting_options_url}).
- Befintlig svenska: Meddelandetexten i aviseringen.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Granskad svenska: Meddelandetexten i aviseringen.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13810. `component::telegram_bot::services::send_message::fields::message::name`
- Engelska: Message
- Befintlig svenska: Meddelande
- Granskad svenska: Meddelande
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13811. `component::telegram_bot::services::send_message::fields::message_tag::description`
- Engelska: Tag for sent message.
- Befintlig svenska: Tagg för skickat meddelande.
- Granskad svenska: Tagg för skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13812. `component::telegram_bot::services::send_message::fields::message_tag::name`
- Engelska: Message tag
- Befintlig svenska: Meddelandetagg
- Granskad svenska: Meddelandetagg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13813. `component::telegram_bot::services::send_message::fields::parse_mode::description`
- Engelska: Parser for the message text.
See [formatting options]({formatting_options_url}) for more details.
- Befintlig svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Granskad svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13814. `component::telegram_bot::services::send_message::fields::parse_mode::name`
- Engelska: Parse mode
- Befintlig svenska: Tolkningsläge
- Granskad svenska: Tolkningsläge
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13819. `component::telegram_bot::services::send_message::fields::title::description`
- Engelska: Optional title for your notification. Will be composed as '%title
%message'.
- Befintlig svenska: Valfri titel för aviseringen. Sätts samman som %title
%message.
- Granskad svenska: Valfri titel för aviseringen. Sätts samman som %title
%message.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13820. `component::telegram_bot::services::send_message::fields::title::name`
- Engelska: Title
- Befintlig svenska: Rubrik
- Granskad svenska: Rubrik
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13821. `component::telegram_bot::services::send_message::name`
- Engelska: Send message
- Befintlig svenska: Skicka meddelande
- Granskad svenska: Skicka meddelande
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13822. `component::telegram_bot::services::send_photo::description`
- Engelska: Sends a photo.
- Befintlig svenska: Skickar ett foto.
- Granskad svenska: Skickar ett foto.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13823. `component::telegram_bot::services::send_photo::fields::authentication::description`
- Engelska: Define which authentication method to use. Set to 'Basic' for HTTP basic authentication, 'Digest' for HTTP digest authentication, or 'Bearer token' for OAuth 2.0 bearer token authentication.
- Befintlig svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med bearertoken.
- Granskad svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med Bearer-token.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar den sammanskrivna formen bearertoken till den termbanksverifierade stavningen Bearer-token.

### 13824. `component::telegram_bot::services::send_photo::fields::authentication::name`
- Engelska: Authentication method
- Befintlig svenska: Autentiseringsmetod
- Granskad svenska: Autentiseringsmetod
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13825. `component::telegram_bot::services::send_photo::fields::caption::description`
- Engelska: The title of the media.
Can't parse entities? Format your message according to the [formatting options]({formatting_options_url}).
- Befintlig svenska: Mediets rubrik.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Granskad svenska: Mediets rubrik.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13826. `component::telegram_bot::services::send_photo::fields::caption::name`
- Engelska: Caption
- Befintlig svenska: Bildtext
- Granskad svenska: Bildtext
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13827. `component::telegram_bot::services::send_photo::fields::disable_notification::description`
- Engelska: Sends the message silently. iOS users and Web users will not receive a notification, Android users will receive a notification with no sound.
- Befintlig svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Granskad svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13828. `component::telegram_bot::services::send_photo::fields::disable_notification::name`
- Engelska: Disable notification
- Befintlig svenska: Inaktivera avisering
- Granskad svenska: Inaktivera avisering
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13829. `component::telegram_bot::services::send_photo::fields::file::description`
- Engelska: Local path to an image.
- Befintlig svenska: Lokal sökväg till en bild.
- Granskad svenska: Lokal sökväg till en bild.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13830. `component::telegram_bot::services::send_photo::fields::file::name`
- Engelska: File
- Befintlig svenska: Fil
- Granskad svenska: Fil
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13831. `component::telegram_bot::services::send_photo::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13832. `component::telegram_bot::services::send_photo::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13833. `component::telegram_bot::services::send_photo::fields::keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom keyboard.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13834. `component::telegram_bot::services::send_photo::fields::keyboard::name`
- Engelska: Keyboard
- Befintlig svenska: Tangentbord
- Granskad svenska: Tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13835. `component::telegram_bot::services::send_photo::fields::message_tag::description`
- Engelska: Tag for sent message.
- Befintlig svenska: Tagg för skickat meddelande.
- Granskad svenska: Tagg för skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13836. `component::telegram_bot::services::send_photo::fields::message_tag::name`
- Engelska: Message tag
- Befintlig svenska: Meddelandetagg
- Granskad svenska: Meddelandetagg
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13837. `component::telegram_bot::services::send_photo::fields::parse_mode::description`
- Engelska: Parser for the message text.
See [formatting options]({formatting_options_url}) for more details.
- Befintlig svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Granskad svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

## Referensägare utanför intervallet

`component::telegram_bot::services::send_photo::fields::password::description` granskades eftersom flera strängar i intervallet refererar till den.

- Engelska: Password (or bearer token) for a URL that requires authentication.
- Befintlig svenska: Lösenord (eller bearertoken) för en URL som kräver autentisering.
- Granskad svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Ändringen sparades och API-lästes tillbaka; referenserna på position 13739 och 13769 matchar nu ägarsträngen.

## Historiska nycklar utan aktuell källväg

- Position 13741: `component::telegram_bot::services::send_animation::fields::target::description` — `An array of pre-authorized chat IDs to send the document to. If not present, first allowed chat ID is the default.` → `En matris med förgodkända chatt-ID:n som dokumentet ska skickas till. Om den inte anges används det första tillåtna chatt-ID:t.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13742: `component::telegram_bot::services::send_animation::fields::target::name` — `Target` → `Mål`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13743: `component::telegram_bot::services::send_animation::fields::timeout::description` — `Timeout for sending the sticker in seconds.` → `Tidsgräns för att skicka klistermärket, i sekunder.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13744: `component::telegram_bot::services::send_animation::fields::timeout::name` — `Read timeout` → `Lästidsgräns`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13771: `component::telegram_bot::services::send_document::fields::target::description` — `An array of pre-authorized chat IDs to send the document to. If not present, first allowed chat ID is the default.` → `En matris med förgodkända chatt-ID:n som dokumentet ska skickas till. Om den inte anges används det första tillåtna chatt-ID:t.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13772: `component::telegram_bot::services::send_document::fields::target::name` — `Target` → `Mål`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13773: `component::telegram_bot::services::send_document::fields::timeout::description` — `Timeout for sending the document in seconds.` → `Tidsgräns för att skicka dokumentet, i sekunder.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13774: `component::telegram_bot::services::send_document::fields::timeout::name` — `Read timeout` → `Lästidsgräns`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13795: `component::telegram_bot::services::send_location::fields::target::description` — `An array of pre-authorized chat IDs to send the location to. If not present, first allowed chat ID is the default.` → `En matris med förgodkända chatt-ID:n som platsen ska skickas till. Om den inte anges används det första tillåtna chatt-ID:t.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13796: `component::telegram_bot::services::send_location::fields::target::name` — `Target` → `Mål`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13797: `component::telegram_bot::services::send_location::fields::timeout::description` — `Timeout for sending the photo in seconds.` → `Tidsgräns för att skicka fotot, i sekunder.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13798: `component::telegram_bot::services::send_location::fields::timeout::name` — `Read timeout` → `Lästidsgräns`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13815: `component::telegram_bot::services::send_message::fields::target::description` — `An array of pre-authorized chat IDs to send the notification to. If not present, first allowed chat ID is the default.` → `En matris med förgodkända chatt-ID:n som aviseringen ska skickas till. Om den inte anges används det första tillåtna chatt-ID:t.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13816: `component::telegram_bot::services::send_message::fields::target::name` — `Target` → `Mål`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13817: `component::telegram_bot::services::send_message::fields::timeout::description` — `Timeout for sending the message in seconds. Will help with timeout errors (poor Internet connection, etc).` → `Tidsgräns för att skicka meddelandet, i sekunder. Hjälper vid tidsgränsfel (dålig internetanslutning osv.).`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13818: `component::telegram_bot::services::send_message::fields::timeout::name` — `Read timeout` → `Lästidsgräns`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

Uppföljning: verifiera fortfarande RainMachine-appens menyväg `Settings > Weather > Developer` mot enheten. Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; språktexterna är däremot sparade och API-återlästa.

Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; översättningstexterna är sparade och API-återlästa. Referensvärden synkades automatiskt med sina ägare.

## TMX och fortsatt status

TMX: 53776 poster (97 nya och 24 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `15d7fdf39710328c8210e14e1f30adf5921ecf3ca2d62002538c1785aa918ad3`.

Nästa position: **13838**. Core-granskningen fortsätter; omfattningen är inte färdig.
