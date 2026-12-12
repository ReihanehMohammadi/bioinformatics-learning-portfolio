name = "Reihaneh mohammadi"
print(name.title())
print(name.upper())
name_upper="REIHANEH MOHAMMADI"
print(upper_name.lower())
text_1="I am a coder"
text_2=text_1.replace('coder' , 'pythonist'))
print(text_1,text_2)
#or
text_1 +'\n'+ text_2
--------------------------
#DNA-->mRNA
dna_seq='CGTTT'
mRNA_seq=dna_seq.replace('T','U')
-------------------------
#%GC
dna_seq='AACTGGGTACT'
C=dna_seq.count('C')
G=dna_seq.count('G')
A=dna_seq.count('A')
T=dna_seq.count('T')
GC_content=(G+C)/len(dna_seq)*100
print(GC_content)
---------------------------
my_protein='MKSLFSP'
Ser_cont=my_protein.count('S')/len(my_protein)*100
print(Ser_cont)
#Rounding to 3 decimal places(رند کردن تا 3 رقم اعشار)
print(rond(Ser_cont,3))
print("Serin content", rond(Ser_cont,3))
print("Serin content =", str(rond(Ser_cont,3)))
---------------------------------------------------
#finding start codon
dna="TAAATTCCAGGGTGCGAAGAACAGACAGTAAAAGCTACGAGACCTTGGGGGTAGGACACTTGCACAAGTGTGACCGAGTTTGATTGTAAAGAAGTGGGACACAATGACATCCGGCAATACTGACCAGCGCCTCGACCACCTTCTAAGCGCCGTGGAAAGCGAATTTCAGAAGGGTAGTGAGAAAGGGGATGCTTCGGAGCGGGACATTAAGATTGGACTGGAAGATGTTGATCTCTGGATGAAATTTAAAGAACTCACCAACGAAATGATAGTAACCAAAACCGGCAGGTGCGTGAATGGTCTTGGCCTTGCTTACTTAAGGATAAAAAGTGAGAGATCTAGCAAAGTTGCACAGCCAGCTGAAAAGAACGTTTGATACTCAATTATGCGCATGGAGCAATCGTCCACTTTTCGTTATTAGAAACACTACTAAGATGTTGAAAATATAGGCGAATAGAAATGTTCCGCTTGAAGAAAGTCATGCATTTATTCTCCTAGATCGTTTTTCCAAAACAGATGCATAAACCCATAAACGTGTTTTAGAAAAAAATAAATAAAACACACCGACATTAACTCCCTGATTGTA"
m_rna=dna.replace('T','U')
print(m_rna)
print(m_rna.find("AUG")) # = print(m_rna.index("AUG"))
#index=position
#when u ask find somthing, it means show the position, 103 = index = position
# if the answer is -1 it means there is no "...".
# the difference between .index vs .find : is there were no "..."; find: -1 , index: not find
-------------------------------------------------------------------------------------------------
dna_seq = "TACCGATATAG"
#from this sequence find and extract 5th charactor
fifth_nucleotide = dna_seq[4]
print(fifth_nucleotide) #or fifth_nucleotide = dna_seq[4]
#extract "CGA"
print(dna_seq[3:6])
#extract second last nucleotide
print(dna_seq[-2]) # or sec_last_nucl=dna_seq[-2]
#extract from characters 3 to the end
print(dna_seq[3:])
# extract all the characters
print(dna_seq[:])
#extract all the characters till -4th character
print(dna_seq[:-4])
------------------------------------------------
# omit the space
first_name = 'Reihaneh  '
last_name = '    Mohammadi'
print(first_name+last_name)
print(first_name.rstrip()+last_name.lstrip())
print(first_name+last_name.strip())
------------------------------------------------
massege = f"Hello,{first_name}{last_name}!"
print(massege)
-----------------------------------------------
