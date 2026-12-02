def mendel(k, m, n):
	# probability of recessive traits
	total = k + m + n
	recess = (n/total) * ((n-1) / (total-1))
	hetero = (m/total) * ((m-1) / (total-1))
	hr = (n/total) * (m / (total-1)) + (m/total) * (n / (total-1))

	Precess = recess + hetero * 1/4 + hr * 1/2
	return 1-Precess

with open ("rosalind_iprb.txt", "r") as file:
    line =file.readline().split()
    x, y, z= [int(n) for n in line]
    print(x, y, z)
file.close()
print(mendel(x, y, z))
