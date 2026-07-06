print("===============================")
print("Bioinformatics Pipeline V1") 
print("===============================")   

file = open("Lesson_05/human_dna.txt")

dna = file.read()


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


gc = (dna.count("G") + dna.count("C")) / len(dna) * 100

print("\nGC Content:", gc, "%")

print("GC Content:", round(gc, 2), "%")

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


rna = ""

for base in dna:
 
   if base == "T":
    rna = rna + "U" 
  
   else:
       rna = rna + base

print("RNA Sequence:", rna)