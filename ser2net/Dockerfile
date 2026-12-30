ARG HA_BASE=ghcr.io/home-assistant/base:latest@sha256:79952bf1e1155b2b2480898792a3168a133bc4c094ed5c0bf343fc2a0d06f858
FROM ${HA_BASE} AS build
WORKDIR /build
# Upstream release and checksums from GitHub Releases and Alpine's APKBUILD.
RUN apk add --no-cache build-base linux-headers gensio-dev yaml-dev curl
RUN set -eux; \
    curl -fsSL --retry 3 https://github.com/cminyard/ser2net/releases/download/v4.6.11/ser2net-4.6.11.tar.gz -o source.tar.gz; \
    echo '0d941b70b1f52e51f0bf32c346acb211feb4bdbee9bf55001371779a16266539  source.tar.gz' | sha256sum -c -; \
    echo '14d154c9a318235a7cdf4913b7275e7cc301ea6792d3ff1c8b96721750280315a3774932ae45b6e70044e3c6f3cb166f28ea0348d1e857031522e193686686d4  source.tar.gz' | sha512sum -c -; \
    tar -xzf source.tar.gz --strip-components=1; \
    ./configure --prefix=/usr --sysconfdir=/etc --localstatedir=/var; \
    make -j2; \
    install -Dm755 ser2net /out/usr/sbin/ser2net; \
    install -Dm644 ser2net.yaml /out/etc/ser2net/ser2net.yaml; \
    install -Dm644 COPYING /out/usr/share/licenses/ser2net/COPYING

FROM ${HA_BASE}
RUN apk add --no-cache gensio-libs yaml
COPY --from=build /out/ /
RUN ser2net -v 2>&1 | grep -F 'ser2net version 4.6.11'

# Copy root filesystem
COPY rootfs /

WORKDIR /

# Build arguments
ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_DESCRIPTION
ARG BUILD_NAME
ARG BUILD_REF
ARG BUILD_REPOSITORY
ARG BUILD_VERSION

# Labels
LABEL \
    io.hass.name="${BUILD_NAME}" \
    io.hass.description="${BUILD_DESCRIPTION}" \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="addon" \
    io.hass.version=${BUILD_VERSION} \
    maintainer="John Hollowell <jhollowe@johnhollowell.com>" \
    org.opencontainers.image.title="${BUILD_NAME}" \
    org.opencontainers.image.description="${BUILD_DESCRIPTION}" \
    org.opencontainers.image.vendor="jhollowe Home Assistant Addons" \
    org.opencontainers.image.authors="John Hollowell <jhollowe@johnhollowell.com>" \
    org.opencontainers.image.licenses="MIT" \
    org.opencontainers.image.url="https://github.com/${BUILD_REPOSITORY}" \
    org.opencontainers.image.source="https://github.com/${BUILD_REPOSITORY}" \
    org.opencontainers.image.documentation="https://github.com/${BUILD_REPOSITORY}/blob/main/README.md" \
    org.opencontainers.image.created=${BUILD_DATE} \
    org.opencontainers.image.revision=${BUILD_REF} \
    org.opencontainers.image.version=${BUILD_VERSION}
