import re

def motif(s, t):
	positions = []
	for match in re.finditer(f'(?={t})', s):
		positions.append(match.start() +1)
	return positions

with open("rosalind_subs.txt", "r") as file:
	*first_lines, last_line = file
s = "".join(line.rstrip() for line in first_lines)
t = last_line.rstrip()
file.close()

print(*motif(s, t))
