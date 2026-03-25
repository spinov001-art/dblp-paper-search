"""DBLP Paper Search — Find any computer science paper via the free DBLP API."""
import requests, sys, json

BASE = "https://dblp.org/search/publ/api"

def search_papers(query: str, max_results: int = 10) -> list:
    resp = requests.get(BASE, params={"q": query, "format": "json", "h": max_results})
    resp.raise_for_status()
    hits = resp.json()["result"]["hits"].get("hit", [])
    papers = []
    for h in hits:
        info = h["info"]
        authors_raw = info.get("authors", {}).get("author", [])
        if isinstance(authors_raw, dict):
            authors_raw = [authors_raw]
        authors = [a.get("text", "") for a in authors_raw[:3]]
        papers.append({
            "title": info.get("title", ""),
            "year": info.get("year", "N/A"),
            "venue": info.get("venue", "N/A"),
            "authors": ", ".join(authors),
            "url": info.get("ee", info.get("url", ""))
        })
    return papers

def search_author(name: str) -> list:
    url = "https://dblp.org/search/author/api"
    resp = requests.get(url, params={"q": name, "format": "json", "h": 5})
    resp.raise_for_status()
    return resp.json()["result"]["hits"].get("hit", [])

if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "large language model"
    print(f"\n📚 Searching DBLP for: '{q}'\n")
    for p in search_papers(q):
        print(f"  [{p['year']}] {p['title']}")
        print(f"    Authors: {p['authors']}")
        print(f"    Venue: {p['venue']}\n")
