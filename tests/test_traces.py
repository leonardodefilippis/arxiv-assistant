"""Tests for traces.py. Files are written to a temporary folder given by pytest."""

import json

from traces import make_trace, save_trace

PAPERS = [{"id": "2502.02545", "title": "A paper", "abstract": "..."}]


def test_trace_is_saved_and_checks_citations(tmp_path):
    trace = make_trace(
        mode="one-shot",
        model="a-model",
        system_prompt="Some rules.",
        question="A question?",
        reply="See [2502.02545] and [9999.99999].",
        papers=PAPERS,
        input_tokens=100,
        output_tokens=10,
        details={"query": 'abs:"a"'},
    )

    path = save_trace(trace, runs_dir=tmp_path)

    saved = json.loads(path.read_text())
    assert saved == trace
    assert saved["query"] == 'abs:"a"'
    assert saved["cited_valid"] == ["2502.02545"]
    assert saved["cited_invalid"] == ["9999.99999"]
    assert path.name.endswith("_one-shot.json")
