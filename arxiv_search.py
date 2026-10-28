"""Search arXiv and return paper metadata and abstracts.

Usage:
    python arxiv_search.py 'abs:"scaling laws" AND cat:stat.ML' -n 5
"""

import argparse
import xml.etree.ElementTree as ET

import requests

API_URL = "https://export.arxiv.org/api/query"

# The arXiv response is Atom XML. Tags live in "namespaces"; this dict lets us
# write "atom:entry" instead of "{http://www.w3.org/2005/Atom}entry".
NAMESPACES = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}


def search_arxiv(query: str, max_results: int = 10) -> list[dict]:
    """Query the arXiv API and return a list of papers (see parse_feed)."""
    params = {
        "search_query": query,
        "max_results": max_results,
        "start": 0,
        "sortBy": "relevance",
    }
    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()
    return parse_feed(response.text)


def clean(text: str) -> str:
    return " ".join(text.split())


def parse_feed(xml_text: str) -> list[dict]:
    """Turn the Atom XML returned by arXiv into a list of dicts.

    Each dict has the keys:
        id         e.g. "2506.09648"  (no "http://arxiv.org/abs/", no "v2")
        title      str, on one line
        authors    list of str
        published  "YYYY-MM-DD"
        abstract   str, on one line
        url        link to the abstract page
    """

    root = ET.fromstring(xml_text)
    papers = []
    for entry in root.findall("atom:entry", NAMESPACES):
        title = clean(entry.find("atom:title", NAMESPACES).text)
        authors = [
            name.text for name in entry.findall("atom:author/atom:name", NAMESPACES)
        ]
        published = entry.find("atom:published", NAMESPACES).text[:10]
        abstract = clean(entry.find("atom:summary", NAMESPACES).text)
        raw_id = entry.find("atom:id", NAMESPACES).text
        paper_id = raw_id.removeprefix("http://arxiv.org/abs/").rsplit("v", 1)[0]
        url = f"https://arxiv.org/abs/{paper_id}"
        papers.append(
            {
                "id": paper_id,
                "title": title,
                "authors": authors,
                "published": published,
                "abstract": abstract,
                "url": url,
            }
        )
    return papers


def print_paper(paper: dict) -> None:
    authors = ", ".join(paper["authors"][:3])
    if len(paper["authors"]) > 3:
        authors += " et al."
    print(f"[{paper['id']}] {paper['title']}")
    print(f"    {authors} ({paper['published']})")
    print(f"    {paper['url']}")
    print(f"    {paper['abstract'][:300]}...")
    print()


def main() -> None:
    parser = argparse.ArgumentParser(description="Search arXiv.")
    parser.add_argument("query", help="arXiv query, e.g. 'ti:\"double descent\"'")
    parser.add_argument("-n", "--max-results", type=int, default=5)
    args = parser.parse_args()

    papers = search_arxiv(args.query, args.max_results)
    print(f"Found {len(papers)} papers.\n")
    for paper in papers:
        print_paper(paper)


if __name__ == "__main__":
    main()
