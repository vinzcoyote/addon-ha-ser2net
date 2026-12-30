# Publishing ser2net for Home Assistant OS

The HAOS catalog is synchronized manually after each stable release.

1. Check that the [Deploy workflow](https://github.com/vinzcoyote/addon-ha-ser2net/actions/workflows/deploy.yaml) published the release and the versioned image for AMD64 and ARM64.
2. Open [Synchroniser ser2net](https://github.com/vinzcoyote/repository-edge/actions/workflows/repository-updater.yaml) in `vinzcoyote/repository-edge`. Select **Run workflow** on `main`.
3. Check that the sync succeeded and that the [catalog version](https://github.com/vinzcoyote/repository-edge/blob/main/ser2net/config.yaml) matches the GitHub release without the leading `v`. Check the image audit when the version changes.

For documentation-only changes to `ser2net/DOCS.md`, run the same sync when `main` matches the current release version. The image audit is skipped when the version stays the same.
