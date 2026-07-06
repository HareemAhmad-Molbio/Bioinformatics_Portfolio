# FASTA Reader & Analyzer

## Overview

This project reads a DNA sequence from a FASTA file and performs basic bioinformatics analysis.

## Features

- Read a FASTA file
- Remove the FASTA header
- Calculate sequence length
- Count A, T, G, and C nucleotides
- Calculate GC content
- Convert DNA to RNA

## Input

Example FASTA file:

```text
>Human TP53 Gene
ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG
```

## Output

```
==============================
 FASTA Sequence Information
==============================

Sequence Length: 39
Number of A: 9
Number of T: 8
Number of G: 14
Number of C: 8

GC Content: 56.41 %

RNA Sequence:
AUGGCCAUUGUAAUGGGCCGCUGAAAGGGUGCCCGAUAG
```

## Technologies

- Python 3

## Skills Demonstrated

- File handling
- Functions
- Lists
- String manipulation
- FASTA parsing
- Basic bioinformatics