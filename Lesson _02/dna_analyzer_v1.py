print("================================")
print("🧬 DNA Analyzer v1")
print("================================")

dna = input("Enter your DNA sequence: ")

print()
print("DNA Sequence:", dna)

print("Length:", len(dna))

print("Number of A:", dna.count("A"))
print("Number of T:", dna.count("T"))
print("Number of G:", dna.count("G"))
print("Number of C:", dna.count("C"))
print( "Analyses complete")
print("GC Count:", dna.count("G") + dna.count("C"))
print("====================================")
print("student information")
print("=====================================")

name = input("enter your name")
Age = input("enter your age")
favourite_gene = input("enter your favourite gene")
country = input("what country do you live in")

print("Name:", name)
print("Age:", Age)
print("Favourite gene:", favourite_gene)
print("Country:", country)