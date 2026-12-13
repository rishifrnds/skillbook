mkdir -p /workspace/skill-marketplace/research/scrapy/RAW/agent_reach; cd /workspace/skill-marketplace/research/scrapy/RAW/agent_reach
source /home/box/scrape-venv/bin/activate
agent-reach doctor > doctor.txt 2>&1
python3 - <<'PY'
import urllib.parse,urllib.request,time,xml.etree.ElementTree as ET
qs=["agent skills marketplace","Claude skills enterprise","malicious skills ClawHub","malicious MCP server","MCP registry enterprise","internal GPT store employees","prompt library employees","shadow AI employees","Backstage developer portal adoption","innersource program","Copilot agent store","Gemini Enterprise agent gallery","Glean agents","skills registry JFrog"]
out=open('gnews_items.tsv','w')
for q in qs:
    u='https://news.google.com/rss/search?q='+urllib.parse.quote(q)+'&hl=en-US&gl=US&ceid=US:en'
    try:
        x=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read(); n=0
        for it in ET.fromstring(x).iter('item'):
            out.write('\t'.join([q,it.findtext('title') or '',it.findtext('pubDate') or '',it.findtext('link') or ''])+'\n'); n+=1
        print(q,'ok',n,flush=True)
    except Exception as e: print(q,'ERR',e,flush=True)
    time.sleep(2)
PY
echo ARDONE