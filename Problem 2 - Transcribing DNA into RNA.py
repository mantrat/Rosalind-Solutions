#Transcribing DNA into RNA
#rosalind2

def transcription(t):
    RNA = ''
    for x in t:
        if x == "T":
            RNA += "U"
        else:
           RNA += x
    return(RNA)


with open('Data/rosalind2.txt', 'r') as file:
    DNA = file.read()

print(transcription(DNA))