<p align="center">
  <img src="custom_components/yamaha_srx40a/brand/logo.png" alt="Yamaha TRUE X-BAR 40A" width="420">
</p>

# Yamaha TRUE X-BAR 40A / SR-X40A

**Deutsch** · [English](#english)

[![HACS Default](https://img.shields.io/badge/HACS-Default-41BDF5.svg)](https://hacs.xyz)
[![Validate](https://github.com/SpaceRichard/ha-yamaha-srx40a/actions/workflows/validate.yaml/badge.svg)](https://github.com/SpaceRichard/ha-yamaha-srx40a/actions/workflows/validate.yaml)

Schlanke, lokale Home-Assistant-Integration **nur für die Yamaha TRUE X-BAR 40A (Modell SR-X40A)**, inklusive der
kabellosen Surround-Lautsprecher und des Subwoofers. Keine Cloud, keine YAML-Konfiguration, Einrichtung über die
Oberfläche.

> **Wichtig:** Für die Verbindung braucht die Integration ein Client-Zertifikat, das **nicht mitgeliefert wird**.
> Siehe [Das Client-Zertifikat](#das-client-zertifikat).

## Funktionen

- **Media Player:** Ein- und Ausschalten, Lautstärke (0 bis 100), Stumm, Quelle (TV, HDMI, Bluetooth),
  Wiedergabestatus, Titel und Interpret (soweit die Soundbar sie meldet)
- **Klangprogramm:** Standard, Stereo, Movie, Game, All Mode
- **Clear Voice** und **Bass Extension** (Schalter)
- **Subwoofer**, **Surround links**, **Surround rechts** (Regler, -10 bis 10)
- **Infos:** Ist der Subwoofer bzw. Surround-Lautsprecher verbunden? Modell, Firmware und WLAN-Signal als Attribute
- Neu konfigurieren (IP-Adresse ändern) und Diagnose-Download (IP-Adressen und Kennungen geschwärzt)

Alles läuft lokal. Aktualisiert wird alle 15 Sekunden, nach einem Befehl zusätzlich kurz danach.

## Voraussetzungen

- Home Assistant **2025.6** oder neuer (Logo und Icon werden ab **2026.3** angezeigt)
- Soundbar im selben Netzwerk, am besten mit fester IP (DHCP-Reservierung)
- Von Home Assistant aus erreichbar: Port **443** (HTTPS) und Port **49152** (UPnP). Bei getrennten Netzen/VLANs
  die Firewall prüfen
- Das Client-Zertifikat, siehe unten

Getestet mit einer SR-X40A, Firmware `1.8.010000`. Andere Modelle und Firmware-Stände sind nicht geprüft.

## Installation

### Über den Marketplace / HACS (empfohlen)

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=SpaceRichard&repository=ha-yamaha-srx40a&category=integration)

Oder manuell:

1. In Home Assistant den **Marketplace** öffnen (je nach Version heißt der Eintrag **HACS**).
2. Nach **Yamaha TRUE X-BAR 40A** suchen und öffnen.
3. **Herunterladen** wählen.
4. **Home Assistant neu starten** (Einstellungen → System → Neustart).

Die Integration ist in der Standardliste von HACS enthalten, ein eigenes Repository muss dafür nicht hinzugefügt werden.
Danach die Integration einrichten, das Client-Zertifikat steht im nächsten Abschnitt.

### Optional: als benutzerdefiniertes Repository

Nur nötig, wenn die Integration in der Suche noch nicht auftaucht oder du eine neuere Version direkt aus GitHub testen
möchtest:

1. **Marketplace / HACS** öffnen → oben rechts **⋮** → **Benutzerdefinierte Repositories**.
2. `https://github.com/SpaceRichard/ha-yamaha-srx40a` eintragen, Kategorie **Integration**, auf *Hinzufügen* klicken.
3. Die Integration wie oben herunterladen und Home Assistant neu starten.

### Manuell

1. Den Ordner `custom_components/yamaha_srx40a` aus diesem Repository in das Verzeichnis `config/custom_components/`
   deiner Home-Assistant-Installation kopieren (inklusive der Unterordner `brand` und `translations`).
2. Home Assistant neu starten.

## Das Client-Zertifikat

Die Soundbar nimmt Befehle auf Port 443 nur von Clients an, die sich mit einem Zertifikat ausweisen (mutual TLS). Die
Yamaha-App nutzt dafür ein festes Client-Zertifikat, und die Integration braucht dasselbe.

Das Zertifikat gehört weder diesem Projekt noch dem Autor und wird deshalb **nicht mitgeliefert**. Es liegt öffentlich im
Repository des Projekts, das die Soundbar zuerst per Reverse Engineering erschlossen hat:

**https://github.com/osk2/yamaha-soundbar**

Dort liegt die Datei `client.pem` im Ordner `custom_components/yamaha_soundbar/`. Der Ort kann sich ändern. Falls du sie
dort nicht findest, helfen die Forks und Diskussionen in diesem Repository. Die Datei enthält **Zertifikat und privaten
Schlüssel zusammen** (zwei `BEGIN`-Blöcke).

**Variante 1: Die Einrichtung lädt es für dich.** Fehlt das Zertifikat beim Hinzufügen der Integration, zeigt Home
Assistant den Schritt **Client-Zertifikat**. Mit **Zertifikat laden** wird die Datei aus dem Repository oben geladen und
als `yamaha_srx40a_client.pem` im Konfigurationsordner gespeichert (nur für den Besitzer lesbar). Dafür braucht Home
Assistant Internetzugang. Lade es nur, wenn du damit einverstanden bist.

**Variante 2: Selbst ablegen.** `client.pem` herunterladen und als **`yamaha_srx40a_client.pem`** in den
Home-Assistant-Konfigurationsordner legen, direkt neben die `configuration.yaml` (zum Beispiel über die Samba-Freigabe
oder das Add-on *File editor*).

Gesucht wird der Reihe nach: `<Konfigurationsordner>/yamaha_srx40a_client.pem` (empfohlen, bleibt bei Updates erhalten),
dann `custom_components/yamaha_srx40a/client.pem` (wird bei Updates überschrieben).

**Sicherheit und Recht:** Das Zertifikat ist das gemeinsame Zertifikat der Yamaha-App und öffentlich bekannt. Es schützt
die Soundbar also nicht vor Geräten im selben Netz. Nutze es nur für **deine eigene** Soundbar in **deinem eigenen**
Netzwerk, lade die Datei nie in ein öffentliches Repository hoch (die `.gitignore` schließt `*.pem` aus) und teile sie
nicht in Backups.

## Einrichtung

1. **Einstellungen → Geräte & Dienste → Integration hinzufügen**, nach **Yamaha TRUE X-BAR 40A** suchen.
2. **IP-Adresse** der Soundbar eintragen, bei fehlendem Zertifikat den Schritt oben ausführen.

Die Soundbar darf dabei ausgeschaltet sein, sie antwortet im Netzwerk-Standby weiter.
**IP-Adresse später ändern:** Beim Eintrag das Menü (drei Punkte) und **Neu konfigurieren** wählen.

**Option** (*Konfigurieren* am Eintrag): *Einfache Zusatz-Entities* (standardmäßig aus) legt zusätzlich einen Schalter
**An/Aus**, einen Regler **Lautstärke** und eine Auswahl **Quelle** an. Der Media Player kann das schon selbst, die
Zusatz-Entities sind für Dashboard-Listen und Automationen gedacht. Wird die Option ausgeschaltet, werden sie beim
nächsten Laden entfernt.

## Entities

| Entity | Typ |
| --- | --- |
| *Gerätename* | Media Player (An/Aus, Lautstärke, Stumm, Quelle, Wiedergabe) |
| Clear Voice, Bass Extension | Schalter |
| Klangprogramm | Auswahl |
| Subwoofer, Surround links, Surround rechts | Regler (-10 bis 10) |
| Subwoofer / Surround links / Surround rechts verbunden | Binärsensor (Diagnose) |
| An/Aus, Lautstärke, Quelle *(Option)* | Schalter, Regler, Auswahl |

Home Assistant sortiert die Entities auf der Geräteseite selbst. Eine feste Reihenfolge gelingt mit einer Dashboard-Karte.
Die Entity-IDs hängen vom Gerätenamen ab (`xxxxxx` steht für dessen Endung) und müssen angepasst werden:

```yaml
type: vertical-stack
cards:
  - type: media-control
    entity: media_player.yamaha_sr_x40a_xxxxxx
  - type: entities
    show_header_toggle: false
    entities:
      - switch.yamaha_sr_x40a_xxxxxx_clear_voice
      - select.yamaha_sr_x40a_xxxxxx_klangprogramm
      - switch.yamaha_sr_x40a_xxxxxx_bass_extension
      - number.yamaha_sr_x40a_xxxxxx_subwoofer
      - number.yamaha_sr_x40a_xxxxxx_surround_links
      - number.yamaha_sr_x40a_xxxxxx_surround_rechts
```

## Wie es funktioniert

**1. HTTPS mit Client-Zertifikat (Port 443):** Anfragen der Form
`https://<IP>/lp.asp?dst=linkplay.adk&iface=linkplay.adk&obj=<Objekt>&method=<Methode>&payload=<JSON>`, abgeleitet aus
dem Datenverkehr der Yamaha-App. Objekte sind `/qti/iotsys/soundSetting` (Ein-Schalter `setPowerSaving`, Quelle
`setSoundPath`, Klangprogramm, Clear Voice, Bass Extension) und `/qti/iotsys/allplay` (Subwoofer, Surround-Pegel).
Der Ein-Schalter heißt bei dieser Soundbar `powerSaving` (`true` bedeutet eingeschaltet).

**2. UPnP (Port 49152, unverschlüsselt):** Hauptlautstärke und Stumm (`RenderingControl`) sowie Wiedergabestatus und
Titel (`AVTransport`). Fällt UPnP aus, bleiben die Einstellungen aus Weg 1 nutzbar.

Nach einem Befehl meldet die Soundbar kurz noch den alten Zustand. Die Integration zeigt den neuen Wert sofort an und
liest nach 2 Sekunden neu (nach An/Aus nach 5 Sekunden, weil sich die Funk-Lautsprecher erst verbinden).

## Bekannte Einschränkungen

- Nur SR-X40A, getestet mit Firmware `1.8.010000`
- Nur die fünf beobachteten Klangprogramme; kein Nachtmodus, keine Transport-Tasten, kein `play_media`
- Abfrage alle 15 Sekunden statt Ereignissen: Änderungen per Fernbedienung oder App erscheinen mit bis zu 15 Sekunden
  Verzögerung
- Titel und Interpret nur, wenn die Soundbar sie meldet (bei TV oder HDMI normalerweise nicht)
- Ändert Yamaha das Verfahren mit einem Firmware-Update, kann die Steuerung ausfallen

## Fehlersuche

| Meldung / Symptom | Abhilfe |
| --- | --- |
| „Client-Zertifikat nicht gefunden“ | Datei als `yamaha_srx40a_client.pem` in den Konfigurationsordner legen |
| „Client-Zertifikat konnte nicht gelesen werden“ | Die Datei muss Zertifikat **und** privaten Schlüssel enthalten, vollständig neu laden |
| „Keine Verbindung zur Soundbar“ | IP-Adresse, Strom und Port 443 prüfen, bei VLANs die Firewall |
| Lautstärke und Wiedergabe fehlen, Klangeinstellungen gehen | Port 49152 (UPnP) ist nicht erreichbar |
| IP-Adresse hat sich geändert | Beim Eintrag **Neu konfigurieren** wählen |

Für eine Fehlermeldung hilft **Diagnose herunterladen** am Gerät (IP-Adressen, Kennungen und Titel sind geschwärzt) und
das Debug-Protokoll:

```yaml
logger:
  default: warning
  logs:
    custom_components.yamaha_srx40a: debug
```

Bitte die Firmware-Version der Soundbar angeben (steht in den Geräteinformationen).

**Aktualisieren:** In HACS aktualisieren und neu starten, das Zertifikat im Konfigurationsordner bleibt erhalten.
**Entfernen:** Integration löschen, in HACS deinstallieren, neu starten, danach `yamaha_srx40a_client.pem` löschen.

## Haftungsausschluss

Privates Projekt ohne Verbindung zur Yamaha Corporation. Yamaha, TRUE X-BAR und SR-X40A sind Marken ihrer Inhaber; das
Logo ist eine einfache Textgrafik, kein offizielles Logo. Nutzung auf eigene Verantwortung, die Schnittstelle ist nicht
offiziell dokumentiert. Das Client-Zertifikat stammt nicht von diesem Projekt. Lizenz des Codes: [MIT](LICENSE).

---

# English

[Deutsch](#yamaha-true-x-bar-40a--sr-x40a) · **English**

A lean, local Home Assistant integration **only for the Yamaha TRUE X-BAR 40A (model SR-X40A)**, including its wireless
surround speakers and subwoofer. No cloud, no YAML configuration, set up through the UI.

> **Important:** The integration needs a client certificate to talk to the soundbar. It is **not bundled**.
> See [The client certificate](#the-client-certificate).

## Features

- **Media player:** power, volume (0 to 100), mute, source (TV, HDMI, Bluetooth), playback state, title and artist
  (as far as the soundbar reports them)
- **Sound program:** Standard, Stereo, Movie, Game, All Mode
- **Clear Voice** and **Bass Extension** (switches)
- **Subwoofer**, **Surround left**, **Surround right** (sliders, -10 to 10)
- **Info:** is the subwoofer / each surround speaker connected? Model, firmware and Wi-Fi signal as attributes
- Reconfigure (change the IP address) and diagnostics download (IP addresses and identifiers redacted)

Everything runs locally. The state is polled every 15 seconds and once more shortly after each command.

## Requirements

- Home Assistant **2025.6** or newer (logo and icon are shown from **2026.3** on)
- Soundbar on the same network, ideally with a fixed IP (DHCP reservation)
- Reachable from Home Assistant: port **443** (HTTPS) and port **49152** (UPnP). With separate networks/VLANs, check
  your firewall
- The client certificate, see below

Tested with an SR-X40A, firmware `1.8.010000`. Other models and firmware versions have not been checked.

## Installation

### Via the Marketplace / HACS (recommended)

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=SpaceRichard&repository=ha-yamaha-srx40a&category=integration)

Or manually:

1. In Home Assistant, open the **Marketplace** (depending on your version the entry is called **HACS**).
2. Search for **Yamaha TRUE X-BAR 40A** and open it.
3. Choose **Download**.
4. **Restart Home Assistant** (Settings → System → Restart).

The integration is part of the HACS default list, so you do not need to add a repository of your own.
Then set up the integration; the client certificate is described in the next section.

### Optional: as a custom repository

Only needed if the integration does not show up in the search yet, or if you want to test a newer version straight from
GitHub:

1. Open **Marketplace / HACS** → **⋮** at the top right → **Custom repositories**.
2. Enter `https://github.com/SpaceRichard/ha-yamaha-srx40a`, category **Integration**, click *Add*.
3. Download the integration as above and restart Home Assistant.

### Manual

1. Copy the folder `custom_components/yamaha_srx40a` from this repository into the `config/custom_components/`
   directory of your Home Assistant installation (including the subfolders `brand` and `translations`).
2. Restart Home Assistant.

## The client certificate

The soundbar only accepts commands on port 443 from clients that identify themselves with a certificate (mutual TLS).
The Yamaha app uses a fixed client certificate, and the integration needs the same one.

The certificate belongs neither to this project nor to its author, so it is **not bundled**. It is publicly available in
the repository of the project that first reverse engineered the soundbar:

**https://github.com/osk2/yamaha-soundbar**

The file `client.pem` is located there in the folder `custom_components/yamaha_soundbar/`. The location may change; if
you cannot find it, the forks and discussions of that repository help. The file contains **the certificate and the
private key together** (two `BEGIN` blocks).

**Option 1: The setup downloads it for you.** If the certificate is missing when you add the integration, Home
Assistant shows the step **Client certificate**. **Download certificate** fetches the file from the repository above and
saves it as `yamaha_srx40a_client.pem` in your configuration folder (readable by the owner only). Home Assistant needs
internet access for this. Only do it if you are fine with that.

**Option 2: Place it yourself.** Download `client.pem` and save it as **`yamaha_srx40a_client.pem`** in your Home
Assistant configuration folder, right next to `configuration.yaml` (for example via the Samba share or the *File editor*
add-on).

The integration looks, in this order, at `<configuration folder>/yamaha_srx40a_client.pem` (recommended, survives
updates), then `custom_components/yamaha_srx40a/client.pem` (overwritten by updates).

**Security and legal:** This is the Yamaha app's shared certificate and it is public. It does not protect the soundbar
from devices on the same network. Use it only for **your own** soundbar in **your own** network, never upload the file
to a public repository (the `.gitignore` excludes `*.pem`), and do not include it in backups you share.

## Setup

1. **Settings → Devices & services → Add integration**, search for **Yamaha TRUE X-BAR 40A**.
2. Enter the soundbar's **IP address**; if the certificate is missing, complete the step above.

The soundbar may be switched off, it keeps answering in network standby.
**Changing the IP address later:** open the menu (three dots) of the entry and choose **Reconfigure**.

**Option** (*Configure* on the entry): *Simple extra entities* (off by default) additionally creates a **Power** switch,
a **Volume** slider and a **Source** select. The media player already provides this; the extra entities are meant for
dashboard lists and automations. If the option is switched off, they are removed on the next load.

## Entities

| Entity | Type |
| --- | --- |
| *Device name* | Media player (power, volume, mute, source, playback) |
| Clear Voice, Bass Extension | Switch |
| Sound program | Select |
| Subwoofer, Surround left, Surround right | Number (-10 to 10) |
| Subwoofer / Surround left / Surround right connected | Binary sensor (diagnostic) |
| Power, Volume, Source *(option)* | Switch, number, select |

Home Assistant sorts the entities on the device page itself. A fixed order is possible with a dashboard card. The
entity IDs depend on the device name (`xxxxxx` stands for its suffix) and must be adapted:

```yaml
type: vertical-stack
cards:
  - type: media-control
    entity: media_player.yamaha_sr_x40a_xxxxxx
  - type: entities
    show_header_toggle: false
    entities:
      - switch.yamaha_sr_x40a_xxxxxx_clear_voice
      - select.yamaha_sr_x40a_xxxxxx_sound_program
      - switch.yamaha_sr_x40a_xxxxxx_bass_extension
      - number.yamaha_sr_x40a_xxxxxx_subwoofer
      - number.yamaha_sr_x40a_xxxxxx_surround_left
      - number.yamaha_sr_x40a_xxxxxx_surround_right
```

## How it works

**1. HTTPS with a client certificate (port 443):** requests of the form
`https://<IP>/lp.asp?dst=linkplay.adk&iface=linkplay.adk&obj=<object>&method=<method>&payload=<JSON>`, derived from the
Yamaha app's network traffic. The objects are `/qti/iotsys/soundSetting` (power `setPowerSaving`, source
`setSoundPath`, sound program, Clear Voice, Bass Extension) and `/qti/iotsys/allplay` (subwoofer, surround levels).
On this soundbar the power switch is called `powerSaving` (`true` means on).

**2. UPnP (port 49152, unencrypted):** main volume and mute (`RenderingControl`) as well as playback state and title
(`AVTransport`). If UPnP is unavailable, the settings from path 1 keep working.

After a command the soundbar briefly still reports the old state. The integration shows the new value immediately and
reads again after 2 seconds (5 seconds after power on/off, because the wireless speakers need time to connect).

## Known limitations

- SR-X40A only, tested with firmware `1.8.010000`
- Only the five observed sound programs; no night mode, no transport buttons, no `play_media`
- Polling every 15 seconds instead of events: changes made with the remote or app appear with up to 15 seconds delay
- Title and artist only if the soundbar reports them (normally not with TV or HDMI)
- If Yamaha changes the procedure in a firmware update, control may stop working

## Troubleshooting

| Message / symptom | Remedy |
| --- | --- |
| "Client certificate not found" | Save the file as `yamaha_srx40a_client.pem` in the configuration folder |
| "The client certificate could not be read" | The file must contain the certificate **and** the private key; download it again completely |
| "Cannot connect to the soundbar" | Check IP address, power and port 443; with VLANs, the firewall |
| Volume and playback missing, sound settings work | Port 49152 (UPnP) is not reachable |
| The IP address changed | Choose **Reconfigure** on the entry |

For a bug report, use **Download diagnostics** on the device (IP addresses, identifiers and titles are redacted) and the
debug log:

```yaml
logger:
  default: warning
  logs:
    custom_components.yamaha_srx40a: debug
```

Please include the soundbar's firmware version (shown in the device information).

**Updating:** update in HACS and restart; the certificate in the configuration folder is kept.
**Removing:** delete the integration, uninstall in HACS, restart, then delete `yamaha_srx40a_client.pem`.

## Disclaimer

Private project, not affiliated with Yamaha Corporation. Yamaha, TRUE X-BAR and SR-X40A are trademarks of their
respective owners; the logo is a simple text graphic, not an official logo. Use at your own risk, the interface is not
officially documented. The client certificate does not come from this project. License of the code: [MIT](LICENSE).
