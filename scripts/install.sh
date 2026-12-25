#!/usr/bin/env bash
set -eu
umask 077
src=$(cd "$(dirname "$0")/.." && pwd)
base="${HOME:?}/.agents"
dest="$base/skills/ensemble-flow"
mkdir -p "$base/skills" "$base/backups"
stage=$(mktemp -d "$base/.ensemble-install.XXXXXX")
backup=
cleanup() {
  local status=$?
  trap - EXIT
  trap '' HUP INT TERM
  if [[ -n "$backup" && ( -e "$backup/ensemble-flow" || -L "$backup/ensemble-flow" ) && ! -e "$dest" && ! -L "$dest" ]]; then
    mv "$backup/ensemble-flow" "$dest" || echo "Restore from $backup" >&2
  fi
  rm -rf -- "${stage:?}"
  exit "$status"
}
trap cleanup EXIT
trap 'exit 129' HUP
trap 'exit 130' INT
trap 'exit 143' TERM
mkdir -p "$stage/ensemble-flow/scripts"
cp "$src/SKILL.md" "$stage/ensemble-flow/"
cp -R "$src/references" "$stage/ensemble-flow/"
cp "$src/scripts/dispatch.sh" "$src/scripts/handoff.py" "$stage/ensemble-flow/scripts/"
if [[ -e "$dest" || -L "$dest" ]]; then
  backup=$(mktemp -d "$base/backups/ensemble-flow.XXXXXX")
  mv "$dest" "$backup/ensemble-flow"
  printf 'Previous installation: %s\n' "$backup/ensemble-flow"
fi
mv "$stage/ensemble-flow" "$dest"
printf 'Installed: %s\n' "$dest"
