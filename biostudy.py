"""Dependency-free educational DNA composition and strand utilities."""
import argparse
import csv
import sys
from pathlib import Path

BASES = "ACGT"
COMPLEMENT = str.maketrans("ACGTN", "TGCAN")


def normalize(sequence):
    """Remove whitespace, uppercase the sequence, and validate A/C/G/T/N."""
    seq = "".join(sequence.split()).upper()
    if not seq:
        raise ValueError("DNA sequence is empty.")
    invalid = sorted(set(seq) - set("ACGTN"))
    if invalid:
        raise ValueError("Invalid DNA symbols: " + ", ".join(invalid))
    return seq


def analyze(sequence):
    """Return composition and strand results. GC% excludes unknown N bases."""
    seq = normalize(sequence)
    counts = {base: seq.count(base) for base in "ACGTN"}
    known = sum(counts[b] for b in BASES)
    return {
        "length": len(seq),
        **counts,
        "gc_percent": round((counts["G"] + counts["C"]) / known * 100, 2)
        if known else None,
        "reverse_complement": seq.translate(COMPLEMENT)[::-1],
        "rna": seq.replace("T", "U"),
    }


def read_fasta(text):
    """Read FASTA records or a single plain-text sequence."""
    if not text.strip():
        raise ValueError("Input file is empty.")
    if not text.lstrip().startswith(">"):
        yield "sequence", normalize(text)
        return
    name, lines = None, []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            if name is not None:
                yield name, normalize("".join(lines))
            name = line[1:].strip()
            if not name:
                raise ValueError("FASTA header has no name.")
            lines = []
        else:
            if name is None:
                raise ValueError("Sequence appears before a FASTA header.")
            lines.append(line)
    if name is not None:
        yield name, normalize("".join(lines))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--sequence", help="DNA sequence (A, C, G, T, N)")
    group.add_argument("--fasta", type=Path, help="FASTA or plain text input file")
    parser.add_argument("--csv", type=Path, help="Optional output CSV file")
    args = parser.parse_args(argv)

    try:
        records = ([("sequence", normalize(args.sequence))] if args.sequence is not None
                   else list(read_fasta(args.fasta.read_text(encoding="utf-8"))))
        rows = [{"name": name, **analyze(seq)} for name, seq in records]
        for row in rows:
            gc = "N/A" if row["gc_percent"] is None else f'{row["gc_percent"]:.2f}%'
            print(f'{row["name"]}: length={row["length"]}, GC={gc}')
            print("  " + "  ".join(f"{b}={row[b]}" for b in "ACGTN"))
            print(f'  Reverse complement: {row["reverse_complement"]}')
            print(f'  RNA: {row["rna"]}')
        if args.csv:
            with args.csv.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
            print(f"Saved {args.csv}")
        return 0
    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
