with open('rosalind_rna.txt', 'r') as file:
    t = file.read()

u = t.replace('T', 'U')
print(u)
