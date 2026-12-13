import json,os,sys,time,re
os.chdir('/workspace/skill-marketplace/research/scrapy'); os.makedirs('RAW/scrapegraphai',exist_ok=True)
from scrapegraphai.graphs import SmartScraperGraph
cfg={"llm":{"model":"groq/openai/gpt-oss-20b","api_key":os.environ["GROQ_API_KEY"],"temperature":0,"model_tokens":32000},"verbose":False,"headless":True}
P="Return JSON with key features: {product, self_hostable, sso, scim, rbac, approval_workflow, ratings_reviews, versioning, analytics, security_scanning, pricing}. For each give a short value taken only from the text, or 'not stated'."
res={}
for f in sys.argv[1:]:
    src=re.sub(r'\n\s*\n+','\n',open(f,errors='ignore').read())[:14000]
    try: r=SmartScraperGraph(prompt=P,source=src,config=cfg).run()
    except Exception as e: r={"error":str(e)[:300]}
    res[os.path.basename(f)]=r; print(f[-60:],str(r)[:200],flush=True); json.dump(res,open('RAW/scrapegraphai/sg.json','w'),indent=1,ensure_ascii=False); time.sleep(4)
print('SGDONE')
