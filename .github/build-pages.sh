#!/usr/bin/env bash
set -Eeuo pipefail
src=$(realpath "$1")
out=$2
mkdir "$out"
out=$(realpath "$out")
tar --exclude=./.git --exclude=./.github -C "$src" -cf - . | tar -xf - -C "$out"
name=rust_1.100.1_aarch64.deb
target="$out/pool/aarch64/$name"
test ! -e "$target"
if [ "$#" -eq 3 ]; then cp "$3" "$target"; else curl --fail --location --retry 3 --proto "=https" --proto-redir "=https" -o "$target" "https://github.com/FluxShell/fluxshell-releases/releases/download/rust-1.100.1-android-arm64/$name"; fi
cd "$out"
sha256sum --quiet -c "$src/.github/pool.sha256"
test -z "$(find . -type l -print)"
test "$(du -sb . | cut -f1)" -lt 1000000000
gpgv --keyring "$out/fluxshell-archive-keyring.gpg" --output "$out/Release.verified" dists/stable/InRelease
cmp Release.verified dists/stable/Release
rm Release.verified
gpgv --keyring "$out/fluxshell-archive-keyring.gpg" dists/stable/Release.gpg dists/stable/Release
test -f app-update.json
echo SITE_BUILD_PASS
