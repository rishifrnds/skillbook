mkdir -p /workspace/skill-marketplace/research/scrapy/RAW/last30days; cd /workspace/skill-marketplace/research/scrapy/RAW/last30days
export EXCLUDE_SOURCES=reddit
for q in "agent skills marketplace" "SKILL.md security" "MCP registry enterprise" "internal prompt library" "Claude Code plugin marketplace" "malicious agent skills" "Backstage adoption"; do
 slug=$(echo "$q" | tr ' ' '-' | tr 'A-Z' 'a-z' | tr -cd 'a-z0-9-')
 timeout 600 python3 /home/box/scrape-tools/last30days-skill/skills/last30days/scripts/last30days.py "$q" --search hackernews,github,web --emit=compact > $slug.md 2> $slug.err; echo "$q rc=$? bytes=$(wc -c < $slug.md)"
done
echo L30DONE