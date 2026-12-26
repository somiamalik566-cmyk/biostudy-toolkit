# BioStudy Toolkit

A small, beginner-friendly Python utility for learning basic DNA sequence analysis. It was designed as a starting point for biotechnology students who want to practice nucleic acid concepts and learn reproducible computational workflows.

## Interactive learning lab

Open `index.html` in a web browser to explore DNA composition, a nucleotide bar chart,
reverse complements, RNA equivalents, and a short base-pairing quiz. It needs no server,
account, or internet connection. Keep `lab.js` in the same folder.

## Features

- Counts DNA nucleotides (A, C, G, T) and unknown bases (N).
- Calculates sequence length and GC percentage.
- Displays the reverse complement and RNA equivalent.
- Reads plain DNA sequences or multi-record FASTA files.
- Exports results as a CSV spreadsheet.
- Includes example data and automated tests for Python and JavaScript.

GC% is calculated as (G + C) divided by (A + C + G + T), multiplied by 100. Unknown N bases are excluded from this denominator; all unknown sequences report GC% as unavailable. The RNA result is a simple DNA-to-RNA symbol conversion, not a biological prediction.

## Run it

Requires Python 3.8 or newer. No external packages are required.

```bash
python biostudy.py --sequence ACGTACGN
python biostudy.py --fasta examples/demo.fasta --csv results.csv
python -m unittest -v
# Optional: Node.js tests for the interactive learning lab
node test-lab.js
```

The first example has a length of 8 bases and a GC content of 57.14% among its known bases.

## Why this project exists

Introductory biotechnology courses often teach DNA composition before introducing programming. This project provides transparent, readable calculations that students can compare against hand calculations and use with small example datasets.

## Current status

Initial educational release. It does not have established user adoption or a maintenance history yet. It is not a substitute for validated bioinformatics software or clinical analysis.

## Planned improvements

- Add support for other IUPAC ambiguity codes.
- Expand the interactive quiz with more practice questions.
- Add export options and accessibility improvements to the learning lab.
- Improve documentation and test coverage using student feedback.

## Contributing

Open an issue for a reproducible bug or educational feature suggestion. For a proposed change, describe its purpose, include a small test case, and run the tests before submitting a pull request.

This initial project was prepared with AI assistance. The maintainer should review and understand the code before publishing, verify examples, and maintain it as a real educational project.
