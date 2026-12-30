"""Offline tests of the splitting rule of the faithfulness evaluation."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "evals"))

import faithfulness_items
from faithfulness import item_message, parse_label
from faithfulness_items import (
    build_altered,
    draw_controls,
    read_labels,
    sample_natural,
    split_reply,
    split_sentences,
    write_label_file,
)

PAPERS = [{"id": "1111.11111"}, {"id": "2222.22222"}]


def test_split_sentences_keeps_abbreviations_and_decimals():
    text = "Uses kernels, e.g. Gaussian ones, with i.i.d. Gaussian data. The rate is 1.5 in n. It is optimal."
    assert split_sentences(text) == [
        "Uses kernels, e.g. Gaussian ones, with i.i.d. Gaussian data.",
        "The rate is 1.5 in n.",
        "It is optimal.",
    ]


def test_split_reply_counts_every_sentence():
    reply = (
        "Some abstracts answer this [1111.11111]. Others do not.\n\n"
        "- [1111.11111] Studies ridge regression. It does not state the rate.\n"
        "- [2222.22222] Proves a bound. It leaves the constant open.\n"
        "- [1111.11111, 2222.22222] Both study kernels.\n"
        "- [3333.33333] An unknown paper.\n"
    )
    items, dropped = split_reply(reply, PAPERS)
    assert [(i["paper_id"], i["claim"]) for i in items] == [
        ("1111.11111", "Studies ridge regression."),
        ("2222.22222", "Proves a bound."),
    ]
    assert dropped == {"outside_bullets": 2, "not_one_known_paper": 2, "absence": 2}


@pytest.mark.parametrize(
    "sentence",
    [
        "It does not state the eigenvalue spectrum.",
        "The abstract does not explicitly give the rate.",
        "The rate is not specified.",
        "It gives the regimes but not the explicit spectrum.",
        "The constant should be in the main text.",
        "Left open: the dependence on the rank.",
        "It does not list the exponent values.",
        "It gives no numerical value for the threshold.",
    ],
)
def test_sentences_about_absence_are_dropped(sentence):
    items, dropped = split_reply(f"- [1111.11111] {sentence}", PAPERS)
    assert items == [] and dropped["absence"] == 1


def test_a_negative_result_is_kept():
    reply = "- [1111.11111] Shows that kernels cannot learn sparse functions."
    assert len(split_reply(reply, PAPERS)[0]) == 1


def test_label_file_marks_the_claim_and_is_never_overwritten(tmp_path):
    item = {
        "item_id": "a",
        "title": "T",
        "abstract": "A",
        "bullet": "One. Two.",
        "claim": "Two.",
    }
    path = tmp_path / "labels.md"
    write_label_file([item], path)
    assert "One. >>> Two. <<<" in path.read_text()
    with pytest.raises(FileExistsError):
        write_label_file([item], path)


def test_sample_takes_at_most_n_claims_per_question():
    def run(name, n):
        reply = "\n".join(f"- [1111.11111] Claim number {k}." for k in range(n))
        paper = {"id": "1111.11111", "title": "T", "abstract": "A"}
        return {"id": name, "reply": reply, "papers": [paper]}

    chosen = sample_natural([run("a", 9), run("b", 2)], per_question=6)
    ids = [item["question_id"] for item in chosen]
    assert ids.count("a") == 6 and ids.count("b") == 2
    assert len({(i["question_id"], i["claim"]) for i in chosen}) == 8


def test_read_labels(tmp_path):
    path = tmp_path / "labels.md"
    text = "intro\n---\n\n## item-01\n\nlabel: Partly\nnote: x\n\n## item-02\n\nlabel: {}\n"
    path.write_text(text.format("skip"))
    assert read_labels(path) == {"item-01": "partly", "item-02": "skip"}
    path.write_text(text.format(""))
    with pytest.raises(ValueError, match="item-02"):
        read_labels(path)


@pytest.mark.parametrize(
    "reply, expected",
    [
        ("reason: It is there.\nlabel: supported", "supported"),
        ("reason: It is absent.\n**Label:** not supported.", "not supported"),
        ("reason: x\nlabel: partly", "partly"),
        ("It is supported.", "invalid"),
        ("label: partly\nlabel: supported", "invalid"),
        ("label: supported, partly or not supported", "invalid"),
    ],
)
def test_parse_label(reply, expected):
    assert parse_label(reply) == expected


def test_judge_does_not_see_labels_or_question():
    item = {
        "title": "T",
        "abstract": "A",
        "bullet": "One. Two.",
        "claim": "Two.",
        "question_id": "secret-question",
        "kind": "secret-kind",
    }
    message = item_message(item)
    assert ">>> Two. <<<" in message and "secret" not in message


def control_items():
    return [
        {
            "item_id": f"item-{i:02d}",
            "question_id": question,
            "paper_id": paper,
            "title": f"T{paper}",
            "abstract": f"A{paper}",
            "bullet": f"Claim {i}. More.",
            "claim": f"Claim {i}.",
        }
        for i, (question, paper) in enumerate(
            [
                ("q1", "1"),
                ("q1", "2"),
                ("q1", "2"),
                ("q2", "3"),
                ("q3", "4"),
                ("q3", "4"),
            ]
        )
    ]


@pytest.mark.parametrize("seed", range(5))
def test_draw_controls_swaps_within_a_question_and_never_reuses_a_claim(seed):
    items = control_items()
    swaps, to_alter = draw_controls(items, seed)
    assert [s["question_id"] for s in swaps] == ["q1"]  # q2 and q3 have a single paper
    assert [a["question_id"] for a in to_alter] == ["q1", "q3"]
    swap = swaps[0]
    original = next(i for i in items if i["item_id"] == swap["source_item"])
    assert swap["claim"] == original["claim"]
    assert swap["paper_id"] != original["paper_id"] == swap["original_paper_id"]
    assert swap["abstract"] == f"A{swap['paper_id']}"
    assert swap["title"] == f"T{swap['paper_id']}"
    assert swap["source_item"] != to_alter[0]["source_item"]


def test_partial_labels_leave_out_empty_ones_but_not_wrong_ones(tmp_path):
    path = tmp_path / "labels.md"
    path.write_text(
        "top\n## item-01\nlabel: Partly\nnote: \n## item-02\nlabel: \nnote: \n"
    )
    assert read_labels(path, partial=True) == {"item-01": "partly"}
    with pytest.raises(ValueError, match="item-02"):
        read_labels(path)
    path.write_text("## item-01\nlabel: maybe\nnote: \n")
    with pytest.raises(ValueError, match="item-01"):
        read_labels(path, partial=True)


def test_build_altered_replaces_the_claim_in_its_bullet(tmp_path, monkeypatch):
    monkeypatch.setattr(faithfulness_items, "DATA", tmp_path)
    monkeypatch.setattr(faithfulness_items, "LABELS_DIR", tmp_path)
    monkeypatch.setattr(faithfulness_items, "GIVEAWAYS", {"altered-01": " Clue."})
    item = {**control_items()[0], "item_id": "altered-01"}
    item["bullet"] = "Claim 0. Clue. More."
    (tmp_path / "faithfulness_to_alter.json").write_text(json.dumps([item]))
    form = tmp_path / "faithfulness_altered.md"
    form.write_text("## altered-01\naltered: \nlabel: partly\nnote: \n")
    with pytest.raises(ValueError, match="not altered"):
        build_altered()
    form.write_text("## altered-01\naltered: New claim.\nlabel: partly\nnote: \n")
    build_altered()
    built = json.loads((tmp_path / "faithfulness_altered_items.json").read_text())[0]
    assert built["claim"] == "New claim."
    assert built["bullet"] == "New claim. More."
    assert built["original_claim"] == "Claim 0."
