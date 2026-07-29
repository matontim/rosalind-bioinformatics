Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> def compute_gc(fasta_text): 
...     sequences = {} 
...     current_id = None 
...     for line in fasta_text.strip().splitlines(): 
...         if line.startswith(">"): 
...             current_id = line[1:] 
...             sequences[current_id] = "" 
...         else: 
...             sequences[current_id] += line.strip() 
...     gc_content = {} 
...     for seq_id, seq in sequences.items(): 
...         gc_count = seq.count('G') + seq.count('C') 
...         gc_content[seq_id] = (gc_count / len(seq)) * 100 
...     max_id = max(gc_content, key=gc_content.get) 
...     print(max_id) 
...     print(f"{gc_content[max_id]:.6f}")
... 
>>> with open(r"\\Cifshd\homedir$\rosalind-bioinformatics\data\rosalind_gc.txt", 'r') as f: 
...     compute_gc(f.read())
... 
Rosalind_4659
52.127660
