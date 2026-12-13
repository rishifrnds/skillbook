import os,asyncio,json,re
os.chdir('/workspace/skill-marketplace/research/scrapy'); os.makedirs('RAW/crawl4ai',exist_ok=True)
urls=open('scripts/c4_urls.txt').read().split()
async def c4():
    from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode
    log=open('RAW/crawl4ai/log.tsv','w')
    async with AsyncWebCrawler(config=BrowserConfig(headless=True)) as c:
        for u in urls:
            slug=re.sub(r'[^A-Za-z0-9]+','_',u.split('//')[-1])[:100]
            try:
                r=await c.arun(url=u,config=CrawlerRunConfig(cache_mode=CacheMode.BYPASS,wait_until='domcontentloaded',page_timeout=60000,delay_before_return_html=5.0))
                open(f'RAW/crawl4ai/{slug}.md','w').write(str(r.markdown) if r.markdown else '')
                log.write(f'{r.status_code}\t{len(str(r.markdown or ""))}\t{u}\n'); log.flush()
            except Exception as e:
                log.write(f'ERR\t0\t{u}\t{str(e)[:150]}\n'); log.flush()
asyncio.run(c4()); print('C4DONE')
