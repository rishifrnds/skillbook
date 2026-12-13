import json,urllib.request,urllib.parse,time,os
D='/workspace/skill-marketplace/research/scrapy/RAW/github'; os.makedirs(D,exist_ok=True)
H={'User-Agent':'scrapy-research','Accept':'application/vnd.github+json'}
qs=['skills marketplace','skill registry','agent skills hub','agent skills registry','prompt library self-hosted','skillhub agent','claude skills marketplace','mcp registry self-hosted','prompt management self-hosted','skill marketplace enterprise']
out={}
for q in qs:
  u='https://api.github.com/search/repositories?'+urllib.parse.urlencode({'q':q,'sort':'stars','order':'desc','per_page':15})
  try:
    j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40))
    out[q]=[{'full_name':i['full_name'],'url':i['html_url'],'stars':i['stargazers_count'],'license':(i.get('license') or {}).get('spdx_id'),'pushed_at':i['pushed_at'],'desc':(i.get('description') or '')[:200]} for i in j.get('items',[])]
    print(q,j.get('total_count'),flush=True)
  except Exception as e: print('ERR',q,e,flush=True)
  time.sleep(7)
repos=['akshaymhetre/intra-skills','saker-ai/skillhub','iflytek/SkillHub','marin-ai-tech/skillforge','nanoinfraorg/skills-server','lobehub/lobehub','langgenius/dify','open-webui/open-webui','agentskills/agentskills','vercel-labs/skills','modelcontextprotocol/registry','cisco-ai-defense/skill-scanner','invariantlabs-ai/mcp-scan','backstage/backstage','anthropics/skills','trailofbits/mcp-context-protector','sigstore/model-transparency','Azure/mcp-center','InnerSourceCommons/InnerSourcePatterns']
meta={}
for r in repos:
  try:
    i=json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/'+r,headers=H),timeout=40))
    meta[r]={'url':i['html_url'],'stars':i['stargazers_count'],'license':(i.get('license') or {}).get('spdx_id'),'pushed_at':i['pushed_at'],'created_at':i['created_at'],'desc':(i.get('description') or '')[:250]}
    print(r,i['stargazers_count'],flush=True)
  except Exception as e: print('ERR',r,e,flush=True)
  time.sleep(2)
json.dump({'search':out,'repos':meta},open(D+'/github.json','w'),indent=1); print('GHDONE')
