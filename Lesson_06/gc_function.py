dna = "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"

def calculate_gc(dna):

    g = dna.count("G")
    c = dna.count("C")

    return ((g + c) / len(dna)) * 100

gc = calculate_gc(dna)

print("GC Content:", round(gc, 2), "%")