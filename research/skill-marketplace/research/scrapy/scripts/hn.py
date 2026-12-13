import json,urllib.request,urllib.parse,time,os,html,re
D='/workspace/skill-marketplace/research/scrapy/RAW/hn'; os.makedirs(D,exist_ok=True)
qs=['agent skills','SKILL.md','skills.sh','claude skills','skill marketplace','mcp registry','malicious mcp','tool poisoning','prompt library','internal developer portal','backstage adoption','innersource','shadow ai','clawhub','custom gpts enterprise','copilot studio agents','glean agents','prompt management']
allc=[]
for q in qs:
  for tags in ['story','comment']:
    u='https://hn.algolia.com/api/v1/search?'+urllib.parse.urlencode({'query':q,'tags':tags,'hitsPerPage':60,'numericFilters':'created_at_i>1735689600'})
    try:
      j=json.load(urllib.request.urlopen(u,timeout=40))
      for h in j['hits']:
        allc.append({'q':q,'type':tags,'id':h.get('objectID'),'created_at':h.get('created_at'),'author':h.get('author'),'title':h.get('title') or h.get('story_title'),'points':h.get('points'),'num_comments':h.get('num_comments'),'link':'https://news.ycombinator.com/item?id='+str(h.get('objectID')),'text':re.sub('<[^>]+>',' ',html.unescape(h.get('comment_text') or h.get('story_text') or ''))[:2000]})
      print(q,tags,j['nbHits'],flush=True)
    except Exception as e: print('ERR',q,tags,e,flush=True)
    time.sleep(0.5)
json.dump(allc,open(D+'/all_hits.json','w')); print('HNDONE',len(allc))
