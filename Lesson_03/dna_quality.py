dna = input("Enter DNA sequence")

print()

g = dna.count("G")
c = dna.count("C")
length = len(dna)

gc = (g + c) / length * 100

print("G:", g)
print("C:", c)
print("Length:", length)
print("GC Content:", round(gc, 2), "%")

if gc >= 60:
    print("GC-rich")

elif gc >= 40 and gc < 60:
    print("Balanced")

else:
    print("AT-rich")