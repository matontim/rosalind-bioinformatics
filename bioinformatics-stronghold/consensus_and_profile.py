from collections import Counter

def consensus_and_profile(sequences):
	n = len(sequences[0])
	bases = ["A", "C", "G", "T"]
	profile = {b: [0] * n for b in bases}

	for j in range(n):
		col_counts = Counter(s[j] for s in sequences)
		for b in bases:
			profile[b][j] = col_counts[b]
		consensus = "".join(
                        max(bases, key=lambda b: profile[b][j]) for j in range(n)
                )
	lines = [consensus]
	for b in bases:
                row = " ".join(str(count) for count in profile[b])
                lines.append(f"{b}: {row}")

	return "\n".join(lines)

with open('rosalind_cons.txt', 'r') as file:
	sequences = []
	for line in file:
		line = line.strip()
		if line.startswith(">"):
			sequences.append("")
		else:
			sequences[-1] += line
			

print(consensus_and_profile(sequences))
