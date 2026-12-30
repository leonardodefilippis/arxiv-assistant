"""Build the items of the faithfulness evaluation: answers, then claims.

One item = one sentence of a bullet + the paper that the bullet cites.

Usage (from the repository root):
    python evals/faithfulness_items.py answers   # calls arXiv and the API, saves the replies
    python evals/faithfulness_items.py split     # offline, prints what the splitting rule does
    python evals/faithfulness_items.py sample    # offline, draws the items to label
    python evals/faithfulness_items.py pilot runs/*.json   # offline, writes the pilot file
    python evals/faithfulness_items.py controls  # offline, swaps to check and claims to alter
    python evals/faithfulness_items.py altered   # offline, builds the altered items

The splitting rule, applied by code to every reply:
    1. keep only the bullets that start with exactly one [id] of a retrieved paper
       (the opening and closing sentences often cite several papers at once);
    2. cut each bullet into sentences;
    3. drop the sentences about what the abstract does not say ("It does not state...").
Everything dropped is counted by reason.
"""

import json
import random
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))  # so that answer.py can be imported

from citations import extract_citations

DATA = ROOT / "evals" / "data"
QUESTIONS = DATA / "faithfulness_questions.json"
ANSWERS = DATA / "faithfulness_answers.json"
LABELS_DIR = ROOT / "evals" / "labels"
DEFINITIONS = (DATA / "faithfulness_definitions.md").read_text().strip()
LABELS = ["supported", "partly", "not supported"]

BULLET = re.compile(r"\s*[-*]\s*\[([^\]]+)\]\s*(.*)")
# A sentence ends at . ! or ? followed by a space and a capital letter, "[" or "(".
SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z\[(])")
ABBREVIATIONS = ("e.g.", "i.e.", "et al.", "vs.", "resp.", "w.r.t.", "cf.", "i.i.d.")
# A sentence about what the abstract leaves out.
ABSENCE = re.compile(
    r"\b(?:does not|do not|doesn't|is not|are not|not)\s+(?:\w+ly\s+)?"
    r"(?:state[ds]?|give[ns]?|say|said|specif\w+|describe[ds]?|discuss\w*|address\w*|"
    r"mention\w*|provide[ds]?|cover\w*|report\w*|quantif\w+|explain\w*|indicate[ds]?|"
    r"detail\w*|spell\w*|identif\w+|compare[ds]?|include[ds]?|clarif\w+|make explicit|list\w*|claim\w*|characteri[sz]e\w*|define\w*)\b"
    r"|\bbut not the (?:explicit|exact|specific|precise)\b"
    r"|^left open\b"
    r"|\bgives? no\b"
    r"|\bsays little about\b"
    r"|\bleaves? (?:\w+ ){0,5}(?:open|out|unclear|unspecified)\b"
    r"|\b(?:in|from|to|check|see) the (?:main|full) text\b",
    re.IGNORECASE,
)


def split_sentences(text: str) -> list[str]:
    """Cut `text` into sentences, without cutting after common abbreviations."""

    sentences = []
    for piece in SENTENCE_END.split(text.strip()):
        if sentences and sentences[-1].endswith(ABBREVIATIONS):
            sentences[-1] += " " + piece
        else:
            sentences.append(piece)
    return sentences


def split_reply(reply: str, papers: list[dict]) -> tuple[list[dict], dict[str, int]]:
    """Return (items, number of dropped sentences by reason).

    Each item has the keys paper_id, bullet (the whole bullet, without the id) and claim.
    """

    known = {paper["id"] for paper in papers}
    items = []
    dropped = {"outside_bullets": 0, "not_one_known_paper": 0, "absence": 0}
    for line in reply.splitlines():
        if not line.strip():
            continue
        match = BULLET.match(line)
        if not match:
            dropped["outside_bullets"] += len(split_sentences(line))
            continue
        ids = extract_citations(f"[{match.group(1)}]")
        bullet = match.group(2).strip()
        for claim in split_sentences(bullet):
            if len(ids) != 1 or ids[0] not in known:
                dropped["not_one_known_paper"] += 1
            elif ABSENCE.search(claim):
                dropped["absence"] += 1
            else:
                items.append({"paper_id": ids[0], "bullet": bullet, "claim": claim})
    return items, dropped


def collect_answers() -> None:
    """Run the one-shot finder once per question and save everything needed later."""

    from answer import MODEL, SYSTEM_PROMPT, answer_question

    done = json.loads(ANSWERS.read_text()) if ANSWERS.exists() else []
    for q in json.loads(QUESTIONS.read_text()):
        if q["id"] in {a["id"] for a in done}:
            continue  # already answered: never run or pay twice
        reply, papers, usage = answer_question(q["query"], q["question"])
        done.append(
            {
                **q,
                "model": MODEL,
                "reply": reply,
                "papers": papers,
                "input_tokens": usage.input_tokens,
                "output_tokens": usage.output_tokens,
                "system_prompt": SYSTEM_PROMPT,
            }
        )
        ANSWERS.write_text(json.dumps(done, indent=2, ensure_ascii=False) + "\n")
        print(f"{q['id']}: {len(papers)} papers, {usage.output_tokens} output tokens")
        time.sleep(3)  # arXiv asks for 3 seconds between requests


def write_label_file(items: list[dict], path: Path) -> None:
    """Write a Markdown file to fill in by hand, one block per item.

    Each item needs the keys item_id, title, abstract, bullet and claim. The claim is
    marked with >>> <<< inside its bullet. Never overwrites, since it may hold labels.
    """

    blocks = [f"{DEFINITIONS}\n\nWrite skip for a sentence that makes no claim.\n"]
    for item in items:
        marked = item["bullet"].replace(item["claim"], f">>> {item['claim']} <<<", 1)
        blocks.append(
            f"## {item['item_id']}\n\n**Title:** {item['title']}\n\n"
            f"**Abstract:** {item['abstract']}\n\n**Bullet:** {marked}\n\n"
            "label: \nnote: \n"
        )
    with path.open("x") as file:
        file.write("\n---\n\n".join(blocks))


def items_of_run(run: dict) -> list[dict]:
    """The items of one saved reply, each with the title and abstract of its paper."""

    papers = {paper["id"]: paper for paper in run["papers"]}
    return [
        {
            **item,
            "question_id": run.get("id", "kernel"),
            "title": papers[item["paper_id"]]["title"],
            "abstract": papers[item["paper_id"]]["abstract"],
        }
        for item in split_reply(run["reply"], run["papers"])[0]
    ]


def save_items(items: list[dict], prefix: str, name: str) -> None:
    """Number the items and write them as JSON (for the judge) and Markdown (for me)."""

    for i, item in enumerate(items, start=1):
        item["item_id"] = f"{prefix}-{i:02d}"
    write_label_file(items, LABELS_DIR / f"faithfulness_{name}.md")
    path = DATA / f"faithfulness_{name}_items.json"
    path.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n")


def pilot(run_paths: list[Path], n: int = 5, seed: int = 0) -> None:
    """Draw n random claims from saved kernel runs, to try the label definitions on."""

    runs = [json.loads(path.read_text()) for path in run_paths]
    items = [item for run in runs for item in items_of_run(run)]
    save_items(random.Random(seed).sample(items, n), "pilot", "pilot")


def sample_natural(runs: list[dict], per_question: int = 6, seed: int = 0) -> list:
    """Draw up to `per_question` random claims from each reply, in random order."""

    rng = random.Random(seed)
    chosen = []
    for run in runs:
        items = items_of_run(run)
        chosen += rng.sample(items, min(per_question, len(items)))
    rng.shuffle(chosen)
    return chosen


def read_field(path: Path, field: str) -> dict[str, str]:
    """Read {item_id: text after "field:"} from a file that was filled in by hand."""

    values = {}
    blocks = re.split(r"^## (?=[a-z]+-\d+$)", path.read_text(), flags=re.MULTILINE)
    for block in blocks[1:]:
        found = re.search(rf"^{field}:(.*)$", block, flags=re.MULTILINE)
        values[block.split("\n", 1)[0]] = found.group(1).strip()
    return values


def read_labels(path: Path, partial: bool = False) -> dict[str, str]:
    """Read {item_id: label}. Unknown labels raise, and so do empty ones.

    With partial=True, the items that have no label yet are left out instead.
    """

    labels = {}
    for item_id, value in read_field(path, "label").items():
        if partial and not value:
            continue
        if value.lower() not in (*LABELS, "skip"):
            raise ValueError(f"{item_id}: unexpected label {value!r}")
        labels[item_id] = value.lower()
    return labels


def draw_controls(items: list[dict], seed: int = 0) -> tuple[list[dict], list[dict]]:
    """From each question draw one claim to swap and another one to alter.

    `items` are claims that I labeled supported without hesitation. A swapped claim keeps
    its bullet but gets the title and abstract of another paper of the same question, taken
    from `items` too, so that it is a paper I have already read.
    """

    rng = random.Random(seed)
    swaps, to_alter = [], []
    for question_id in sorted({item["question_id"] for item in items}):
        group = [item for item in items if item["question_id"] == question_id]
        rng.shuffle(group)
        others = [i for i in group if i["paper_id"] != group[0]["paper_id"]]
        if others:
            other = rng.choice(others)
            swaps.append(
                {
                    **group[0],
                    "source_item": group[0]["item_id"],
                    "original_paper_id": group[0]["paper_id"],
                    **{k: other[k] for k in ("paper_id", "title", "abstract")},
                }
            )
        if len(group) > 1:
            to_alter.append({**group[1], "source_item": group[1]["item_id"]})
    return swaps, to_alter


def write_controls() -> None:
    """Write the swaps to check and the claims to alter, from the labeled items."""

    natural = json.loads((DATA / "faithfulness_natural_items.json").read_text())
    path = LABELS_DIR / "faithfulness_natural.md"
    labels, notes = read_labels(path, partial=True), read_field(path, "note")
    sure = [
        item
        for item in natural
        if labels.get(item["item_id"]) == "supported" and not notes[item["item_id"]]
    ]
    swaps, to_alter = draw_controls(sure)
    save_items(swaps, "swap", "swapped")
    for i, item in enumerate(to_alter, start=1):
        item["item_id"] = f"altered-{i:02d}"
    path = LABELS_DIR / "faithfulness_altered.md"
    write_label_file(to_alter, path)
    # One more line to fill in: the claim after my alteration.
    path.write_text(path.read_text().replace("\nlabel: \n", "\naltered: \nlabel: \n"))
    path = DATA / "faithfulness_to_alter.json"
    path.write_text(json.dumps(to_alter, indent=2, ensure_ascii=False) + "\n")


# Sentences later in the bullet that contradict my alteration. They would give it away
# without a look at the abstract, so they are removed from the altered bullets.
GIVEAWAYS = {
    "altered-01": " Non-unique fixed points are not addressed.",
    "altered-04": " The variance behaviour depends on the anisotropy exponent.",
    "altered-06": " The abstract's setting is complex-valued, so it may not match "
    "the real-valued setting of [2608.01654].",
}


def build_altered() -> None:
    """Put my altered claims in place of the originals, in the file read by the judge."""

    items = json.loads((DATA / "faithfulness_to_alter.json").read_text())
    path = LABELS_DIR / "faithfulness_altered.md"
    read_labels(path)  # raises if a label is missing
    altered = read_field(path, "altered")
    for item in items:
        claim = altered[item["item_id"]]
        if not claim or claim == item["claim"]:
            raise ValueError(f"{item['item_id']}: the claim was not altered")
        item["original_claim"] = item["claim"]
        item["bullet"] = item["bullet"].replace(item["claim"], claim, 1)
        item["claim"] = claim
        giveaway = GIVEAWAYS.get(item["item_id"], "")
        if giveaway not in item["bullet"]:
            raise ValueError(f"{item['item_id']}: sentence to remove not found")
        item["bullet"] = item["bullet"].replace(giveaway, "", 1)
    path = DATA / "faithfulness_altered_items.json"
    path.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n")


def show_split(runs: list[dict]) -> None:
    for run in runs:
        items, dropped = split_reply(run["reply"], run["papers"])
        print(f"\n## {run['question']}\n{len(items)} items, dropped {dropped}")
        for item in items:
            print(f"  [{item['paper_id']}] {item['claim']}")


if __name__ == "__main__":
    if sys.argv[1:] == ["answers"]:
        collect_answers()
    elif sys.argv[1:] == ["sample"]:
        save_items(sample_natural(json.loads(ANSWERS.read_text())), "item", "natural")
    elif sys.argv[1:] == ["controls"]:
        write_controls()
    elif sys.argv[1:] == ["altered"]:
        build_altered()
    elif sys.argv[1:2] == ["pilot"]:
        pilot([Path(p) for p in sys.argv[2:]])
    elif sys.argv[1:2] == ["split"]:
        paths = [Path(p) for p in sys.argv[2:]] or [ANSWERS]
        runs = [json.loads(p.read_text()) for p in paths]
        show_split(
            [r for run in runs for r in (run if isinstance(run, list) else [run])]
        )
    else:
        print(__doc__)
