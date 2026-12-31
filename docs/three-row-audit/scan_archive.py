"""Check two pinned archive trees, validate selected local file contents,
and search them for leads on ordinary matching complexes of three-row grids.
No execution of code from the two archives. See README.md for setup.
"""
import argparse
import collections
import hashlib
import os
from pathlib import Path
import re
import subprocess


SCOPE = "213b68b61c092f4355816dd0f2f5120641e70332"
RESULTARY = "36a7204b5741b75430355c38bf9bf0ef7468c2a4"
MAIN = {"RESULT.md", "METADATA.json", "SLOGAN.txt", "FAILED_ATTEMPT.md"}
EXTRA = {"REVIEW.md", "AUDIT.json", "VERIFICATION.md", "_SCOPE_WITHDRAWAL.json"}


NUMBERS = re.compile(
    r'(?<![0-9])(?:273|6672|6352|68696|47177097|16841658983944|-320|−320)(?![0-9])'
)


def test(text):
    links = re.search(r'2609\.27366|2106\.09915|10\.37236/10496|'
                      r'chauhan.{0,23}sharma.{0,24}shukla|'
                      r'c4be8d96c6fd|e4fab66f9a1a|c1da8c8f4653', text)
    if links:
        yield 'source'
    if '2609.27366' in text:
        yield 'css'
    if 'c4be8d96c6fd' in text:
        yield 'scope10'
    if not any(s in text for s in ('match', 'independen', 'dimer', 'grid', 'lefschetz')):
        return
    topo = any(s in text for s in ('homol', 'homotop', 'betti', 'torsion', 'morse',
                                    'sphere', 'lefschetz', 'euler char', 'wedge', 'acyclic'))
    grid = any(s in text for s in ('grid', 'strip', 'cartesian', 'lattice', 'rectang',
                                    'three-row', 'three row', 'three-by', 'product of paths',
                                    r'\square', '□', 'three-column', 'ladder', 'width-three'))
    complex_ = any(s in text for s in ('matching complex', 'matching-complex', 'complex of matchings',
                                        'complex of all matchings', 'matching homol', 'matching homotop',
                                        'matching simplicial', 'monomer-dimer', 'monomer–dimer',
                                        'matching polynomial', 'signed matching', 'matchings of the grid'))
    line = 'line graph' in text and ('independen' in text or 'hard-core' in text)
    if (complex_ or line or ('match' in text and topo)) and re.search(
        r'(?:three|3)[ \-](?:row|column|by-n|by-ten|by-seventeen)|width.(?:3|three)\b|'
        r'p_?\{?(?:3|n)\}?\s*(?:\\(?:square|box|cartprod)|□)\s*p_?\{?(?:3|n)|'
        r'(?:\b3\s*(?:\\times|[×x])\s*n|\bn\s*(?:\\times|[×x])\s*3)\b|'
        r'3.{0,10}row.{0,12}grid|m\(.{0,3}p_?\{?3\}?\s*(?:\\square|□)|'
        r'chauhan.{0,18}(?:shukla|sharma)|goyal.{0,25}shukla.{0,25}singh',
        text,
    ):
        yield 'strip'
    if complex_ and grid:
        yield 'matching_grid'
    if topo and grid and line:
        yield 'line_grid'
    if (complex_ or line or (topo and grid and 'match' in text)):
        digits = re.sub(r'(?<=\d)(?:\\[, ]|[,\t_{} \u00a0\u2009\u202f])+(?=\d)', '', text)
        if NUMBERS.search(digits) or NUMBERS.search(text) or 'c4be8d96c6fd' in text:
            yield 'numeric'
        if re.search(r'10.{0,3}(?:columns|column|width)|(?:width|length)[ -]?(?:10|ten)|'
                     r'3\s*(?:\\times|[×x])\s*1[017]\b|p_?\{?3\}?\s*(?:\\square|□)\s*p_?\{?1[017]\b|'
                     r'\\lfloor.{0,15}10\s*\\rfloor|three.by.(?:ten|seventeen)|'
                     r'(?:ten|seventeen).column', text):
            yield 'shape'
    if grid and 'match' in text and topo and ('simplicial complex' in text or 'matching' in text):
        yield 'broad'


def list_tree(root, rev):
    """List local records of regular files in the dated archive trees."""
    raw = subprocess.check_output(
        ['git', '-C', str(root), 'ls-tree', '-r', '-z', rev],
        env=dict(os.environ, GIT_NO_LAZY_FETCH='1')
    )
    for record in raw.split(b'\0'):
        if not record:
            continue
        metadata, name = record.split(b'\t', 1)
        mode, kind, oid = metadata.split()
        if not name.startswith((b'2026/', b'failed-attempts/')):
            continue
        if mode not in (b'100644', b'100755') or kind != b'blob':
            continue
        yield name.decode('utf-8'), oid.decode('ascii')


def read_verified(root, relname, oid):
    file = root / relname
    if file.is_symlink() or root not in file.resolve().parents:
        raise ValueError(relname)
    data = file.read_bytes()
    digest = hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()
    if digest != oid:
        raise ValueError(f'File differs from Git tree: {relname}')
    return data.decode('utf-8', errors='replace').lower()


def scan(root, records, label, show_all):
    counts = collections.Counter()
    selected = collections.defaultdict(set)
    for name, oid in records:
        folder, base = name.rsplit('/', 1)
        counts[base] += 1
        text = read_verified(root, name, oid)
        for k in test(text):
            selected[folder].add(k)
    print('#', label, 'files', sum(counts.values()))
    for k, v in sorted(counts.items()):
        print('#', k, v)
    for k, v in sorted(collections.Counter(k for row in selected.values() for k in row).items()):
        print('#', k, v)
    for folder, hits in sorted(selected.items()):
        if show_all or 'source' in hits:
            print(label, folder, ','.join(sorted(hits)), sep='\t')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('scope', type=Path)
    p.add_argument('resultary', type=Path)
    p.add_argument('--mirror-paths', action='store_true',
                   help='print paths needed in Resultary instead of scanning files')
    p.add_argument('--all-hits', action='store_true',
                   help='also print lower-specificity leads')
    p.add_argument('--reviews', action='store_true',
                   help='also check review and audit files in SCOPE')
    args = p.parse_args()
    scope, mirror = args.scope.resolve(), args.resultary.resolve()
    primary, secondary = [], []
    ids = set()
    for name, oid in list_tree(scope, SCOPE):
        base = name.rsplit('/', 1)[1]
        if base in MAIN:
            primary.append((name, oid))
            if base == 'RESULT.md':
                ids.add(oid)
        elif base in EXTRA or (base.startswith('INDEPENDENT_AUDIT_') and base.endswith('.md')):
            secondary.append((name, oid))
    supplement = []
    shared = 0
    for name, oid in list_tree(mirror, RESULTARY):
        if name.endswith('/RESULT.md'):
            if oid in ids:
                shared += 1
            else:
                supplement.append((name, oid))
    if args.mirror_paths:
        for name, oid in supplement:
            print('/' + name)
        return
    print('# Resultary identical results', shared)
    scan(scope, primary, 'scope', args.all_hits)
    scan(mirror, supplement, 'resultary', args.all_hits)
    if args.reviews:
        scan(scope, secondary, 'reviews', args.all_hits)


if __name__ == '__main__':
    main()
