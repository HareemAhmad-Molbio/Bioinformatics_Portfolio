print("================================")
print("🧬 DNA Analyzer V2")
print("================================")

dna = input("Enter your DNA sequence: ")

print()

print("DNA:", dna)

print("Length:", len(dna))

print("A:", dna.count("A"))
print("T:", dna.count("T"))
print("G:", dna.count("G"))
print("C:", dna.count("C"))

print()

if "X" in dna:
    print("❌ Invalid DNA Sequence")
else:
    print("✅ Valid DNA Sequence")

print()

print("Analysis Complete")