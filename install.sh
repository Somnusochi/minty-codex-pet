#!/usr/bin/env bash

set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
pet_dir="${CODEX_HOME:-$HOME/.codex}/pets/minty-codex-pet"

mkdir -p "$pet_dir"
cp "$repo_dir/pet.json" "$repo_dir/spritesheet.webp" "$pet_dir/"

printf 'Minty installed at %s\nRestart Codex, then select Minty — Codex Pet.\n' "$pet_dir"
