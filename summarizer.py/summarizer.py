"""ANiMExANiME Universe TECH - AI Text Summarizer (offline, extractive).
TF-IDF style sentence ranking. Stdlib only. No API key, no secrets.
Usage: python3 summarizer.py article.txt 3
       echo "long text..." | python3 summarizer.py - 2
"""
import math, re, sys
from collections import Counter
STOP=set("the a an and or of to in is are was were for on with as by at from this that it be has have had not but".split())
def sentences(text): return [s.strip() for s in re.split(r'(?<=[.!?])\s+', text.replace(chr(10),' ')) if len(s.strip())>20]
def words(s): return [w for w in re.findall(r'[a-z0-9]+', s.lower()) if w not in STOP and len(w)>2]
def summarize(text, n=3):
    sents=sentences(text)
    if len(sents)<=n: return sents
    freq=Counter(w for s in sents for w in words(s))
    maxf=max(freq.values()) if freq else 1
    scored=[]
    for i,s in enumerate(sents):
        ws=words(s); score=sum(freq[w]/maxf for w in ws)/math.sqrt(len(ws)+1)
        if i<2: score*=1.15
        scored.append((score,i,s))
    top=sorted(scored, reverse=True)[:n]
    return [s for _,_,s in sorted(top, key=lambda x:x[1])]
def main():
    if len(sys.argv)<2 or sys.argv[1] in ('-h','--help'):
        print(__doc__); print('Demo:', ' '.join(summarize(DEMO,2))); return
    text=sys.stdin.read() if sys.argv[1]=='-' else open(sys.argv[1],encoding='utf-8').read()
    n=int(sys.argv[2]) if len(sys.argv)>2 else 3
    print(' '.join(summarize(text,n)))
DEMO=("Artificial intelligence helps people learn faster. "
"Local AI models run privately on your own computer without sending data to the cloud. "
"Students use summarizers to understand long articles quickly. "
"Privacy matters because personal notes should stay personal. "
"Open source tools let everyone inspect how the AI works.")
if __name__=='__main__': main()
