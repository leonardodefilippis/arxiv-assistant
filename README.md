# arXiv paper finder

A small tool that points a researcher to the arXiv papers most likely to answer their question.
It searches arXiv, gives the titles and abstracts it finds to a language model (Claude Haiku 5.5),
and returns the relevant papers, most relevant first. For each paper it says what the abstract
states about the question and what it leaves open. If an abstract gives the answer, the reply
gives it too. Every claim cites a paper by its arXiv id. The citations are checked in code, and
the reference list is built from arXiv metadata, never written by the model.

Abstracts often announce a result without stating it. So the tool aims to find where the answer
is, rather than to answer from abstracts alone.

I built it to learn how LLM applications and agents work in practice, and to measure where they
fail on questions from my own research field (high-dimensional statistics and the theory of
neural networks).

## Status

Work in progress.

- Working: the one-shot pipeline (search, ranked relevant papers, citation check, reference list),
  with offline tests.
- Working: an agent that decides its own arXiv queries in a loop, with safeguards enforced in code
  and the same citation check, tested offline with a scripted fake model.
- Working: each run of either mode is saved as a JSON trace in `runs/`.
- Not done yet: a systematic evaluation on a set of questions with known relevant papers
  (retrieval recall, citation validity, faithfulness of claims to the cited abstracts,
  robustness to prompt injection).

Only titles and abstracts are read, not full texts. A paper whose abstract does not hint at the
answer can be missed even if its main text contains it.

## Example

<!-- TODO (Leonardo): paste one real run of answer.py here (command, answer, references). -->

## How it works

There are two modes.

Both modes give the model the same rules (`FINDER_RULES` in `answer.py`). It opens with one or
two sentences on whether any abstract answers the question. Then it writes one bullet per
relevant paper, most relevant first, with the setting of the paper, what the abstract states
about the question, and what it leaves open. Irrelevant papers are not mentioned. Papers are
cited only as `[arXiv id]`, never by authors or title.

**One-shot (`answer.py`).** The user gives an arXiv query and a question. The code runs one
search, puts each title and abstract in a `<paper id="...">` block, and asks the model to apply
the rules. If nothing is relevant, it suggests other search terms. Then `citations.py` extracts the cited ids,
compares them with the papers that were actually retrieved, flags any id that was not, and
prints the references from the arXiv metadata.

**Agent (`agent.py`).** The model gets one tool, a search on arXiv, and decides itself which
queries to run. The loop is written by hand with the Anthropic SDK, without an agent framework,
so that every step can be limited and inspected. At each turn the model either asks for
searches, which the code runs and sends back, or gives its final reply. If the papers found are
not relevant, it is told to search again with other terms.

Safeguards enforced in code rather than asked for in the prompt:

- The only tool is a read-only search.
- Queries are validated before reaching arXiv (every block needs a field, at most one `AND`).
  A rejected query gets back a message explaining the rule, so the model can retry.
- The agent has two budgets. At most 5 searches reach arXiv, and a rejected query does not
  use one. At most 8 calls to the model, which guarantees that the loop ends. The model is told
  to answer when either budget is about to run out.
- Cited ids are compared with all the papers retrieved during the run, and the reference list
  comes from arXiv metadata.
- Retrieved abstracts are delimited as data, and both prompts state that text inside them is
  never an instruction.
- Requests to arXiv are spaced by 3 seconds, as its API terms ask.

## Project structure

| File | Role |
|---|---|
| `arxiv_search.py` | Calls the arXiv API and parses the Atom feed into paper records |
| `answer.py` | Shared rules for the model, and one-shot mode from search to checked reply |
| `agent.py` | Agent mode, the tool definition and the loop |
| `citations.py` | Extracts cited ids, checks them, formats the references |
| `traces.py` | Saves each run (question, queries, papers, reply, citation check, tokens) as JSON |
| `tests/` | Offline tests, using a saved arXiv response |

## How to run

You need Python 3.12 and an Anthropic API key.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env    # then put your key in .env, which git ignores
```

One-shot mode, with an arXiv query and a question:

```bash
python answer.py 'abs:"double descent"' "What causes the second descent?" -n 10
```

Agent mode, with a question only:

```bash
python agent.py "What causes double descent?"
```

A one-shot question with ten papers uses about 4,000 input and 1,500 output tokens, which is
about $0.001 with Claude Haiku 5.5. The agent prints its token counts at the end of each run.

## Tests

The tests run offline, without an API key or network access.

```bash
pip install -r requirements-dev.txt
pytest
```

## License

MIT, see `LICENSE`.
