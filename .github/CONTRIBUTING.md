# Contributing to ser2net for Home Assistant OS

[vinzcoyote](https://github.com/vinzcoyote) maintains this fork of [John Hollowell’s original add-on](https://github.com/jhollowe-addons/addon-ser2net).

1. Check the [open pull requests](https://github.com/vinzcoyote/addon-ha-ser2net/pulls) for related work.
2. Open a pull request against `vinzcoyote/addon-ha-ser2net` on `main`. Describe the change and how you tested it. Remove credentials, device IDs and private addresses from logs.
3. For changes to serial behavior, describe the protocol and hardware or virtual port used. The CI workflow tests AMD64 and ARM64 with a virtual serial port.
4. Keep the English and French guides in sync when changing user-facing settings. Edit the in-app guide in [ser2net/DOCS.md](../ser2net/DOCS.md).

A version change in `ser2net/config.yaml` on `main` starts the release workflow. Maintainers can find the manual HAOS publication step in [RELEASING.md](../RELEASING.md).
