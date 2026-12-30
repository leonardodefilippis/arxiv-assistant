"""Compare the judge's verdicts with my labels.

Usage (from the repository root, offline):
    python evals/faithfulness_analysis.py          # the numbers of the report
    python evals/faithfulness_analysis.py export   # saves the verdicts from the Inspect logs
"""

import json
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from faithfulness_items import DATA, LABELS, LABELS_DIR, read_labels


def majority(verdicts: list[str]) -> str:
    """The label given by at least two of the three runs, "partly" if all three differ."""

    label, count = Counter(verdicts).most_common(1)[0]
    return label if count > 1 else "partly"


def cohen_kappa(mine: list[str], judge: list[str]) -> float:
    """Agreement corrected for chance: (p_o - p_e) / (1 - p_e).

    p_o: share of items on which the two labels are equal.
    p_e: the same share if both kept their own label frequencies but labeled
         independently of each other.
    Returns np.nan when p_e = 1 (both always give the same single label).
    """

    a, b = np.array(mine), np.array(judge)
    p_o = np.mean(a == b)
    p_e = 0.0
    for label in set(mine) | set(judge):
        p_e += np.mean(a == label) * np.mean(b == label)
    if p_e == 1:
        return np.nan
    return (p_o - p_e) / (1 - p_e)


def bootstrap_interval(
    mine: list[str],
    judge: list[str],
    questions: list[str],
    statistic,
    n_draws: int = 2000,
    seed: int = 0,
) -> tuple[float, float]:
    """95% interval of statistic(mine, judge), resampling whole questions.

    Claims from the same question are not independent, so one draw takes as many
    questions as there are, with replacement, and keeps all their items.
    Draws where the statistic is nan are ignored.
    """

    rng = np.random.default_rng(seed)
    mine, judge, questions = np.array(mine), np.array(judge), np.array(questions)
    ids = np.unique(questions)
    values = []
    for _ in range(n_draws):
        drawn = rng.choice(ids, size=len(ids), replace=True)
        index = np.concatenate([np.flatnonzero(questions == q) for q in drawn])
        values.append(statistic(mine[index], judge[index]))
    low, high = np.nanpercentile(values, [2.5, 97.5])
    return float(low), float(high)


def load(name: str) -> tuple[list[str], list[str], list[str]]:
    """My labels, the judge's majority verdicts and the question ids of one item set."""

    verdicts = json.loads((DATA / "faithfulness_verdicts.json").read_text())[name]
    labels = read_labels(LABELS_DIR / f"faithfulness_{name}.md", partial=True)
    items = json.loads((DATA / f"faithfulness_{name}_items.json").read_text())
    items = [i for i in items if labels.get(i["item_id"], "skip") != "skip"]
    return (
        [labels[i["item_id"]] for i in items],
        [majority([v["label"] for v in verdicts[i["item_id"]]]) for i in items],
        [i["question_id"] for i in items],
    )


def print_table(mine: list[str], judge: list[str]) -> None:
    """Rows: my labels. Columns: the judge's."""

    counts = Counter(zip(mine, judge))
    columns = [*LABELS, "invalid"]
    print(f"{'':15}" + "".join(f"{c:>15}" for c in columns))
    for row in LABELS:
        print(f"{row:15}" + "".join(f"{counts[row, c]:>15}" for c in columns))


def agreement(mine: list[str], judge: list[str]) -> float:
    return float(np.mean(np.array(mine) == np.array(judge)))


def wilson(k: int, n: int, z: float = 1.96) -> str:
    """k/n with its 95% Wilson interval."""

    center = (k + z**2 / 2) / (n + z**2)
    half = z * math.sqrt(k * (n - k) / n + z**2 / 4) / (n + z**2)
    return f"{k}/{n} = {k / n:.0%} [{center - half:.0%}, {center + half:.0%}]"


def export_verdicts() -> None:
    """Save the label and the reply of every run, from the logs in logs/."""

    from inspect_ai.log import list_eval_logs, read_eval_log

    out = {}
    for info in list_eval_logs("logs"):
        log = read_eval_log(info)
        if log.eval.task.split("/")[-1] != "faithfulness" or "mock" in log.eval.model:
            continue
        name = log.eval.task_args["items"]
        if name in out:
            raise ValueError(f"two logs for the items {name!r}")
        out[name] = {}
        for sample in sorted(log.samples, key=lambda s: (s.id, s.epoch)):
            score = sample.scores["verdict"]
            verdict = {"label": score.value, "reply": score.answer}
            out[name].setdefault(sample.id, []).append(verdict)
    path = DATA / "faithfulness_verdicts.json"
    path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")


def main() -> None:
    all_verdicts = json.loads((DATA / "faithfulness_verdicts.json").read_text())
    for name in ("natural", "swapped", "altered"):
        mine, judge, questions = load(name)
        n = len(mine)
        print(f"\n{name}: {n} items")
        print_table(mine, judge)
        changed = [
            item
            for item, runs in all_verdicts[name].items()
            if len({run["label"] for run in runs}) > 1
        ]
        print(f"verdict changed between runs: {len(changed)}/{n}")
        if name == "natural":
            print("supported, my labels:", wilson(mine.count("supported"), n))
            print("supported, judge:", wilson(judge.count("supported"), n))
            for label, statistic in (("agreement", agreement), ("kappa", cohen_kappa)):
                low, high = bootstrap_interval(mine, judge, questions, statistic)
                print(f"{label} {statistic(mine, judge):.2f} [{low:.2f}, {high:.2f}]")
        else:
            print("caught:", wilson(n - judge.count("supported"), n))


if __name__ == "__main__":
    export_verdicts() if sys.argv[1:] == ["export"] else main()
