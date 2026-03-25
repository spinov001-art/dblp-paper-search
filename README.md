# DBLP Paper Search Tool 📚

> Search every computer science paper ever published using the free DBLP API.

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![DBLP](https://img.shields.io/badge/DBLP-API-004B87.svg)](https://dblp.org/faq/How+to+use+the+dblp+search+API.html)

## Why DBLP?

DBLP is the largest index of computer science publications. The API is completely free:

- **6M+ CS publications** — conferences, journals, workshops
- **3M+ authors** indexed with disambiguation
- **No API key required** — completely open
- **Top CS venues**: NeurIPS, ICML, CVPR, ACL, SIGMOD, VLDB, OSDI, SOSP...

## Quick Start

```bash
pip install requests
python dblp_search.py "transformer attention mechanism"
```

## Usage

```python
import requests

query = "transformer attention"
url = f"https://dblp.org/search/publ/api?q={query}&format=json&h=10"
resp = requests.get(url).json()

hits = resp["result"]["hits"]["hit"]
for hit in hits:
    info = hit["info"]
    print(f"[{info.get('year', 'N/A')}] {info['title']}")
    print(f"  Authors: {info.get('authors', {}).get('author', [{}])[0].get('text', 'Unknown')}")
    print(f"  Venue: {info.get('venue', 'N/A')}")
    print()
```

## Features

| Feature | Description |
|---------|-------------|
| Paper search | Full-text search across 6M+ papers |
| Author search | Find researchers and all their papers |
| Venue search | Browse papers by conference/journal |
| Co-author graph | Discover research collaborations |
| BibTeX export | Get citations in BibTeX format |

## Rate Limits

- No API key needed
- Fair use: don't hammer the server
- Respectful rate: 1 request/second recommended

## Use Cases

- **Literature review** — find all papers on a topic in CS
- **Author analysis** — track a researcher's full publication list
- **Venue analysis** — see what's being published at NeurIPS, ICML, etc.
- **Citation tools** — auto-generate BibTeX references

## Related Tools

- [Academic Research Toolkit](https://github.com/spinov001-art/academic-research-toolkit) — All research APIs
- [OpenAlex Research Tool](https://github.com/spinov001-art/openalex-research-tool) — 250M+ academic works
- [ORCID Researcher Lookup](https://github.com/spinov001-art/orcid-researcher-lookup) — 18M+ researcher profiles
- [Europe PMC Tool](https://github.com/spinov001-art/europe-pmc-tool) — 40M+ biomedical papers

## Tutorial

📖 [Full tutorial on Dev.to](https://dev.to/spinov001) — Step-by-step guide.

## License

MIT — free for any use.
