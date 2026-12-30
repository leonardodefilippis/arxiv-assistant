"""Offline tests of the agreement measures, on cases computed by hand."""

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "evals"))

from faithfulness_analysis import bootstrap_interval, cohen_kappa, majority

S, P, N = "supported", "partly", "not supported"


def test_majority():
    assert majority([S, P, S]) == S
    assert majority([S, P, N]) == P


def test_kappa_by_hand():
    # 50 items: 20 S/S, 5 S/P, 10 P/S, 15 P/P. p_o = 0.7 and p_e = 0.5.
    mine = [S] * 25 + [P] * 25
    judge = [S] * 20 + [P] * 5 + [S] * 10 + [P] * 15
    assert cohen_kappa(mine, judge) == pytest.approx(0.4)


def test_kappa_limit_cases():
    assert cohen_kappa([S, P, N], [S, P, N]) == pytest.approx(1)
    # High agreement, but no better than chance: the judge always says supported.
    assert cohen_kappa([S] * 9 + [P], [S] * 10) == pytest.approx(0)
    assert np.isnan(cohen_kappa([S, S], [S, S]))


def agreement(mine, judge):
    return float(np.mean([a == b for a, b in zip(mine, judge)]))


def test_bootstrap_resamples_whole_questions():
    # Question a: always equal. Question b: never equal. A draw of two questions gives
    # agreement 0, 0.5 or 1, so the 95% interval is [0, 1].
    mine, judge = [S] * 20, [S] * 10 + [P] * 10
    questions = ["a"] * 10 + ["b"] * 10
    assert bootstrap_interval(mine, judge, questions, agreement) == (0, 1)
    # With a single question every draw is the same data.
    low, high = bootstrap_interval(mine, judge, ["a"] * 20, agreement)
    assert low == high == pytest.approx(0.5)
