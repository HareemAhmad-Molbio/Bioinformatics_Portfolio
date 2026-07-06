# ==============================
# Bioinformatics FASTA Analyzer
# Lesson 07
# ==============================


def read_fasta():
    """Read a FASTA file and return the DNA sequence."""

    with open("Lesson_07/human_gene.fasta") as file:
        data = file.read()

    # Split the file into lines
    lines = data.split("\n")

    
    dna = "".join(lines[1:])

    return dna


def calculate_gc(dna):
    """Calculate GC content."""

    g = dna.count("G")
    c = dna.count("C")

    return ((g + c) / len(dna)) * 100


def dna_to_rna(dna):
    """Convert DNA sequence to RNA."""

def dna_to_rna(dna):
    return dna.replace("T", "U")


def main():

    # Read DNA sequence
    dna = read_fasta()

    print("==============================")
    print(" FASTA Sequence Information ")
    print("==============================")

    # Basic statistics
    print("Sequence Length:", len(dna))
    print("Number of A:", dna.count("A"))
    print("Number of T:", dna.count("T"))
    print("Number of G:", dna.count("G"))
    print("Number of C:", dna.count("C"))

    # GC Content
    gc = calculate_gc(dna)
    print("GC Content:", round(gc, 2), "%")

    # RNA Conversion
    rna = dna_to_rna(dna)

    print("\nRNA Sequence:")
    print(rna)


# Start the program
main()