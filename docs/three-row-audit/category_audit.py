"""Screen exported title, abstract, comments, author names. No third-party packages."""

import argparse
import csv
import hashlib
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path


def norm(text):
    return " ".join(text.casefold().split())


def flag(text, authors):
    def has(p):
        return bool(re.search(p, text))

    matching = has(
        r"\bmatch(?:ing|ings|able)\b|monomer|dimer|chessboard|rook polynomial"
    )
    complex_ = has(
        r"\bcomplex(?:es)?\b|simplicial|\bhomolog|\bhomotop|\bbetti|\bcohomolog|lefschetz|euler characteristic|hurewicz|nullhomotop|shellab|wedge|discrete morse"
    )
    strips = has(
        r"grid|ladder|strip|rectang|lattice|three[ -]row|cartesian|\\square|\\box|□|[3n]\s*(?:\\times|[×x])\s*[n3]|product.{0,10}paths"
    )
    if has(
        r"2609\.27366|2106\.09915|10\.37236/10496|chauhan.{0,20}sharma.{0,20}shukla"
    ):
        yield "source"
    if has(
        r"\bmatching[ -]+(?:complex|homolog|homotop)|complex(es)? of (?:all )?matchings|independen(?:ce|t)[ -]+(?:set[ -]+)?complex"
    ):
        yield "term"
    if matching and complex_:
        yield "pair"
    if strips and matching:
        yield "board"
    if (
        strips
        and complex_
        and has(r"\bgraphs?\b|independen|wedge|homotop|sphere|simplicial|\\times [pP]_")
    ):
        yield "shape"
    if has(r"line[ -]+graphs?") and (complex_ or has(r"independen")):
        yield "line"
    if re.search(
        r"\b(pratiksha chauhan|samir shukla|anchal sharma|shuchita goyal|takahiro matsushita|anurag singh|benjamin braun)\b",
        authors,
    ):
        yield "authors"


def download(dest):
    """Retrieve today's exports in a new directory, leaving earlier copies alone."""
    dest.mkdir(parents=True, exist_ok=False)
    for label in [
        "20260919",
        "20261001",
        "20261016",
        "20261101",
        "20261116",
        "20261201",
        "20261216",
    ]:
        first = label + "0000"
        end = (
            "15"
            if label[-2:] == "01"
            else ("30" if label[4:6] in ("09", "11") else "31")
        )
        last = label[:6] + end + "2359"
        q = (
            "(cat:math.CO OR cat:math.AT OR cat:math.AC OR cat:math.GT) AND "
            f"submittedDate:[{first} TO {last}]"
        )
        index = 0
        while True:
            opts = {
                "search_query": q,
                "sortBy": "submittedDate",
                "sortOrder": "ascending",
                "start": index,
                "max_results": 700,
            }
            url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(opts)
            with urllib.request.urlopen(url, timeout=75) as response:
                raw = response.read()
            feed = ET.fromstring(raw)
            n = int(feed.findtext("{*}totalResults"))
            got = len(feed.findall("{*}entry"))
            if not got and index < n:
                raise ValueError("empty page")
            target = dest / f"{label}-{index:04}.xml"
            target.write_bytes(raw)
            index += got
            time.sleep(4.25)
            if index >= n:
                break


def page_digest(feed):
    ids = [e.findtext("{*}id").rsplit("/", 1)[-1] for e in feed.findall("{*}entry")]
    return hashlib.sha256("".join(i + "\n" for i in ids).encode()).hexdigest()


def screen(dest, verbose, compare=False):
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    if compare:
        with Path(__file__).with_name("category-queries.tsv").open() as stream:
            original = {
                r["file"]: r["version_ids_sha256"]
                for r in csv.DictReader(stream, delimiter="\t")
            }
        assert sorted(original) == sorted(p.name for p in dest.glob("*.xml"))
    counts = Counter()
    records = {}
    duplicates = []
    categories = ("math.AT", "math.CO", "math.AC", "math.GT")
    tags = sorted({p.name[:8] for p in dest.glob("*.xml")})
    assert tags == [
        "20260919",
        "20261001",
        "20261016",
        "20261101",
        "20261116",
        "20261201",
        "20261216",
    ]
    for tag in tags:
        num = 0
        dates = []
        for file in sorted(dest.glob(tag + "-*.xml")):
            f = ET.fromstring(file.read_bytes())
            if compare:
                assert page_digest(f) == original[file.name], file.name
            assert int(f.findtext("{*}startIndex")) == num
            total = int(f.findtext("{*}totalResults"))
            for e in f.findall("{*}entry"):
                ident = e.findtext("{*}id").rsplit("/", 1)[-1]
                rec = re.sub(r"v\d+$", "", ident)
                if rec in records:
                    duplicates.append(ident)
                fields = tuple(
                    e.findtext("{*}" + x) or "" for x in ("title", "summary", "comment")
                )
                author = norm(
                    " ".join(t.findtext("{*}name") for t in e.findall("{*}author"))
                )
                assert {t.get("term") for t in e.findall("{*}category")}.intersection(
                    categories
                )
                flags = tuple(flag(norm(" ".join(fields)), author))
                dates.append(e.findtext("{*}published"))
                records[rec] = (ident, " ".join(fields[0].split()), flags)
                num += 1
        assert num == total
        print(tag, total, min(dates), max(dates), sep="\t")
    print("unique", len(records), "duplicates", len(duplicates))
    for rec, (ident, title, flags) in sorted(records.items()):
        counts.update(flags)
        if flags and verbose:
            print(ident, ",".join(flags), title, sep="\t")
    print("selected", sum(bool(x[2]) for x in records.values()))
    print(" ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--titles", action="store_true")
    parser.add_argument(
        "--download",
        action="store_true",
        help="Fetch the seven date windows into a new folder",
    )
    parser.add_argument(
        "--compare",
        action="store_true",
        help="Require the same ordered lists of version identifiers as in the audit",
    )
    args = parser.parse_args()
    if args.download:
        download(args.directory)
    screen(args.directory, args.titles, args.compare)
