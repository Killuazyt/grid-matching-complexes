#!/bin/sh
# From anywhere inside the worktree, pass the name of a NEW scratch directory.
set -eu
test "$#" = 1 || { echo "usage: sh recover.sh NEW-DIRECTORY" >&2; exit 2; }
packet=$(CDPATH= cd "$(dirname "$0")" && pwd)
pin=f2c3644d5b09a23bc815b37199492f1272580816
mkdir "$1"
dest=$(CDPATH= cd "$1" && pwd)
git archive "$pin" paper > "$dest/paper.tar"
for edition in 47 second linear; do
    mkdir "$dest/$edition"
    (
        cd "$dest/$edition"
        tar -xf "$dest/paper.tar"
        patch -s -f -F 0 -p1 < "$packet/$edition.diff"
        case "$edition" in
            47) rm paper/uniform.tex ;;
            second) cp "$packet/../uniform/edition18-uniform.tex" paper/uniform.tex ;;
            linear) cp "$packet/../linear/checked.tex" paper/uniform.tex ;;
        esac
        shasum -a 256 -c "$packet/$edition.sha256"
    )
done
mkdir -p "$dest/first/source"
for name in chains continuations effective exterior integral sharp states; do
    cp "$dest/47/paper/$name.tex" "$dest/first/source/"
done
cp "$packet/../uniform/source/uniform.tex" "$dest/first/source/"
cp "$packet/../uniform/edition18-uniform.tex" "$dest/first/"
(cd "$dest/first" && shasum -a 256 -c "$packet/../uniform/SHA256SUMS")
rm "$dest/paper.tar"
echo "Reviewed sources verified in $dest"
