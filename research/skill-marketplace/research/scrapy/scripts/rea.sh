mkdir -p /workspace/skill-marketplace/research/scrapy/RAW/rea; cd /workspace/skill-marketplace/research/scrapy/RAW/rea
export PATH=$HOME/.local/bin:$PATH
E=http://127.0.0.1:9333
for pair in "https://www.skills.sh/ skills_sh" "https://skillsmp.com/ skillsmp" "https://tessl.io/registry tessl" "https://glama.ai/mcp/servers glama" "https://www.prompthub.us/ prompthub" "https://lobehub.com/agent lobehub"; do
  set -- $pair
  tid=$(curl -s -X PUT "$E/json/new?$1" | python3 -c "import json,sys;print(json.load(sys.stdin)['id'])")
  sleep 10
  timeout 150 rea analyze-web-bundle $E $tid --observation-ms 3000 --format json > $2_bundle.json 2> $2_bundle.err
  timeout 150 rea inspect-web-page $E $tid --observation-ms 2000 --include-accessibility-text --format json > $2_inspect.json 2> $2_inspect.err
  echo "$2 bundle=$(wc -c < $2_bundle.json) inspect=$(wc -c < $2_inspect.json)"
  curl -s "$E/json/close/$tid" >/dev/null
done
echo READONE