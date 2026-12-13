cd /workspace/skill-marketplace/research/scrapy
source /workspace/tools/craft-anything-config/env.sh
for pair in "https://www.skills.sh/ skills_sh" "https://skillsmp.com/ skillsmp" "https://tessl.io/registry tessl"; do
 set -- $pair; mkdir -p RAW/craft-anything/$2; timeout 420 python3 /workspace/school-sop/scripts/ca_capture.py "$1" /workspace/skill-marketplace/research/scrapy/RAW/craft-anything/$2 > RAW/craft-anything/$2.log 2>&1; echo "$2 rc=$?"
done
echo CADONE