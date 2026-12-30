# Can an LLM judge check the claims of the paper finder?

30 December 2026. Replies by `claude-haiku-5-5` in one-shot mode, judge `claude-sonnet-5-5`.

## Motivation

The paper finder describes each paper it cites from the abstract alone. The code checks that
the cited id is valid, but not that the abstract supports the sentence. Since checking
this by hand is slow, I test whether an LLM judge can replace my own labels for this task.

## Setup

I chose 10 questions from my research field and ran the finder once on each. A text rule cut
the replies into 251 sentences. It dropped 39 sentences outside the bullets and 59 about what an
abstract does not say, which left 153 claims. One item is one claim, shown inside its bullet with
the title and abstract of the cited paper.

| Label | Meaning |
|---|---|
| supported | the abstract states the claim, or it follows in one obvious step |
| partly | the main claim is in the abstract, but the sentence goes further (a dropped condition, a stronger or more general statement, an added detail) |
| not supported | the main claim is absent from the abstract or contradicted by it |

There are three sets of items. The full definitions are in
[`faithfulness_definitions.md`](data/faithfulness_definitions.md).

- **Natural.** 45 claims as the finder wrote them, drawn at random, from 36 papers and all
  10 questions.
- **Swapped.** 8 claims paired with the abstract of another paper from the same question.
- **Altered.** 8 claims in which I introduced an error, such as a dropped condition or a changed
  detail. In three bullets I also removed a later sentence that gave the error away.

The swapped and altered claims come from natural claims that I had labeled supported. The judge
got the same text I evaluated and the same definitions. It ran 3 times per item, and its verdict
is the majority. All labels were committed before the judge ran, and its prompt was not changed
afterwards.

## Results

### 1. Most claims are supported

I labeled 43 of the 45 natural claims supported (96%, 95% Wilson interval 85% to 99%) and 2
partly. I found no claim that was not supported.

### 2. On natural claims, the judge and I never chose "partly" for the same claim

| | judge supported | judge partly | judge not supported |
|---|---|---|---|
| **me supported** | 39 | 4 | 0 |
| **me partly** | 2 | 0 | 0 |
| **me not supported** | 0 | 0 | 0 |

We agree on 39 of 45 claims (87%, interval 75% to 96%). This number says little, because a judge
that always answers supported would agree with me on 43. Cohen's kappa, which corrects for
agreement by chance, is -0.06 (interval -0.13 to 0.00). Both intervals come from a bootstrap that
resamples whole questions. With only 2 claims that I labeled partly, kappa cannot tell a poor
judge from an average one.

### 3. The judge catches most of the errors that I introduced

| | caught (any label but supported) | 95% Wilson interval | same label as mine |
|---|---|---|---|
| swapped | 8/8 | 68% to 100% | 6/8 |
| altered | 6/8 | 41% to 93% | 4/8 |

The judge had called all 8 claims supported before I altered them, so it reacted to the
alterations. The two it missed are the ones where I only removed part of the setting. For
example, "Studies SGD for single-index models in the sequential (bandit) setting" became "Studies
SGD for single-index models". A reader would assume the standard setting, so I labeled it partly.
One can also argue that the shorter sentence is still true.

The majority verdict hides little variation. The three runs differed on 3 of the 61 items
(45 natural, 8 swapped and 8 altered).

### 4. What the disagreements show

- **The judge sometimes judges the wrong sentence.** For one claim, all three runs criticized
  another sentence of the bullet. This is a clear error of the judge.
- **The judge can see what I missed.** One abstract reports a behavior of gradient descent as an
  empirical finding, with the word "seems". The claim drops this caution. I labeled it supported,
  as I did not notice the disclaimer, which was caught by the judge.
- **The judge can ignore a condition stated elsewhere in the bullet.** In one case it treated a
  condition as missing even though the next sentence gave it. The definitions say that the rest of
  the bullet may state conditions that apply to the claim.

## Conclusion

In its current state, the judge cannot replace my labels. It recognizes supported claims and
catches most clear errors, but on natural claims it does not find the same subtle problems as I
do. I would use it as a filter, to choose which claims to read by hand, knowing that it can miss a
claim that leaves out part of its setting. The two claims that I labeled partly were imprecise
rather than misleading, so missing them has a small cost here.

## Limitations

- There is one labeler, and I did not measure consistency.
- The sets are small, with 10 questions from one field, and natural errors are rare.
- Only one-shot replies, abstracts and claims in bullets are covered. A wrong attribution in the
  opening sentences would be missed.
- The judge and the finder are models from the same company, and may share blind spots.
- I chose arXiv queries that return papers on topic, which makes the finder's task easier.
- I corrected the rule that cuts the replies into claims once, after reading the replies and
  before drawing the sample.

## Next

- State more clearly in the definitions how to treat a missing setting and conditions given
  elsewhere in the bullet, then test the new version on new claims.
- Collect more claims that are not fully supported, since they are the ones that test a judge.
- Add a second labeler.

## Reproduce

```bash
inspect eval evals/faithfulness.py --model anthropic/claude-sonnet-5-5 -T items=natural
inspect eval evals/faithfulness.py --model anthropic/claude-sonnet-5-5 -T items=swapped
inspect eval evals/faithfulness.py --model anthropic/claude-sonnet-5-5 -T items=altered
python evals/faithfulness_analysis.py export
python evals/faithfulness_analysis.py
```

The runs of the judge cost about $0.41. The last command works offline from the saved verdicts.
