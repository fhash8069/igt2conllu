#raw = input ("enter the raw data")


import string as s
from pathlib import Path

punc = s.punctuation
#C:/Users/faisa/test/foller/rawf.txt
#C:\Users\faisa\OneDrive\Desktop\github\igt2conllu\data\RawTextBaseTest
#data/RawTextBaseTest/apdV2_IGT
BASE_DIR = Path(__file__).resolve().parent
def rawclean(file):
    
    with open(file, 'r', encoding="utf-8") as f:
        lin = f.readlines()

    print(lin)
"""
    cleanf =[]
    for x in lin:
        isgood = True
        x.strip().replace('\n', '')
        if not x.isascii():
            isgood = False
        if " " in x or "·" in x:
            isgood = False


        
        if len(x) > 3 and len(x) < 5:
            isgood = False

        for char in x:
            if isgood:
                if char in punc and not "." and not "_":
                    isgood = False
                if char.isupper():
                    isgood = False
                    #print(x)
                    break
        
        if isgood:
            cleanf.append(x)

            
"""  


rawclean(BASE_DIR / "data/RawTextBaseTest/apdV2_IGT.txt")

"""
l1 = rawclean("rawf.txt")
l2 = rawclean("rawng.txt")
l3 = []
with open("C:/Users/faisa/test/foller/pass.txt", "r", encoding="utf-8") as f:
    orgs = f.readlines()


for x in l2:
    if x not in l1 and x not in orgs:
        l3.append(x)
print(len(l3))

with open("C:/Users/faisa/test/foller/output.txt", "w", encoding="utf-8") as f:
    for x in l3:
        f.write(x)



#IF S(PAST FOLLWERS) IS NOT IN L(CURRENT) ADD TO OUTPUT 2
def p2(s,l):
    l1 = rawclean(l)
    l2 = rawclean(s)
    l3 = []
    with open("C:/Users/faisa/test/foller/pass.txt", "r", encoding="utf-8") as f:
        orgs = f.readlines()


    for x in l2:
        if x not in l1 and x not in orgs:
            l3.append(x)
    print(len(l3))

    with open("C:/Users/faisa/test/foller/output2.txt", "w", encoding="utf-8") as f:
        for x in l3:
            f.write(x)

p2("5726.txt", "81926.txt")



"""

