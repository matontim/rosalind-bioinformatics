def hamming_distance(s, t):
    count = 0
    for i in range(len(s)):
        if s[i] != t[i]:
            count += 1
    return count

with open('rosalind_hamm.txt', 'r') as file:
    s, t = file.readlines()
    
hamming_distance(s, t)
