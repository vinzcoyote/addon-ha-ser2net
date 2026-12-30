## 1.0.2

- Update ser2net from 4.6.4 to [4.6.11](https://github.com/cminyard/ser2net/releases/tag/v4.6.11), including upstream security fixes. Build from verified source with the stable Alpine libraries.
- Use `bashio::app.port` to report the administration port without a deprecation warning.
- Keep existing TCP/RFC2217 settings, serial options and port mappings. No reconfiguration is needed. The service restarts during the update.

### Français

- Passage de ser2net 4.6.4 à [4.6.11](https://github.com/cminyard/ser2net/releases/tag/v4.6.11) avec les correctifs de sécurité du projet. Compilation à partir des sources vérifiées avec les bibliothèques Alpine stables.
- Utilisation de `bashio::app.port` pour afficher le port d’administration sans avertissement.
- Les réglages TCP/RFC2217, les options série et les ports restent inchangés. Le service redémarre pendant la mise à jour. Aucune reconfiguration nécessaire.

## 1.0.1

- Publish a single versioned image for both **AMD64** and **ARM64 (aarch64)**. The 1.0.0 image was ARM64 only.
- Limit the Home Assistant architecture list to these two builds.
- Test serial communication on both architectures before publication.
- Keep the existing serial settings, port mappings and startup scripts. No configuration change is required.

### Français

- L’image 1.0.1 prend en charge **AMD64 et ARM64 (aarch64)**. L’image 1.0.0 était limitée à ARM64.
- Home Assistant affiche uniquement ces deux architectures.
- La communication série est testée sur les deux architectures avant publication.
- Les réglages série, les ports et les scripts de démarrage restent inchangés. Aucune reconfiguration nécessaire.
