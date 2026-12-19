"""Extract and check the citations in an LLM answer.

Kept separate from answer.py so it can be tested without an API key or network.
"""

import re

ARXIV_ID = re.compile(r"(?:\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})(?:v\d+)?")


def extract_citations(answer: str) -> list[str]:
    """Return the arXiv ids cited in `answer` as [id] or [id1, id2],
    in order of first appearance."""

    # Extract every text between square brackets
    bracket_contents = re.findall(r"\[([^\]]+)\]", answer)

    ids = []
    for content in bracket_contents:
        for piece in content.split(","):
            piece = piece.strip()
            if ARXIV_ID.fullmatch(piece) is not None and piece not in ids:
                ids.append(piece)
    return ids


def check_citations(
    cited: list[str], papers: list[dict]
) -> tuple[list[str], list[str]]:
    """Split the cited ids into (valid, invalid), keeping their order.

    An id is valid if it is the id of one of the papers given to the model.
    """

    id_set = {paper["id"] for paper in papers}
    valid_ids = [paper_id for paper_id in cited if paper_id in id_set]
    invalid_ids = [paper_id for paper_id in cited if paper_id not in id_set]

    return valid_ids, invalid_ids


def format_references(valid_ids: list[str], papers: list[dict]) -> str:
    """Return one reference line per id, in the order of `valid_ids`."""

    id_to_paper = {paper["id"]: paper for paper in papers}
    references = []
    for paper_id in valid_ids:
        paper = id_to_paper[paper_id]
        if len(paper["authors"]) <= 3:
            authors = ", ".join(paper["authors"])
        else:
            authors = ", ".join(paper["authors"][:3]) + " et al."
        references.append(
            f'[{paper_id}] {authors}, "{paper["title"]}", {paper["published"][:4]}, {paper["url"]}'
        )
    return "\n".join(references)


def citation_report(reply: str, papers: list[dict]) -> str:
    """Return the reference list for the ids cited in `reply`, built from `papers`,
    followed by a warning line if some cited ids are not in `papers`."""

    valid_ids, invalid_ids = check_citations(extract_citations(reply), papers)
    lines = []
    if valid_ids:
        lines.append(format_references(valid_ids, papers))
    if invalid_ids:
        lines.append(
            f"WARNING: cited ids not in the given papers: {', '.join(invalid_ids)}"
        )
    return "\n".join(lines)
