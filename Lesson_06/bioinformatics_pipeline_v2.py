def welcome():
    print("==============================")
    print(" Bioinformatics Pipeline v2 ")
    print("==============================")


def read_dna():

    with open("Lesson_05/human_dna.txt") as file:
        dna = file.read()

    return dna


def validate_dna(dna):
    valid = True

    for base in dna:

        if base == "A":
            pass

        elif base == "T":
            pass

        elif base == "G":
            pass

        elif base == "C":
            pass

        else:
            valid = False

    if valid:
        print("✅ Valid DNA Sequence")
    else:
        print("❌ Invalid DNA Sequence")


def count_bases(dna):
    print("Number of A:", dna.count("A"))
    print("Number of T:", dna.count("T"))
    print("Number of G:", dna.count("G"))
    print("Number of C:", dna.count("C"))


def calculate_gc(dna):
    g = dna.count("G")
    c = dna.count("C")

    return ((g + c) / len(dna)) * 100


def dna_to_rna(dna):

    rna = dna.replace("T", "U")

    return rna


def main():

    welcome()

    dna = read_dna()

    validate_dna(dna)

    count_bases(dna)

    gc = calculate_gc(dna)

    print("GC Content:", round(gc, 2), "%")

    rna = dna_to_rna(dna)

    print("RNA Sequence:", rna)

main()