#!/usr/bin/env bash
# Install the reviewed unified source, reusing the published Kalibr environment.
set -euo pipefail
[[ "$EUID" -ne 0 ]] || { echo 'Run as a normal user; enter the sudo password when prompted.'; exit 1; }
SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CACHE="$HOME/Downloads/Ego-headband-calibration-20261115"
mkdir -p "$CACHE"
sudo apt-get update
sudo apt-get install -y curl unzip python3
fetch() {
  curl --fail --location --retry 5 --retry-all-errors --retry-delay 3 \
    --connect-timeout 20 --speed-limit 1024 --speed-time 60 "$@"
}
BASE='https://github.com/EgoOneLabs/Ego-Calib-Tools/releases/download'
RAW='https://raw.githubusercontent.com/EgoOneLabs/Ego-Capture/main/docs/downloads'
cd "$CACHE"
for NAME in headband-calibration.zip headband-calibration.zip.sha256; do
  if [[ "$SOURCE_DIR" != "$CACHE" && -s "$SOURCE_DIR/$NAME" ]]; then
    cp -- "$SOURCE_DIR/$NAME" "$CACHE/$NAME"
  elif [[ ! -s "$CACHE/$NAME" ]]; then
    fetch --output "$NAME.partial" "$RAW/$NAME"
    mv -- "$NAME.partial" "$NAME"
  fi
done
sha256sum -c headband-calibration.zip.sha256
unzip -oq headband-calibration.zip camera.run
bash camera.run --check
D=(docker)
if command -v docker >/dev/null; then
  if ! docker info >/dev/null 2>&1; then sudo -v; D=(sudo -n docker); fi
  if "${D[@]}" container inspect kalibr >/dev/null 2>&1 ||
     "${D[@]}" container inspect ego-camera-kalibr >/dev/null 2>&1 ||
     "${D[@]}" image inspect kalibr:noetic >/dev/null 2>&1; then
    exec bash camera.run
  fi
fi
for NUMBER in {000..008}; do
  NAME="camera.zip.part-$NUMBER"; EXPECTED=209715200
  [[ "$NUMBER" != 008 ]] || EXPECTED=125244339
  CURRENT=0; [[ ! -f "$NAME" ]] || CURRENT="$(stat -c %s "$NAME")"
  if [[ "$CURRENT" == "$EXPECTED" ]]; then echo "Already downloaded, skipping: $NAME"; continue; fi
  if (( CURRENT > EXPECTED )); then echo "Unexpected part size; check: $CACHE/$NAME"; exit 1; fi
  fetch --continue-at - --output "$NAME" "$BASE/camera-easy-v1/$NAME"
  test "$(stat -c %s "$NAME")" -eq "$EXPECTED"
done
fetch --output camera.zip.sha256 "$BASE/camera-easy-v1/camera.zip.sha256"
if ! sha256sum -c camera.zip.sha256 >/dev/null 2>&1; then
  cat camera.zip.part-00{0..8} > camera.zip.partial
  mv -- camera.zip.partial camera.zip
fi
sha256sum -c camera.zip.sha256
# Extract only the environment from v1. Never run its old application installer.
exec bash camera.run --environment-package "$CACHE/camera.zip"
