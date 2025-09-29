import random

def genCharRanOrder (alphabet,number):
    # จำนวนสมาชิกไม่ซำ้ set
    alphabet = set(alphabet)
    results = []
    result = ""
    remaining = []
    
    for i in range(0,number-1):
        Minalphabet = alphabet[0]
        if (Minalphabet <= alphabet[i]):
            Minalphabet = alphabet[i]
            result += Minalphabet
        
        
        print("Out put",result)

    # for a in range (0,len(result)):
    #     if (result != results[i]):
    #         result.append(result)




def findMinPopMin(alphabet):
    MinAlphabet = "z"
    # หา alphabet ที่น้อยที่สุด
    for i in range(len(alphabet)):
        if (alphabet[i] <= MinAlphabet):
            Minalphabet = alphabet[i]
    # แล้วตัดออก
    alphabet = str(alphabet).replace(Minalphabet,"")

    return Minalphabet,alphabet
        

def Sort(alphabet): 
    SortAlphabet = "" 
    # เรียงลำดับจน alphabet หมด
    while alphabet:
        MinAlphabet, alphabet = findMinPopMin(alphabet)
        SortAlphabet += MinAlphabet
    return SortAlphabet


print(findMinPopMin("asdca"))
print(Sort("asdca"))
          
