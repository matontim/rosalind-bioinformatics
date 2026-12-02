# get codons
codons = {}
with open("rna_codon_table.txt", "r") as file:
    for line in file:
        codon, amino_acid = line.strip().split()
        codons[codon] = amino_acid

def translate(codons, rna):
    started = False
    protein = ''
    for i in range(0, len(rna), 3):
        codon = rna[i : i + 3]

        if codon == "AUG":
            started = True

        if started:
            if codon in ("UAG", "UGA", "UAA"):
                break
            if codon in codons:
                protein += codons[codon]

    return protein

with open("rosalind_prot.txt", "r") as file:
    mrna = file.read().strip()

print(translate(codons, mrna))
