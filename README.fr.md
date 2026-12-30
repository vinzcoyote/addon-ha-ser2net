# ser2net pour Home Assistant OS

[English](README.md) · **Français** · [vinzcoyote](https://github.com/vinzcoyote)

[![Release](https://img.shields.io/github/v/release/vinzcoyote/addon-ha-ser2net)](https://github.com/vinzcoyote/addon-ha-ser2net/releases)
[![CI](https://github.com/vinzcoyote/addon-ha-ser2net/actions/workflows/ci.yaml/badge.svg)](https://github.com/vinzcoyote/addon-ha-ser2net/actions/workflows/ci.yaml)
[![Dernier commit](https://img.shields.io/github/last-commit/vinzcoyote/addon-ha-ser2net)](https://github.com/vinzcoyote/addon-ha-ser2net/commits/main/)
[![amd64 + aarch64](https://img.shields.io/badge/build-amd64%20%7C%20aarch64-00758f)](.github/workflows/deploy.yaml)
[![MIT](https://img.shields.io/badge/license-MIT-425466)](LICENSE)

**Installez et configurez ser2net depuis l’interface de Home Assistant OS (HAOS), sans ouvrir de terminal ni modifier de fichier YAML.**

Branchez un périphérique série USB sur l’hôte HAOS et utilisez-le depuis une autre machine du réseau local. Dans **ser2net server → Configuration**, sélectionnez le périphérique et enregistrez vos réglages. À chaque démarrage, l’application génère la configuration de ser2net à partir de ces réglages.

### Les sept réglages ajoutés par ce fork

- Choisissez le mode réseau **TCP brut** ou **RFC2217** selon le logiciel client.
- Réglez la vitesse, le nombre de bits de données, la parité, le nombre de bits d’arrêt et le contrôle de flux.
- Activez ou désactivez `no_break`.

### Exemple testé avec Z-Wave JS UI

Pour la clé **Zooz ZST39 LR** du montage ci-dessous, seul le périphérique USB a été sélectionné dans l’application. Tous les autres réglages ont conservé leurs valeurs par défaut, dont le TCP brut sur le port `7000`.

```mermaid
flowchart LR
  A["Zooz ZST39 LR"] <-->|USB| B["Home Assistant OS + ser2net"]
  B <-->|TCP 7000| C["Z-Wave JS UI"]
  C <-->|WebSocket| D["Home Assistant principal"]
```

## Installation sur la machine qui porte la clé USB

[![Ajouter le dépôt à Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fvinzcoyote%2Frepository-edge)

Pour une installation manuelle, utilisez le [dépôt d’applications](https://github.com/vinzcoyote/repository-edge) ci-dessous.

```text
https://github.com/vinzcoyote/repository-edge
```

1. Dans Home Assistant OS, ouvrez **Paramètres → Applications → Installer une application**.
2. Ouvrez **⋮ → Dépôts**, collez l’adresse ci-dessus et cliquez sur **Ajouter**.
3. Repérez **ser2net server** dans **vinzcoyote's Home Assistant Addons [EDGE]** et cliquez sur **Installer**.
4. Dans **Configuration**, sélectionnez le périphérique série et adaptez les réglages au client. Enregistrez puis démarrez l’application. Redémarrez-la après chaque modification.
5. Sur l’autre machine, indiquez au client l’adresse réseau de la machine qui porte la clé et le port de données publié.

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

## Historique et crédits

- Application Home Assistant d’origine créée par [John Hollowell (jhollowe)](https://github.com/jhollowe-addons/addon-ser2net).
- [vinzcoyote · 1.0.0](https://github.com/vinzcoyote/addon-ha-ser2net/releases/tag/v1.0.0) — choix du mode réseau et réglages série dans Home Assistant.
- [vinzcoyote · 1.0.1](https://github.com/vinzcoyote/addon-ha-ser2net/releases/tag/v1.0.1) — image commune à AMD64 et ARM64, testée sur les deux architectures avec un port série virtuel.
- [vinzcoyote · 1.0.2](https://github.com/vinzcoyote/addon-ha-ser2net/releases/tag/v1.0.2) — ser2net 4.6.11 et correction de l’avertissement Bashio au démarrage.
- [Définition des options](ser2net/config.yaml) · [Script de démarrage](ser2net/rootfs/etc/cont-init.d/ser2net.sh) · [Licence MIT](LICENSE)
