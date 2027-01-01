#!/bin/sh
# Compile to a fresh directory. Only replace the deliverable on success.
set -eu
cd "$(dirname "$0")"
mkdir -p ../tmp/pdfs ../output/pdf
work=$(mktemp -d ../tmp/pdfs/build.XXXXXX)
trap 'rm -rf "$work"' EXIT
# Stabilize the creation timestamp at the start of the draft date in UTC.
export SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1798761600}
tectonic --outdir "$work" main.tex
cp "$work/main.pdf" ../output/pdf/three-row-matching-complexes.pdf
