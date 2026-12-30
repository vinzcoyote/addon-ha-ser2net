# ser2net server

[English](https://github.com/vinzcoyote/addon-ha-ser2net/blob/main/README.md) · [Français](https://github.com/vinzcoyote/addon-ha-ser2net/blob/main/README.fr.md)

Plug a USB serial device into a Home Assistant OS host and use it from another machine on your LAN. Set the protocol, speed and serial options in **Home Assistant → ser2net server → Configuration**. The app builds the ser2net configuration at startup.

## Connect the client

Use the **host port** shown in the network settings. For example, if the USB host is `192.0.2.10` and you kept the default mapping, the data endpoint is `192.0.2.10:7000`. Replace the example address with yours.

| Service | Default host port | Internal port |
| --- | --- | --- |
| Serial data | **7000** | 12345/tcp |
| Administration | 7001 | 12346/tcp |

Keep both ports on a trusted network. The generated configuration provides no authentication or encryption. Never forward these ports to the Internet.

## Configuration reference

| Option | Default | Purpose or values |
| --- | --- | --- |
| `serial_device` | `/dev/ttyACM0` | Select the local serial device. |
| `network_mode` | `tcp` | Use raw `tcp` for a byte stream or `rfc2217` for a client that negotiates serial settings over Telnet. |
| `baudrate` | `115200` | 9600, 19200, 38400, 57600, 115200 bit/s |
| `data_bits` | `8` | 5, 6, 7 or 8 bits |
| `parity` | `none` | `none`, `even` or `odd` |
| `stop_bits` | `1` | 1 or 2 stop bits |
| `flow_control` | `none` | `none`, `rtscts` (hardware) or `xonxoff` (software) |
| `no_break` | `true` | Adds `nobreak` to the serial connector. |
| `max_connections` | `1` | Maximum simultaneous clients. Keep 1 for a dedicated controller. |
| `enable_admin_interface` | `true` | Enables the separate administration port. Disable it if unused. |

The startup script always adds `local` to ignore modem control lines.

## Zooz ZST39 LR + Z-Wave JS UI

The maintainer uses a Raspberry Pi running Home Assistant OS as the USB host. Z-Wave JS UI runs on the primary Home Assistant instance. The setup has continued working across Home Assistant Core updates.

**Tested on a Raspberry Pi (ARM64).** The maintainer upgraded from 1.0.0 to 1.0.1 and then to 1.0.2. With 1.0.2, the startup log showed ser2net 4.6.11 and the administration port (7001/tcp) without the Bashio deprecation warning. The Z-Wave devices responded normally through Z-Wave JS UI over raw TCP. On AMD64, automated tests verified communication with a virtual serial port.

Only `serial_device` differs from the defaults in this setup. Select your Zooz stick under `/dev/serial/by-id/`. The remaining settings are shown below.

```yaml
network_mode: tcp
baudrate: 115200
data_bits: 8
parity: none
stop_bits: 1
flow_control: none
no_break: true
max_connections: 1
enable_admin_interface: true
```

This produces `115200N81,local,nobreak`. Other devices may require different settings.

### Z-Wave JS UI · Serial Port

In **Serial Port**, enter the following address for raw TCP with the default data port.

```text
tcp://<HAOS_IP>:7000
```

Replace `<HAOS_IP>` (including the angle brackets) with the LAN IP address of the **Home Assistant OS host running ser2net** and connected to the USB stick. If you changed the published data port, replace `7000` with that port.

## Troubleshooting

- **No connection** — Check the app log, the USB host address and the published data port.
- **Connected but no reply** — Check TCP versus RFC2217 on both ends, then speed, parity and flow control.
- **Device busy** — Stop any other service using the USB device. With one connection allowed, disconnect the previous client before retrying.

---

Branchez un périphérique série USB sur une machine sous Home Assistant OS et utilisez-le depuis une autre machine du réseau local. Choisissez le protocole, la vitesse et les paramètres série dans **Home Assistant → ser2net server → Configuration**. L’application génère la configuration de ser2net au démarrage.

## Connexion du client

Utilisez le **port de l’hôte** affiché dans les réglages réseau. Par exemple, si la machine qui porte la clé a pour adresse `192.0.2.10` et que vous avez gardé les ports par défaut, le point de connexion est `192.0.2.10:7000`. Remplacez cette adresse d’exemple par la vôtre.

| Service | Port de l’hôte par défaut | Port interne |
| --- | --- | --- |
| Données série | **7000** | 12345/tcp |
| Administration | 7001 | 12346/tcp |

Réservez ces ports à un réseau de confiance. La configuration générée ne prévoit ni authentification ni chiffrement. N’exposez jamais ces ports sur Internet.

## Réglages disponibles

| Option | Par défaut | Rôle ou valeurs possibles |
| --- | --- | --- |
| `serial_device` | `/dev/ttyACM0` | Sélectionnez le périphérique série local. |
| `network_mode` | `tcp` | Choisissez `tcp` pour un flux brut ou `rfc2217` pour un client qui négocie les paramètres série via Telnet. |
| `baudrate` | `115200` | 9600, 19200, 38400, 57600, 115200 bit/s |
| `data_bits` | `8` | 5, 6, 7 ou 8 bits |
| `parity` | `none` | `none` (aucune), `even` (paire) ou `odd` (impaire) |
| `stop_bits` | `1` | 1 ou 2 bits d’arrêt |
| `flow_control` | `none` | `none`, `rtscts` (matériel) ou `xonxoff` (logiciel) |
| `no_break` | `true` | Ajoute `nobreak` aux paramètres du port série. |
| `max_connections` | `1` | Nombre maximal de clients simultanés. Gardez 1 pour un contrôleur dédié. |
| `enable_admin_interface` | `true` | Active le port d’administration séparé. Désactivez-le si vous ne l’utilisez pas. |

Le script de démarrage ajoute systématiquement `local` pour ignorer les lignes de contrôle du modem.

## Zooz ZST39 LR + Z-Wave JS UI

Le mainteneur utilise un Raspberry Pi sous Home Assistant OS pour héberger la clé. Z-Wave JS UI tourne sur l’instance Home Assistant principale. Cette installation a continué à fonctionner au fil des mises à jour de Home Assistant Core.

**Test sur Raspberry Pi (ARM64).** Le mainteneur est passé de la version 1.0.0 à la 1.0.1, puis à la 1.0.2. Avec la 1.0.2, le journal de démarrage a affiché ser2net 4.6.11 et le port d’administration (7001/tcp) sans l’avertissement de dépréciation de Bashio. Les périphériques Z-Wave ont répondu normalement via Z-Wave JS UI en TCP brut. Sur AMD64, les tests automatisés ont vérifié la communication avec un port série virtuel.

Dans cette installation, seul `serial_device` diffère des valeurs par défaut. Sélectionnez votre clé Zooz sous `/dev/serial/by-id/`. Les autres réglages figurent ci-dessous.

```yaml
network_mode: tcp
baudrate: 115200
data_bits: 8
parity: none
stop_bits: 1
flow_control: none
no_break: true
max_connections: 1
enable_admin_interface: true
```

Le résultat est `115200N81,local,nobreak`. D’autres périphériques peuvent nécessiter des réglages différents.

### Z-Wave JS UI · Serial Port

Dans le champ **Serial Port**, saisissez l’adresse suivante pour utiliser le TCP brut avec le port de données par défaut.

```text
tcp://<IP_DU_HAOS>:7000
```

Remplacez `<IP_DU_HAOS>` (chevrons compris) par l’adresse IP locale de **l’hôte Home Assistant OS qui exécute ser2net** et auquel la clé USB est branchée. Si vous avez modifié le port de données publié, remplacez `7000` par ce port.

## Dépannage

- **Connexion impossible** — Vérifiez le journal de l’application, l’adresse de la machine qui porte la clé et le port de données publié.
- **Connexion établie mais aucune réponse** — Vérifiez le mode TCP ou RFC2217 des deux côtés, puis la vitesse, la parité et le contrôle de flux.
- **Périphérique occupé** — Arrêtez tout autre service utilisant la clé. Si une seule connexion est autorisée, déconnectez le client précédent avant de réessayer.
