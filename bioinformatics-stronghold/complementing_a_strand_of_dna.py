with open('rosalind_revc.txt', 'r') as file:
    dna_strand = file.read()

reverse = dna_strand[::-1]
mapping = str.maketrans({'A':'T', 'T':'A', 'G':'C', 'C':'G'})
compliment = reverse.translate(mapping)
print(compliment)
