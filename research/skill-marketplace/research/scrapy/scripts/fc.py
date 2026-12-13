import sys,json,requests,re,os,time
from concurrent.futures import ThreadPoolExecutor
os.chdir('/workspace/skill-marketplace/research/scrapy'); os.makedirs('RAW/firecrawl',exist_ok=True)
urls=open('scripts/fc_urls.txt').read().split()
log=open('RAW/firecrawl/log.tsv','w')
def go(u):
    slug=re.sub(r'[^A-Za-z0-9]+','_',u.split('//')[-1])[:100]
    try:
        r=requests.post('http://localhost:3002/v2/scrape',json={'url':u,'formats':['markdown','links'],'timeout':90000},timeout=150)
        j=r.json(); md=(j.get('data') or {}).get('markdown') or ''
        open(f'RAW/firecrawl/{slug}.md','w').write(md)
        return f'{r.status_code}\t{len(md)}\t{u}'
    except Exception as e: return f'ERR\t0\t{u}\t{str(e)[:120]}'
with ThreadPoolExecutor(3) as ex:
    for line in ex.map(go,urls): print(line,flush=True); log.write(line+'\n'); log.flush()
print('FCDONE')
