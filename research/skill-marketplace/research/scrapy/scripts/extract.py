import sys,re,os,glob
D='/workspace/skill-marketplace/research/scrapy/RAW/firecrawl'
pat=re.compile(sys.argv[1],re.I); files=sys.argv[2].split(','); n=int(sys.argv[3])
for key in files:
    fs=[f for f in glob.glob(D+'/*.md') if key in os.path.basename(f)]
    for f in fs[:1]:
        t=open(f,errors='ignore').read()
        lines=[l.strip() for l in re.split(r'\n+',t) if pat.search(l) and 30<len(l.strip())]
        seen=set(); out=[]
        for l in lines:
            k=l[:80]
            if k in seen: continue
            seen.add(k); out.append(l[:230])
        print('###',os.path.basename(f)[:70]); print('\n'.join('- '+x for x in out[:n]))
