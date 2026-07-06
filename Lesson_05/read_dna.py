file = open("Lesson_05/human_dna.txt")

dna = file.read()

print(dna)

print("DNA Sequence:", dna)

print("\nLength:", len(dna))

print("\nNumber of A:", dna.count("A"))
print("\nNumber of T:", dna.count("T"))
print("\nNumber of G:", dna.count("G"))
print("\nNumber of C:", dna.count("C"))


g = dna.count("G")
c = dna.count("C")

print("G:",g)

print("C:",c)

print("Length:", len(dna))


gc = (dna.count("G") + dna.count("C")) / len(dna) * 100

print("\nGC Content:", gc, "%")

print("GC Content:", round(gc, 2), "%")