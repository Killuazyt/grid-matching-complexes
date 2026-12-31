#!/bin/sh
# Rebuild only the committed sources. Do not modify the working copy.
set -eu
cd "$(dirname "$0")/.."
revision=$(git rev-parse --verify HEAD)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir "$work/rebuild"
git archive -o "$work/snapshot.tar" "$revision"
tar -xf "$work/snapshot.tar" -C "$work/rebuild"
cd "$work/rebuild"
mv output/pdf "$work/published"
unset SOURCE_DATE_EPOCH
make papers
count=0
for pdf in "$work"/published/*.pdf; do
    cmp "$pdf" "output/pdf/$(basename "$pdf")"
    count=$((count + 1))
done
set -- output/pdf/*.pdf
test "$#" = "$count"
printf 'Rebuilt %s PDFs identical to %s.\n' "$count" "$revision"
