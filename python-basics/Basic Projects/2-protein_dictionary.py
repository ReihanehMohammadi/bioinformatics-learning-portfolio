#in the dictionary below,
#(1)print name of the protein,
#(2)chang the name of the protein to Unknown,
#(3)delete the sequence of the protein from the dictionary,
#(4)print how many elements there are in the dictionary
#(5)add the new sequence 'MYTRAAVTYHWDECS' to the dictionary,
#(6)clear all the elemets and print the dictionary.
Protein = {'Uniprt_ID':'P1805','Name':'Regulatory A12','Seq':'MRAGWPKLDAGVM','Seq_length':13}
#(1)
print(Protein['Name'])
#(2)
Protein['Name'] = 'Unknown'
print(Protein)
#(3)
Protein.pop('Seq')
print(Protein)
#(4)
print(len(Protein))
#(5)
Protein['Seq']='MYTRAAVTYHWDECS'
print(Protein)
#(6)
Protein.clear()
print(Protein)
