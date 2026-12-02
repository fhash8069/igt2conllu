#raw = input ("enter the raw data")


import string as s
from pathlib import Path

punc = s.punctuation
BASE_DIR = Path(__file__).resolve().parent
class IGT_p:
    def __init__(self, sent_id, text_rom, text, Text_Pairs, translation ):
        self.sent_id = sent_id
        self.text_rom = text_rom
        self.text = text
        self.Text_pairs = Text_Pairs
        self.translation = translation
        

    def dsp(self):
        print("\n ~~~~~~~~~~~~~~~~`")
        print("#sent id: ", self.sent_id)
        print("#test: ", self.text)
        print("#romanization: ", self.text_rom)
        print("#tranlation: ", self.translation)
        print("# text pairs", self.Text_pairs)
        print(" ~~~~~~~~~~~~~~~~` \n")


def base_IGT_sep(rawLin):
    agg = []
    
    i = 0
    while i  < len(rawLin):
        print(i)
        if rawLin[i][1] in s.digits:

            t_sent_id = rawLin[i].rstrip("\n")
            t_txt_rom = rawLin[i+1].rstrip("\n")
            t_txt = rawLin[i+3].rstrip("\n")
            t_gloss = rawLin[i+4].rstrip("\n")
            t_translation = rawLin[i+5].rstrip("\n")

            #clean 
            t_txt = t_txt.split()
            t_gloss = t_gloss.split()
            t_txt_pairs = list(zip(t_txt, t_gloss))


            #print([t_sent_id,t_txt_rom,t_txt, t_gloss,t_translation])
            agg.append(IGT_p(t_sent_id," ".join(t_txt),t_txt_rom, t_txt_pairs,t_translation,))

        i+=7

    #print(agg)
    return agg

def rawclean(file):
    # gets all lins into a list
    with open(file, 'r', encoding="utf-8") as f:
        lin = f.readlines()

    print(lin, len(lin))
    # sepirator
    agg = base_IGT_sep(lin)
    for x in agg:
        x.dsp()
    #print(agg)



rawclean(BASE_DIR / "data/RawTextBaseTest/apdV2_IGT.txt")

