import os,re,time
os.chdir('/workspace/skill-marketplace/research/scrapy'); os.makedirs('RAW/scrapling',exist_ok=True)
from scrapling.fetchers import Fetcher
urls=open('scripts/urls.txt').read().split()
log=open('RAW/scrapling/log.tsv','w')
for u in urls:
    slug=re.sub(r'[^A-Za-z0-9]+','_',u.split('//')[-1])[:100]
    try:
        p=Fetcher.get(u,stealthy_headers=True,timeout=40)
        txt=p.get_all_text(separator='\n',ignore_tags=('script','style','noscript')) if hasattr(p,'get_all_text') else ''
        open(f'RAW/scrapling/{slug}.txt','w').write(str(txt))
        st=getattr(p,'status',None); log.write(f'{st}\t{len(str(txt))}\t{u}\n'); log.flush()
    except Exception as e:
        log.write(f'ERR\t0\t{u}\t{str(e)[:150]}\n'); log.flush()
    time.sleep(0.4)
print('SCDONE')
