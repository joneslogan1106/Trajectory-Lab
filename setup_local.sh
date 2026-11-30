#!/usr/bin/env bash
set -euo pipefail

THREE_VERSION="0.170.0"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TMP="$(mktemp -d)"
cleanup() { rm -rf "$TMP"; }
trap cleanup EXIT

if ! command -v npm >/dev/null 2>&1; then
  echo "ERROR: npm is required to vendor Three.js locally." >&2
  exit 1
fi

cd "$TMP"
echo "Downloading Three.js ${THREE_VERSION}..."
npm pack "three@${THREE_VERSION}" --silent >/dev/null
tar -xzf "three-${THREE_VERSION}.tgz"
mkdir -p "$ROOT/vendor/three"
rm -rf "$ROOT/vendor/three/build" "$ROOT/vendor/three/examples"
cp -R package/build package/examples "$ROOT/vendor/three/"

for file in \
  "$ROOT/vendor/three/build/three.module.js" \
  "$ROOT/vendor/three/examples/jsm/controls/OrbitControls.js"; do
  if [[ ! -s "$file" ]]; then
    echo "ERROR: Expected Three.js file missing: $file" >&2
    exit 1
  fi
done

echo "Three.js and OrbitControls installed locally."
echo "Now run: python3 -m http.server 8000"
