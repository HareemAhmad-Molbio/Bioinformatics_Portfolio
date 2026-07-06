dna = input("Enter DNA sequence: ")

rna = ""

for base in dna:
 
   if base == "T":
    rna = rna + "U" 
  
   else:
       rna = rna + base

print("RNA Sequence:", rna)