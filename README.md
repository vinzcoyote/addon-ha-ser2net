# ser2net for Home Assistant OS

**English** · [Français](README.fr.md) · [vinzcoyote](https://github.com/vinzcoyote)

[![Release](https://img.shields.io/github/v/release/vinzcoyote/addon-ha-ser2net)](https://github.com/vinzcoyote/addon-ha-ser2net/releases)
[![CI](https://github.com/vinzcoyote/addon-ha-ser2net/actions/workflows/ci.yaml/badge.svg)](https://github.com/vinzcoyote/addon-ha-ser2net/actions/workflows/ci.yaml)
[![Last commit](https://img.shields.io/github/last-commit/vinzcoyote/addon-ha-ser2net)](https://github.com/vinzcoyote/addon-ha-ser2net/commits/main/)
[![amd64 + aarch64](https://img.shields.io/badge/build-amd64%20%7C%20aarch64-00758f)](.github/workflows/deploy.yaml)
[![MIT](https://img.shields.io/badge/license-MIT-425466)](LICENSE)

**Install and configure ser2net from the Home Assistant OS (HAOS) interface without opening a terminal or editing YAML files.**

Plug a USB serial device into the HAOS host and use it from another machine on your local network. In **ser2net server → Configuration**, select the device and save your settings. Each time the app starts, it generates the ser2net configuration from those settings.

### Seven settings added by this fork

- Choose **raw TCP** or **RFC2217** to match your client software.
- Set the baud rate, data bits, parity, stop bits and flow control.
- Turn `no_break` on or off.

### Tested setup with Z-Wave JS UI

For the **Zooz ZST39 LR** shown below, selecting the USB device was the only change needed in the app. All other settings kept their default values, including raw TCP on port `7000`.

```mermaid
flowchart LR
  A["Zooz ZST39 LR"] <-->|USB| B["Home Assistant OS + ser2net"]
  B <-->|TCP 7000| C["Z-Wave JS UI"]
  C <-->|WebSocket| D["Primary Home Assistant"]
```

## Install on the machine with the USB device

[![Add the repository to Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fvinzcoyote%2Frepository-edge)

For manual installation, use the [app repository](https://github.com/vinzcoyote/repository-edge) below.

```text
https://github.com/vinzcoyote/repository-edge
```

1. In Home Assistant OS, open **Settings → Apps → Install app**.
2. Open **⋮ → Repositories**, paste the URL above and select **Add**.
3. Find **ser2net server** under **vinzcoyote's Home Assistant Addons [EDGE]** and select **Install**.
4. Open **Configuration**, select the serial device and match the settings to your client. Save, then start the app. Restart it after changing options.
5. On the other machine, connect to the LAN address of the USB host and its published data port.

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

## Project history and credits

- Original Home Assistant app by [John Hollowell (jhollowe)](https://github.com/jhollowe-addons/addon-ser2net).
- [vinzcoyote · 1.0.0](https://github.com/vinzcoyote/addon-ha-ser2net/releases/tag/v1.0.0) — configurable network mode and serial parameters in Home Assistant.
- [vinzcoyote · 1.0.1](https://github.com/vinzcoyote/addon-ha-ser2net/releases/tag/v1.0.1) — one image for AMD64 and ARM64, tested on both architectures with a virtual serial port.
- [vinzcoyote · 1.0.2](https://github.com/vinzcoyote/addon-ha-ser2net/releases/tag/v1.0.2) — ser2net 4.6.11 and a fix for the Bashio startup warning.
- [Option definitions](ser2net/config.yaml) · [Startup script](ser2net/rootfs/etc/cont-init.d/ser2net.sh) · [MIT license](LICENSE)
