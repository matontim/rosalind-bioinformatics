with open('rosalind_dna.txt', 'r') as file:
    dna = file.read()

a = dna.count('A')
c = dna.count('C')
g = dna.count('G')
t = dna.count('T')

print(f"{a} {c} {g} {t}")
