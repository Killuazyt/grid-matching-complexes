"""Locate a pinned local copy of the six programs under review (Python 3.9+)."""
from hashlib import sha256
from pathlib import Path
import sys

DIGESTS = {
    "blocks": "4eb2c264cdffc3b4d34e10ba29ac41b443ac858b66ee4f5e3ee1762cbdd117b7",
    "check": "5e1090bc1639da44f65b6534e429b4862ccd718291e8ec6b91378564f9c96c35",
    "horizontal": "73031b2a718a8f0380b8185c2b53e588f86e5df1a079bdf1da74a76bdfb3f606",
    "states": "35ef089ce66b89cefca0369cafa51c9c870526935dc07394a5c74181cb37d6d6",
    "vertical": "b48327a1b6f4991cfc978ae3513ee1d79afae9101ec0b8d3493ace21f276a2e8",
    "words": "379836db34032c44b9238942b916a64aea1341273c7bf5fbc775b36f1c6b530d",
}


def insist(test, *context):
    if not test:
        raise AssertionError(context)


def load_source():
    sys.dont_write_bytecode = True
    insist(len(sys.argv) <= 2, "Expected at most one argument, the source directory")
    root = (Path(sys.argv[1]) if len(sys.argv) == 2
            else Path(__file__).resolve().parents[3] / "experiments" / "verification" / "three_uniform")
    for module, digest in DIGESTS.items():
        actual = sha256((root / (module + ".py")).read_bytes()).hexdigest()
        insist(actual == digest, "Version mismatch", module, actual, digest)
    sys.path.insert(0, str(root.resolve()))
