#!/bin/sh
# Tectonic compiles the named source directory into a fresh staging area.
set -eu
cd "$(dirname "$0")"
case "$1" in
    depth) output=depth-of-grid-matching-complexes ;;
    cylinders) output=three-row-strips-and-cylinders ;;
    connectivity) output=line-graph-connectivity ;;
    torsion) output=torsion-bounds ;;
    universality) output=planar-and-regular-matching-complexes ;;
    four) output=four-row-closures ;;
    paths) output=planar-path-spheres ;;
    complete) output=odd-primary-homology ;;
    symmetry) output=three-row-symmetries; export SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1798761600} ;;
    profiles) output=hilbert-lengths; export SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1798761600} ;;
    tails) output=three-row-tails; export SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1798761600} ;;
    markers) output=marked-spheres; export SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1798761600} ;;
    *) echo "Unknown draft" >&2; exit 2 ;;
esac
mkdir -p ../tmp/pdfs ../output/pdf
work=$(mktemp -d "$PWD/../tmp/pdfs/build.XXXXXX")
trap 'rm -rf "$work"' EXIT
export SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1798718400}
(cd "$1" && tectonic --outdir "$work" main.tex)
cp "$work/main.pdf" "../output/pdf/$output.pdf"
