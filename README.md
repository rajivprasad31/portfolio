# Rajiv Prasad: Portfolio

A portfolio site that I am building in public to practise forward deployed engineering.

**Live site:** https://portfolio.rajiv-sony31.workers.dev

## Built so far
- Static page with HTML and CSS
- Hosted on Cloudflare Workers
- Automatic deployment on every commit to the main branch

## Planned
- Python API and database for enquiries
- AI assistant that answers questions about my work
- ServiceNow integration
- MCP server for my project list

## Structure
- `site/`: web pages and styles
- `wrangler.jsonc`: deployment settings

## API

`GET /api/health` returns the status and current UTC time. Code: `api/src/entry.py`.

## Run locally

Needs uv and Node.js.

```bash
uv run pywrangler dev
```

Open http://localhost:8787

## Deploy

Push to the main branch. Cloudflare runs `uv run pywrangler deploy`.