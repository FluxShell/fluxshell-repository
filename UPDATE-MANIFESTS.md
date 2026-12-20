# FluxShell Update Manifests

Official base URL: `https://fluxshell.github.io/fluxshell-repository/`

## Channels

- `alpha` — prerelease builds (current Android `0.1.0-alpha.4.5.4`, Windows `0.1.0-alpha.8.4`).
- `stable` — stable builds only. Currently `available: false` for both Android and Windows (no stable release yet). Stable manifests never point to prerelease builds.

## Android (backward compatible)

- `app-update.json` — legacy endpoint read by FluxShell Android `FluxUpdater` (`MANIFEST` constant). Kept in schema 1 (`schema`, `packageName`, `channel: "alpha"`, `versionCode`, `versionName`, `size`, `sha256`, `notes`); updated to versionCode 29 / `0.1.0-alpha.4.5.4`. Legacy manifests without `schema`/`packageName` are still parsed by the app for update checks but cannot authorize an update.
- `app-update-alpha.json` — explicit alpha channel manifest (same content as the legacy endpoint).
- `app-update-stable.json` — stable channel manifest (`channel: "stable"`, `available: false`, no release yet).
- The APK URL is `https://github.com/FluxShell/fluxshell-releases/releases/download/v<versionName>/FluxShell-<versionName>-arm64.apk`, signed with the existing FluxShell certificate; the app verifies size, SHA-256, package name, versionCode/versionName and signing certificate before offering installation.
- F-Droid builds (`-PfluxshellFdroid=true`) disable in-app self-update (`FLUX_SELF_UPDATE=false`) and never download APKs; manifest distribution does not affect F-Droid compliance.

## Windows Desktop

- `desktop-update-alpha.json` — alpha channel manifest (schema 1, `product: "FluxShell.Desktop"`, `channel`, `available`, `version`, `url`, `releaseUrl`, `sha256`, `size`, `notes`).
- `desktop-update-stable.json` — stable channel (`available: false`).
- `desktop-update.json` — alias of the alpha manifest.
- Desktop `UpdateService` fetches manifests only over HTTPS from the official prefix without redirects, validates every field and the official release URL, compares versions (stable > prerelease), verifies downloaded installer size and SHA-256, and never installs automatically. Downloaded installers are stored in `%LOCALAPPDATA%\FluxShell\updates`; launching the installer requires a separate user click. Alpha installers are not Authenticode-signed; SHA-256 is verified.

## Index

`update-channels.json` lists active channels and manifest paths for website and clients.
