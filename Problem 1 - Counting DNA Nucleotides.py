#Counting DNA Nucleotides
#rosalind2

def counter(s):
    A,T,C,G=0,0,0,0
    for x in s:
        if x == 'A':
            A += 1
        elif x == 'T':
            T += 1
        elif x == 'C':
            C += 1
        elif x == 'G':
            G += 1
    return str(A)+' '+str(C)+' '+str(G)+' '+str(T)


with open('Data/rosalind1.txt') as file:
    DNA = file.read()

print(counter(DNA))
