from ddgs import DDGS

def web_search(query: str) -> str:
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=3))
    return "\n".join(f"{r['title']}: {r['body']}" for r in results)
