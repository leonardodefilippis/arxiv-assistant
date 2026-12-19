"""Save each run as a JSON file in runs/, so that runs can be read and compared later.

A trace holds everything needed to judge a run without running it again: the question,
the prompt, the papers the model saw (with their abstracts), the reply, the result of
the citation check, and the token counts.
"""

import json
from datetime import UTC, datetime
from pathlib import Path

from citations import check_citations, extract_citations

RUNS_DIR = Path("runs")


def make_trace(
    mode: str,
    model: str,
    system_prompt: str,
    question: str,
    reply: str,
    papers: list[dict],
    input_tokens: int,
    output_tokens: int,
    details: dict,
) -> dict:
    """Collect one run into a dict. `details` holds what is specific to the mode."""

    valid_ids, invalid_ids = check_citations(extract_citations(reply), papers)
    return {
        "timestamp": datetime.now(UTC).isoformat(timespec="seconds"),
        "mode": mode,
        "model": model,
        "question": question,
        **details,
        "reply": reply,
        "cited_valid": valid_ids,
        "cited_invalid": invalid_ids,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "papers": papers,
        "system_prompt": system_prompt,
    }


def save_trace(trace: dict, runs_dir: Path = RUNS_DIR) -> Path:
    """Write `trace` to a new JSON file in `runs_dir` and return its path."""

    runs_dir.mkdir(exist_ok=True)
    stamp = datetime.now(UTC).strftime("%Y%m%d-%H%M%S-%f")
    path = runs_dir / f"{stamp}_{trace['mode']}.json"
    path.write_text(json.dumps(trace, indent=2, ensure_ascii=False) + "\n")
    return path
