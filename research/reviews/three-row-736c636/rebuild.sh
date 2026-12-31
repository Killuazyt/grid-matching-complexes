#!/bin/sh
# Reconstruct the referees' candidate without touching the checkout.
set -eu
cd "$(dirname "$0")"
here=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd ../../..
git archive 736c636acb95ba02da07dac4b663957585100502 paper >"$tmp/input.tar"
tar -xf "$tmp/input.tar" -C "$tmp"
cd "$tmp/paper"
patch -p1 -s < "$here/candidate.diff"
grep -v '\.pdf$' "$here/SHA256SUMS" | shasum -a 256 -c -
SOURCE_DATE_EPOCH=1798718400 tectonic main.tex
mv main.pdf three-row-matching-complexes.pdf
shasum -a 256 -c "$here/SHA256SUMS"
