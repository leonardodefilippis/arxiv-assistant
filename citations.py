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
