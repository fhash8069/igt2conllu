#raw = input ("enter the raw data")


import string as s
import re
import unicodedata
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

    def to_conllu(self):
        """Return this sentence as a CoNLL-U string, or None if alignment fails."""
        nfc = lambda x: unicodedata.normalize("NFC", x)

        # --- comment lines ---
        m = re.match(r"\((\d+)\)\s*(\w+)", self.sent_id)
        sent_id = f"{m.group(2).lower()}_{int(m.group(1)):03d}" if m else "unknown"

        # self.text is the original line, self.text_rom is the segmented line
        text = re.sub(r"^Original romanization:\s*", "", self.text).strip()

        lines = [
            f"# sent_id = {sent_id}",
            f"# text = {nfc(text)}",
            f"# translit = {nfc(self.text_rom)}",
            f"# translation = {nfc(self.translation.strip())}",
        ]

        # --- token rows ---
        for n, (word, gloss) in enumerate(self.Text_pairs, start=1):
            word, gloss = nfc(word), nfc(gloss)

            # alignment check: same number of morphemes in word and gloss
            if len(word.split("-")) != len(gloss.split("-")):
                print(f"SKIPPED {sent_id}: word {n} '{word}' vs gloss '{gloss}'")
                return None

            # pull out gender marker like (M) / (F)
            g = re.search(r"\((M|F)\)$", word)
            feats = "_"
            if g:
                feats = "Gender=" + ("Masc" if g.group(1) == "M" else "Fem")
                word = word[:g.start()]

            morphs = word                       # keeps hyphens
            form = word.replace("-", "")        # plain word
            lemma = word.split("-")[0]          # naive baseline: first morpheme

            misc = f"Morphs={morphs}|Gloss={gloss}"
            row = [str(n), form, lemma, "_", "_", feats, "_", "_", "_", misc]
            lines.append("\t".join(row))

        return "\n".join(lines) + "\n\n"

def write_conllu(sentences, out_path):
    written = skipped = 0
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        for sent in sentences:
            block = sent.to_conllu()
            if block is None:
                skipped += 1
            else:
                f.write(block)
                written += 1
    print(f"{written} converted, {skipped} skipped -> {out_path}")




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
    out = BASE_DIR / "output/dev.txt"
    out.parent.mkdir(exist_ok=True)
    write_conllu(agg, out)



rawclean(BASE_DIR / "data/RawTextBaseTest/apdV2_IGT.txt")

