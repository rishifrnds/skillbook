# TOOLS_USED — honest log (13 Dec 2026, IST)

| Tool | What it did | Result | Failures / caveats |
|---|---|---|---|
| Firecrawl self-hosted (localhost:3002 **/v2/scrape**) | 103 curated primary URLs (scripts/fc_urls.txt), 3 threads | **103/103 HTTP 200** (RAW/firecrawl/) | firecrawl-api-1 container had exited (code 1, ~29 h earlier); restarted with `docker start firecrawl-api-1`, other containers were up. Some pages were thin (Glean agent-library.md 306 chars, InnerSource Microsoft case 59 chars, SkillsMP blocked) |
| Scrapling (Fetcher, stealthy headers) | all 359 discovery URLs from 72 web searches + curated lists | 347/359 OK (RAW/scrapling/) | 403: skillsmp.com (x3), getapp, O'Reilly; 401 WSJ; 404 Glean .md; 502 MS techcommunity; 1 ERR (LF slides) |
| Crawl4AI | 20 JS-heavy catalog/home pages (skills.sh, Tessl, Glama, mcp.so, LobeHub, Dify marketplace, ChatGPT GPTs, Docker MCP hub, ClawHub ...) | 15/20 200; 4 redirects (301/308) not followed into content; 1 x 403 (skillsmp) | — |
| REA (headless Playwright Chromium on :9333) | analyze-web-bundle + inspect-web-page on skills.sh, SkillsMP, Tessl registry, Glama, PromptHub, LobeHub | 6/6 bundles + inspects (RAW/rea/); skills.sh bundle shows Next.js/React, Glama React | Chrome started by this run (user-data-dir /tmp/rea-skm); SkillsMP page was the block page |
| craft-anything-cli (env.sh sourced, clean-room, ca_capture.py) | product-structure captures of skills.sh, SkillsMP, Tessl | 3/3 rc=0 (RAW/craft-anything/) | used for page-structure evidence only; nothing copied |
| Docling | 7 PDFs (CSA SKILL.md poisoning note, CSA MCP tool-poisoning whitepaper, Skill-Inject arXiv 2602.20156, Adopting InnerSource (PayPal), M365 Agent Store practical guide, Roadie State of Backstage 2025) | 5 converted (RAW/docling/) | Roadie State of Backstage 2025 (27 MB) did not finish (process ended with no output, RapidOCR warnings); pdftotext run on all PDFs (RAW/pdftotext/). TELUS shadow-AI "PDF" URL returned HTML; Moderna HBS PDF not downloaded |
| ScrapeGraphAI (Groq gpt-oss-20b) | structured feature extraction on 5 texts (iflytek SkillHub README, Tessl, Glean sharing, PromptLayer identity, AgenticResourceRegistry README) | 5/5 returned JSON (RAW/scrapegraphai/sg.json) | input truncated to 14k chars, so it said "not stated" for ARR SSO although the README lists SAML SSO/SCIM later; not relied on without raw check |
| Agent Reach | doctor + Google News RSS, 14 queries | 874 news items (RAW/agent_reach/gnews_items.tsv) | leads only; Exa semantic search channel not configured |
| last30days (EXCLUDE_SOURCES=reddit; --search hackernews,github,web) | 7 topics | 7/7 rc=0 (RAW/last30days/) | thin recent evidence (tool's own note) |
| HN Algolia API | 18 queries x story/comment since 1 Jan 2025 | 1,708 hits (RAW/hn/all_hits.json) | fuzzy matches; used only as anecdotal signal |
| GitHub REST API (unauthenticated) | 10 repo searches + 19 repo metadata lookups; 4 README downloads | RAW/github/github.json, RAW/oss/ | stars as of 13 Dec 2026 |
| X connector (searchPostsAll) | 6 queries since 1 Nov 2026 | 104 posts (RAW/x_search.json) | mostly noise / promo; 2 posts quoted as framing only |
| yt-dlp | YouTube search metadata only, 6 queries | 72 rows (RAW/youtube/) | no transcripts (rule) |
| WebSearch | 72 discovery queries | RAW/websearch/ws1.json, ws2.json | Reddit/YouTube URLs excluded from scraping |

**Not done / limits:** no sign-ups (Tessl, Glean, Claude, Cursor, PromptHub trials not tested hands-on, so all feature claims are vendor docs); no contact with anyone; nothing posted; no Reddit scraping; no paid sources (WSJ 401 skipped); LinkedIn bodies not read.
