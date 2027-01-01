"""Build a fresh proof of all the integer equations and model comparisons.

Use --case A0 to replay just one book. With no case option the final
modules combine all 30 theorems and check the action on chains and the
reduced integral homology from the grid's signed deletion boundary.
No cached project imports are used.
"""
import argparse
from contextlib import redirect_stdout
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

import lean_models
import lean_proof

ROOT = Path(__file__).resolve().parents[3]
LEAN = ROOT / "formalization" / "lean"
BASE = ("MarkedGap", "ColumnTables", "ThreeColumnData", "ColumnEquations",
        "ThreeRanks", "ColumnStatement", "ColumnModels", "ColumnCounts", "ColumnRestriction",
        "ColumnBijection", "ColumnActions", "ColumnCones", "ConeCodes",
        "ConeReindex", "ConeRows", "ColumnMaps", "ColumnGrading",
        "ColumnBlank", "ColumnForget", "ColumnTerminal", "ColumnHomology",
        "ColumnWindow", "ColumnFill", "ColumnBranches", "ColumnStart",
        "ColumnHandoff", "ColumnTuple", "ColumnBlocks", "ColumnCopies",
        "ColumnNoDrop", "ColumnSum", "ColumnList", "ColumnEnumerate",
        "ColumnTransport", "ColumnTransportVectors", "ColumnTransportRows",
        "ColumnTransportTables",
        "ColumnSpace", "ColumnT", "ColumnTHorizontal", "ColumnTGood", "ColumnTRetr",
        "ColumnGrid", "ColumnEdges", "ColumnRepresent", "ColumnDeletion",
        "ColumnBoundary", "ColumnFaces", "ColumnGridChains", "ColumnAtoms",
        "ColumnSections", "ColumnPairs", "ColumnDistribute", "ColumnSplice",
        "ColumnIteration", "ColumnClasses", "ColumnLengths", "ColumnRanks",
        "ColumnRaw", "ColumnRawNames", "ColumnRawLink", "ColumnRawTypes",
        "ColumnRawColumn", "ColumnRawMatrix", "ColumnRawSpike", "ColumnEncoding",
        "ColumnLocal", "ColumnOutput", "ColumnRawSpace", "ColumnNext", "ColumnCellular",
        "GridPresentation", "GridOrder", "GridChains", "GridQuotient")
FINAL = ("ColumnConclusion", "ColumnComplete", "GridIntegral", "GridTheorem")


def generate(work, tags):
    for name in (*BASE, *FINAL):
        shutil.copyfile(LEAN / (name + ".lean"), work / (name + ".lean"))
    for directory, generator in (("logs", lean_proof), ("sites", lean_models)):
        (work / directory).mkdir()
        for tag in tags:
            with (work / directory / (tag + ".lean")).open("w", encoding="utf8") as out:
                with redirect_stdout(out):
                    generator.emit(tag)


def compile_one(work, stem):
    start = time.monotonic()
    print("Checking " + stem, flush=True)
    subprocess.run(["lean", "-j1", "-DElab.async=false", "-DwarningAsError=true",
                    "-o", stem + ".olean", stem + ".lean"], cwd=work, check=True,
                   env=dict(os.environ, LEAN_PATH=str(work)))
    print(f"  {time.monotonic()-start:.1f} s", flush=True)


def bridge_test(work):
    review = ROOT / "research" / "reviews" / "three-bridge"
    shutil.copyfile(review / "Dump.lean", work / "Dump.lean")
    with (work / "dump.tsv").open("w", encoding="utf8") as out:
        subprocess.run(["lean", "-j1", "-DwarningAsError=true", "Dump.lean"],
                       stdout=out, cwd=work, check=True,
                       env=dict(os.environ, LEAN_PATH=str(work)))
    subprocess.run([sys.executable, "-B", str(review / "independent.py")],
                   cwd=work, check=True)


def reading(work):
    for folder, names in (("three-bridge", ("Check", "Probes", "Application")),
                          ("three-grid", ("Direct", "GroupChecks", "Probe"))):
        for name in names:
            shutil.copyfile(ROOT / "research" / "reviews" / folder / (name + ".lean"),
                            work / (name + ".lean"))
            compile_one(work, name)
    print("Checked the graph, group and sign supplements.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=lean_proof.CASES, action="append",
                        help="test one or more specified books (repeatable)")
    parser.add_argument("--models-only", action="store_true",
                        help="run only the correspondence checks on the selected books")
    parser.add_argument("--emit", type=Path, metavar="DIR",
                        help="only generate .lean sources, in a new directory")
    parser.add_argument("--bridge-only", action="store_true",
                        help="compare an export of the compiled tables and stop")
    parser.add_argument("--recheck", action="store_true",
                        help="after the full proof, replay the imports with leanchecker")
    parser.add_argument("--review", action="store_true",
                        help="also check the reviewers' supplementary Lean declarations")
    args = parser.parse_args()
    if args.review and (args.case or args.models_only or args.emit or args.bridge_only):
        parser.error("use --review only with a full proof")
    if args.recheck and (args.case or args.models_only or args.emit or args.bridge_only):
        parser.error("use --recheck only with a full proof")
    if args.bridge_only and (args.case or args.models_only or args.emit):
        parser.error("run --bridge-only on its own")
    tags = list(dict.fromkeys(args.case or lean_proof.CASES))
    if args.emit is not None:
        args.emit.mkdir()
        generate(args.emit, tags)
        return
    subprocess.run(["lean", "--version"], check=True)
    with tempfile.TemporaryDirectory(prefix="three-tables-") as tmp:
        work = Path(tmp).resolve()
        generate(work, tags)
        for name in BASE:
            compile_one(work, name)
            if name == "ColumnSum" and args.bridge_only:
                bridge_test(work)
                return
        for tag in tags:
            compile_one(work, "sites/" + tag)
        if not args.models_only:
            for tag in tags:
                compile_one(work, "logs/" + tag)
        if not args.models_only and not args.case:
            for name in FINAL:
                compile_one(work, name)
            print("Complete proof of all_equations, all_models, all_sublevels, "
                  "full_columns, full_grading, input_complex, terminal_homology, "
                  "full_windows, start_filling, next_inputs, move_column, "
                  "state_sum, grid_retraction and GridPresentation.classification.")
            if args.review:
                reading(work)
            if args.recheck:
                subprocess.run(["leanchecker", "-v", "--fresh", "GridTheorem"],
                               cwd=work, check=True, env=dict(
                                   os.environ, LEAN_PATH=str(work), LEAN_NUM_THREADS="1"))
                print("Replayed GridTheorem and its imports in a fresh kernel.")
        else:
            print("Partial replay only. Final assembly was skipped.")


if __name__ == "__main__":
    main()
