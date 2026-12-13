# skillbook control room (dashboard)

- Live page: https://claude.ai/artifact/L7GQ8dyGSZgHDfTdbcvTns
- Artifact slug: `9abd9647-034c-41a4-b3a3-70331b0ffac4`
- Source: `dashboard/index.html` (status snapshot is the `FEATURES`, `ISSUES`, `GTM`, `DOCS`, `DECS` arrays near the top of the script)
- Request queue: db collection `requests` (owner-only read and write). Each doc: `{kind, item, title, note, status: queued|working|done|blocked, reply, at}`
- Read the queue: `db_list` slug above, collection `requests`. Close a request: `db_write` update `requests/<id>` with `status` and `reply`.
- Local preview: `python -m http.server 8765 --directory dashboard`
