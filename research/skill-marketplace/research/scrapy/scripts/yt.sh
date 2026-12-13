mkdir -p /workspace/skill-marketplace/research/scrapy/RAW/youtube; cd /workspace/skill-marketplace/research/scrapy/RAW/youtube
source /home/box/scrape-venv/bin/activate
for q in "agent skills SKILL.md enterprise" "claude skills marketplace team" "MCP registry enterprise governance" "Backstage adoption lessons" "innersource program lessons" "malicious agent skills"; do
 slug=$(echo "$q" | tr ' ' '_' | tr -cd 'a-zA-Z0-9_.')
 timeout 180 yt-dlp --flat-playlist --dump-json "ytsearch12:$q" > $slug.jsonl 2>/dev/null; echo "$q $(wc -l < $slug.jsonl)"
done
echo YTDONE