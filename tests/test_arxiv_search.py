"""Tests for parse_feed, run offline on a saved arXiv response.

The file tests/data/sample_feed.xml contains two papers:
    2502.02545       a modern id  (Optimal Spectral Transitions ...)
    hep-th/9711200   an old-style id (Maldacena, 1997)
"""

from pathlib import Path

from arxiv_search import parse_feed

SAMPLE_FEED = Path(__file__).parent / "data" / "sample_feed.xml"


def load_papers_by_id() -> dict[str, dict]:
    """Parse the saved feed and return {paper id: paper dict}."""
    papers = parse_feed(SAMPLE_FEED.read_text())
    return {paper["id"]: paper for paper in papers}


def test_number_of_papers():
    papers = load_papers_by_id()
    assert len(papers) == 2


def test_modern_paper():
    paper = load_papers_by_id()["2502.02545"]
    assert (
        paper["title"]
        == "Optimal Spectral Transitions in High-Dimensional Multi-Index Models"
    )
    assert paper["published"] == "2025-02-04"
    assert paper["url"] == "https://arxiv.org/abs/2502.02545"


def test_old_style_id():
    paper = load_papers_by_id()["hep-th/9711200"]
    assert paper["id"] == "hep-th/9711200"
    assert paper["url"] == "https://arxiv.org/abs/hep-th/9711200"


def test_text_is_clean():
    for paper in load_papers_by_id().values():
        for entry in ["abstract", "title"]:
            text = paper[entry]
            assert "\n" not in text
            assert "  " not in text
            assert text == text.strip()


def test_authors():
    paper = load_papers_by_id()["2502.02545"]
    assert isinstance(paper["authors"], list)
    assert paper["authors"][0] == "Leonardo Defilippis"
