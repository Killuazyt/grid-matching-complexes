"""Compile the manuscript's generators and differentials directly into DFAs.

This is a second description of the model families. It does not use the
reviewed series arithmetic to form the reference languages. The common
coordinate j is zero-based. A gamma_(j+1) or path edge ending at j is
stored at j. Valid position predicates use left/right distances up to 2.
"""
from collections import Counter
from functools import lru_cache
from itertools import product

from verify_words import (EMPTY, counts, dfa, length_filter, plus,
                          prod, read, same, scale, words)
from reader_common import insist
import states
import vertical
import horizontal
import blocks

stats = Counter()


@lru_cache(None)
def marked_pattern(diagonal, accepted):
    """Recognize 0*3 0* (diagonal) or 0*21 0* (row one before column).

    Record the column's truncated prefix/suffix lengths and prefix residue.
    All languages and their guards also reject invalid marking patterns.
    """
    pattern = (3,) if diagonal else (2, 1)

    def step(state, letter):
        progress, left, right, mod = state
        if progress == len(pattern):
            if letter == 0:
                return progress, left, min(3, right+1), mod
        elif progress == 0 and letter == 0:
            return progress, min(3, left+1), right, (mod+1) % 3
        elif pattern[progress] == letter:
            if progress + 1 == len(pattern):
                return progress + 1, left, right, mod
            return progress + 1, min(3, left+1), right, (mod+1) % 3
        return None

    def ok(s):
        return s[0] == len(pattern) and s[1:] in accepted
    return dfa((0, 0, 0, 0), step, ok)


def language(input_label, output_label, offset):
    # Enough precision even when translating a distance by one.
    positions = frozenset((left, right, mod)
                          for left, right, mod in product(range(4), range(4), range(3))
                          if input_label(left, right, mod) is not None
                          and output_label(left+offset, right-offset, (mod+offset) % 3) is not None)
    return marked_pattern(offset == 0, positions) if positions else EMPTY


class Description:
    def __init__(self):
        self.labels, self.degrees, self.arrows = {}, {}, []

    def cell(self, name, degree, label_at):
        insist(name not in self.labels, "duplicate name", name)
        self.labels[name] = label_at
        self.degrees[name] = degree

    def boundary(self, cell, face, sign=1, offset=0):
        insist(offset in (0, -1), "unrecognized offset")
        self.arrows.append((cell, face, sign, offset))

    def cones(self):
        old = list(self.labels.items())
        arrows = list(self.arrows)
        for edge in (3, 6):
            for t, label in old:
                def cone(l, h, i, u=label, v=edge):
                    m = u(l, h, i)
                    return None if m is None or m & v else m | v
                self.cell((edge, t), self.degrees[t]+1, cone)
                self.boundary((edge, t), t)
            for t, u, s, d in arrows:
                self.boundary((edge, t), (edge, u), -s, d)
        return self

    def compare(self, obj, guard, name):
        # Some raw types never occur and can be omitted. The checks below
        # prove every support of an omitted type identically zero.
        insist(all(self.degrees.get(t) == d for t, d in obj.degree.items()),
               name, "cell types or degrees")
        insist(obj.mask.keys() == obj.degree.keys(), name, "missing masks")
        insist(all(0 <= m < 8 for labels in obj.mask.values() for m in labels),
               name, "unknown mask")
        for key, label in self.labels.items():
            # Predicate for each possible mask independently of obj.mask.
            for mask in range(8):
                def active(l, h, i):
                    return mask if label(l, h, i) == mask else None
                expected = language(active, active, 0)
                got = read(obj.mask.get(key, {}).get(mask, words.ZERO))
                if got != EMPTY or expected != EMPTY:
                    match(got, expected, guard, (name, "support", key, mask))
                    stats["support"] += 1
        boundary = {}
        for t, u, sign, offset in self.arrows:
            key = (u, t)
            term = language(self.labels[t], self.labels[u], offset)
            boundary[key] = plus(boundary.get(key, EMPTY), scale(term, sign))
        for key in set(boundary) | set(obj.d):
            ref = boundary.get(key, EMPTY)
            got = read(obj.d.get(key, words.ZERO))
            match(got, ref, guard, (name, "boundary", key))
            stats["boundary"] += 1
        stats["objects"] += 1


@lru_cache(None)
def guarded(w, guard):
    return prod(w, guard, True)


def match(got, ref, guard, name):
    # The guard imposes no condition on marks. The reference language
    # itself rules out any spurious words through the suffix-span test.
    same(guarded(got, guard), guarded(ref, guard), name)


def describe(family, r, stage):
    x = Description()
    incoming = stage == "input"
    horizontal = stage in ("horizontal", "cones")
    extra = stage == "sum"
    shifted = int(not incoming)
    residue = (r + shifted) % 3

    # The right distance of the last occupied index is one on the input.
    # For A and B it is also one at the output if k=3t+1.
    gap = int(incoming or (family != "C" and r == 1))
    first = int(residue == 1 and family == "B")

    def add(t, degree, mask, lower=0, endpoint=None):
        def label(l, h, i):
            if h < gap or l < lower:
                return None
            if endpoint == "last" and h != gap:
                return None
            if endpoint == "first" and l != lower:
                return None
            if endpoint == "not last" and h == gap:
                return None
            return mask(l, h, i) if callable(mask) else mask
        x.cell(t, degree+shifted, label)

    if family == "C":
        # The cyclic sequences are indexed by the residue of the path length.
        sequence = ((2, 4, 1), (4, 1, 2), (1, 2, 4))[residue]
        anchor = int(sequence[0] == 2)
        add("v", 0, lambda l, h, i: sequence[i])
        add("e", 1, lambda l, h, i: sequence[i] | sequence[i-1], lower=1)
        x.boundary("e", "v")
        x.boundary("e", "v", -1, -1)
        if not horizontal:
            add("z", 1, 7, anchor, "first")
            x.boundary("z", "v")
        if extra:
            add("extra", 1, lambda l, h, i:
                7 if l != anchor and sequence[i] != 2 else None)
    else:
        A = family == "A"
        add("v", 0, lambda l, h, i: 2 if A and residue == 1 and l == 0 else 0, first)
        add("a", 1, 3 if A else 1, 1 if A else first)
        add("b", 1, 5 if A else 2, int(residue != 2))
        if A:
            add("g", 1, 6, 0, "not last")
        else:
            add("g", 1, lambda l, h, i: 5 if residue == 1 and l == 0 else 4)
        add("r", 2, 7, 1)
        for t in ("a", "b", "g"):
            x.boundary(t, "v")
        x.boundary("a", "v", -1, -1)
        x.boundary("r", "a")
        x.boundary("r", "b", -1)
        x.boundary("r", "g", 1, -1)
        if not horizontal and A:
            add("mu", 1, 3, 0, "last")
            add("nu", 1, 6, 0, "last")
            x.boundary("mu", "v")
            x.boundary("nu", "v")
        if not horizontal and not A:
            for tag, mask, where, term in (("L", 6, "first", "a"), ("R", 3, "last", "g")):
                add(tag, 1, mask, first, where)
                add("r"+tag, 2, 7, first, where)
                x.boundary(tag, "v")
                x.boundary("r"+tag, term)
                x.boundary("r"+tag, tag, -1)
        if extra:
            # The horizontal old-H=0 basis starts at 1 when r=0, else 0.
            # Retain the last at both ends of A and at mask 3 of B.
            start = int(r == 0)
            add(("y", 3), 1, 3, start, "not last")
            if A:
                add(("y", 6), 1, 6, start, "not last")
            else:
                add(("y", 6), 1, 6, start+1)
                add(("u", 3), 2, 7, start, "not last")
                add(("u", 6), 2, 7, start+1)
                for v in (3, 6):
                    x.boundary(("u", v), ("y", v))
    return x.cones() if stage == "cones" else x


def raw(input_model, include_vertical):
    """Enumerate (H,V) and orient [vertical, old cell, sorted horizontals]."""
    y = Description()
    for H in range(8):
        bits = [b for b in (1, 2, 4) if b & H]
        for V in ((0, 3, 6) if include_vertical else (0,)):
            def tag(t, h=H, v=V):
                return (v, (h, t)) if v else (h, t)
            sign = -1 if V else 1
            for t, a in input_model.labels.items():
                def live(l, h, i, q=a, horizontals=H, vertical_mask=V):
                    label = q(l, h, i)
                    if label is None or (label | vertical_mask) & horizontals:
                        return None
                    return horizontals | vertical_mask
                degree = input_model.degrees[t]
                y.cell(tag(t), degree + len(bits) + int(V != 0), live)
                if V:
                    y.boundary(tag(t), (H, t))
                for pos, bit in enumerate(bits):
                    y.boundary(tag(t), tag(t, H ^ bit), sign * (-1)**(degree + pos))
            for t, u, c, offset in input_model.arrows:
                y.boundary(tag(t), tag(u), sign*c, offset)
    return y


def run(family, r):
    guard = length_filter(2, 3, (r+1) % 3) if family == "C" else length_filter(2 if r == 0 else 3)
    source, mid, principal = states.models(family, r)
    cones = vertical.cones(mid)
    direct, _, _ = vertical.basis(family, mid, principal, cones)
    for name, obj in (("input", source), ("horizontal", mid), ("principal", principal),
                      ("cones", cones), ("sum", direct)):
        ref = describe(family, r, name)
        ref.compare(obj, guard, (family, r, name))
    audit = (blocks.Audit("independent", 2, 3, (r+1) % 3) if family == "C"
             else blocks.Audit("independent", 2 if r == 0 else 3))
    columns = horizontal.horizontal(audit, family, r, source, mid)[0]
    input_ref = describe(family, r, "input")
    raw(input_ref, False).compare(columns, guard, (family, r, "raw horizontal"))
    raw(input_ref, True).compare(vertical.cones(columns), guard, (family, r, "raw T"))


if __name__ == "__main__":
    for f in "ABC":
        for residue in range(3):
            run(f, residue)
    print(dict(sorted(stats.items())))
    print(dict(sorted(counts.items())))
