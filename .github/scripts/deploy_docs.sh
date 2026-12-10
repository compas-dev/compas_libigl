#!/usr/bin/env bash
set -euo pipefail

version=$1
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
gh auth setup-git
git fetch origin gh-pages:refs/remotes/origin/gh-pages
git branch --force gh-pages origin/gh-pages

pages=$(mktemp -d)
trap 'git worktree remove --force "$pages"' EXIT
git worktree add --quiet "$pages" gh-pages

# Mike needs titles and aliases before it can deploy over the old Sphinx index.
if jq -e 'any(.[]; has("title") | not)' "$pages/versions.json" >/dev/null; then
  jq 'map(select(.version != "latest") | {
    version,
    title: (.name | rtrimstr(" (stable)")),
    aliases: (if (.name | endswith(" (stable)")) then ["stable"] else [] end)
  })' "$pages/versions.json" > "$pages/versions.mike.json"
  mv "$pages/versions.mike.json" "$pages/versions.json"
  git -C "$pages" commit -m 'Convert documentation version index to Mike' -- versions.json
fi
git worktree remove "$pages"

uv run mike deploy --config-file mkdocs.yml --update-aliases --alias-type redirect "$version" latest stable
uv run mike set-default --config-file mkdocs.yml latest

# Historical Sphinx pages still read the name and url fields.
git worktree add --quiet "$pages" gh-pages
jq --arg site 'https://compas.dev/compas_libigl/' 'map(. + {
  name: (.title + (if (.aliases | index("stable")) then " (stable)" else "" end)),
  url: ($site + .version + "/")
})' "$pages/versions.json" > "$pages/versions.compat.json"
mv "$pages/versions.compat.json" "$pages/versions.json"
git -C "$pages" commit -m 'Keep the Sphinx documentation version selector working' -- versions.json
git push origin gh-pages
