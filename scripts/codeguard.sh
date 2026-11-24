#!/usr/bin/env bash
# Fetch and verify an official Project CodeGuard release; do not auto-activate.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
commit=5bfe8f937bf0a60bc567403a09280412007bc9cc
mkdir -p out
work=$(mktemp -d out/codeguard-v1.5.0.XXXXXX)
git init -q "$work"
git -C "$work" fetch -q --depth=1 https://github.com/cosai-oasis/project-codeguard.git refs/tags/v1.5.0
[[ $(git -C "$work" rev-parse 'FETCH_HEAD^{commit}') == "$commit" ]]
git -C "$work" checkout -q --detach "$commit"
test -f "$work/skills/codeguard/SKILL.md"
printf 'Verified official CodeGuard skill: %s/%s/skills/codeguard
' "$PWD" "$work"
printf 'Review the whole folder before copying it into the operator-approved agent sandbox.
'
