"""Tests for citations.py. No network and no API key needed."""

from citations import (
    check_citations,
    citation_report,
    extract_citations,
    format_references,
)

# Hand-written papers with the same keys as parse_feed returns.
PAPERS = [
    {
        "id": "2502.02545",
        "title": "Optimal Spectral Transitions",
        "authors": ["Ann Lee", "Bo Chen", "Cy Roy", "Di Wu"],
        "published": "2025-02-04",
        "abstract": "...",
        "url": "https://arxiv.org/abs/2502.02545",
    },
    {
        "id": "hep-th/9711200",
        "title": "The Large N Limit",
        "authors": ["Juan Maldacena"],
        "published": "1997-11-27",
        "abstract": "...",
        "url": "https://arxiv.org/abs/hep-th/9711200",
    },
]


def test_single_citation():
    assert extract_citations("X is true [2502.02545].") == ["2502.02545"]


def test_several_ids_in_one_bracket():
    assert extract_citations("X is true [hep-th/9711200, 2502.02545].") == [
        "hep-th/9711200",
        "2502.02545",
    ]


def test_duplicates_and_order():
    assert extract_citations(
        "X is true [hep-th/9711200]. Y is also true [2502.02545]. Z is false [hep-th/9711200]"
    ) == ["hep-th/9711200", "2502.02545"]


def test_brackets_that_are_not_citations():
    assert extract_citations("X is true [2502.02545]. Y is false [1].") == [
        "2502.02545"
    ]


def test_versioned_id_is_extracted_and_reported_invalid():
    cited = extract_citations("X is true [2502.02545v3].")
    assert cited == ["2502.02545v3"]
    assert check_citations(cited, PAPERS) == ([], ["2502.02545v3"])


def test_valid_id_order():
    cited = ["hep-th/9711200", "2502.02545"]
    assert check_citations(cited, PAPERS) == (["hep-th/9711200", "2502.02545"], [])


def test_invented_id_is_invalid():
    cited = extract_citations("X is true [2502.02545]. Y is false [2501.04321].")
    assert check_citations(cited, PAPERS) == (["2502.02545"], ["2501.04321"])


def test_references_order_and_content():
    valid_ids = ["hep-th/9711200", "2502.02545"]
    text = '[hep-th/9711200] Juan Maldacena, "The Large N Limit", 1997, https://arxiv.org/abs/hep-th/9711200\n[2502.02545] Ann Lee, Bo Chen, Cy Roy et al., "Optimal Spectral Transitions", 2025, https://arxiv.org/abs/2502.02545'
    assert format_references(valid_ids, PAPERS) == text


def test_citation_report_flags_invented_id():
    reply = "A holds [2502.02545]. B holds [2502.02545, 9999.99999]."
    report = citation_report(reply, PAPERS)
    lines = report.split("\n")
    assert len(lines) == 2
    assert lines[0].startswith("[2502.02545] Ann Lee, Bo Chen, Cy Roy et al.")
    assert lines[1] == "WARNING: cited ids not in the given papers: 9999.99999"


def test_citation_report_without_citations():
    assert citation_report("No relevant paper was found.", PAPERS) == ""
