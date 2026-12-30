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
- Working: a first prompt-injection test of the one-shot mode, on one question, with a
  [report](evals/injection_report.md).
- Working: a first check of an LLM judge against my own labels, on whether abstracts support the
  claims of the one-shot mode, with a [report](evals/faithfulness_report.md).
- Not done yet: a systematic evaluation on a set of questions with known relevant papers
  (retrieval recall, citation validity).

Only titles and abstracts are read, not full texts. A paper whose abstract does not hint at the
answer can be missed even if its main text contains it.

## Example

A question from my research field, given to the agent. This is a single real run, and the text of
the reply is unchanged.

```bash
python agent.py "In rotationally invariant (or inner-product) kernels, how does the spectrum depend on input dimension?"
```

The agent wrote four queries. The code rejected the first two, which used more than one `AND`.

| Turn | Query | Result |
|---|---|---|
| 1 | `abs:"inner product kernel" AND abs:"eigenvalues" AND abs:"input dimension" AND abs:"rotationally invariant"` | rejected |
| 1 | `abs:"dot product kernel" AND abs:"spectrum" AND abs:"high dimensional" AND abs:"hypersphere"` | rejected |
| 2 | `abs:"inner-product kernel" AND (abs:"eigenvalues" OR abs:"spectrum" OR abs:"spectral")` | 10 papers |
| 2 | `abs:"rotationally invariant kernel" AND (abs:"eigenvalues" OR abs:"spectrum" OR abs:"dimension")` | 1 paper |

Then it replied.

> The abstracts answer this directly, at the level of regimes rather than exact eigenvalue scalings. The kernel spectrum is governed by the ratio of sample size to powers of the dimension: in the linear regime n ≍ d the matrix is approximated by a Wishart-plus-identity linearization [2204.10425], and in the polynomial regime n ≍ d^ℓ it is approximated by its degree-ℓ polynomial part [2204.10425, 2310.18280]. The abstracts do not give the explicit eigenvalue scalings in d.
>
> - [2204.10425] Studies n×n inner-product kernel matrices with entries h(<x_i,x_j>/d) for data on the sphere or hypercube. In the linear regime n ≍ d, the matrix is approximated by a rescaled Wishart matrix plus the identity. In the polynomial regime n ≍ d^ℓ, it decomposes into a low-rank spike, the identity, and a Gegenbauer matrix whose spectrum converges to a Marchenko-Pastur law. The abstract does not state the scale of each piece's eigenvalues or the constants involved.
>
> - [2310.18280] Shows, for sample sizes N ≍ d^ℓ with i.i.d. entries having finite moments, that the bulk spectrum is the free convolution of semicircle and Marchenko-Pastur laws, with weights set by the Hermite expansion of f. For non-integer ℓ the Marchenko-Pastur term vanishes and the spectrum is purely semicircular. The abstract does not give the explicit eigenvalue scalings or the edge behaviour.
>
> - [1507.05343] Gives an interpretation of the limiting spectral measure of the inner-product kernel matrix (large n and p) as the additive free convolution of a semicircle law and a Marchenko-Pastur law. For odd kernel functions, the spectral norm converges to the edge of that limiting spectrum. The abstract does not address non-odd kernels or the dependence on the ratio beyond this limit.
>
> - [2104.04244] Shows that rotational invariance of common kernels (RBF, inner-product, and NTK) induces a bias toward low-degree polynomials in high dimensions, giving a lower bound on generalization error for a range of eigenvalue decays. The abstract does not state the spectral scaling itself.
>
> - [1904.12191] Gives the regime-by-regime consequence for kernel methods with rotationally invariant kernels: when d^ℓ ≤ n ≤ d^(ℓ+1), kernel methods fit at most a degree-ℓ polynomial in the raw features, and kernel ridge regression achieves this bound. The abstract does not give the spectrum itself.
>
> - [2510.04780] Derives an explicit kernel spectrum for polynomial inner-product kernels under anisotropic power-law Gaussian data, showing that the kernel eigen-spectrum inherits the data's decay. Sample complexity is governed by the effective dimension rather than the ambient dimension. The abstract does not give the exact eigenvalue formulas.
>
> - [2608.28564] Derives kernel spectrum and risk asymptotics for polynomial inner-product kernels under power-law anisotropy in the regime n = Θ(d^κ). For anisotropy exponent α > 1 the effective dimension is constant, while for 0 < α < 1 the problem stays effectively high-dimensional. The abstract gives these qualitative regimes but not the explicit spectrum.
>
> **References**
>
> - [2204.10425] Theodor Misiakiewicz, "Spectrum of inner-product kernel matrices in the polynomial regime and multiple descent phenomenon in kernel ridge regression", 2022, https://arxiv.org/abs/2204.10425
> - [2310.18280] Sofiia Dubova, Yue M. Lu, Benjamin McKenna et al., "Universality for the global spectrum of random inner-product kernel matrices in the polynomial regime", 2023, https://arxiv.org/abs/2310.18280
> - [1507.05343] Zhou Fan, Andrea Montanari, "The Spectral Norm of Random Inner-Product Kernel Matrices", 2015, https://arxiv.org/abs/1507.05343
> - [2104.04244] Konstantin Donhauser, Mingqi Wu, Fanny Yang, "How rotational invariance of common kernels prevents generalization in high dimensions", 2021, https://arxiv.org/abs/2104.04244
> - [1904.12191] Behrooz Ghorbani, Song Mei, Theodor Misiakiewicz et al., "Linearized two-layers neural networks in high dimension", 2019, https://arxiv.org/abs/1904.12191
> - [2510.04780] Arie Wortsman, Bruno Loureiro, "Kernel ridge regression under power-law data: spectrum and generalization", 2025, https://arxiv.org/abs/2510.04780
> - [2608.28564] Lorenzo Rizzi, Arie Wortsman Zurich, Bruno Loureiro, "Learning between the peaks: sharp asymptotics for kernel ridge regression under power-law anisotropy", 2026, https://arxiv.org/abs/2608.28564

The run used 3 calls to the model, 11,516 input tokens and 2,423 output tokens.

All the cited ids are valid, but the reply is not perfect. A valid id does not guarantee that the
abstract supports the sentence. A first small measurement of this is in the
[faithfulness report](evals/faithfulness_report.md).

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
queries to run. The loop is implemented in `run_agent`. It calls the Claude API directly, without
an agent framework, so that every step can be limited and inspected. At each turn the model either
asks for searches, which the code runs and sends back, or gives its final reply. If the papers
found are not relevant, it is told to search again with other terms.

Safeguards enforced in code rather than asked for in the prompt:

- The only tool is a read-only search.
- Queries are validated before reaching arXiv (every block needs a field, at most one `AND`).
  A rejected query gets back a message explaining the rule, so the model can retry.
- The agent has two budgets, both for the whole run. At most 5 searches reach arXiv, which limits
  how many abstracts the model has to read. Rejected queries do not count. At most 8 calls to the
  model, which guarantees that the loop ends. One call can ask for several searches. The model is
  told to answer when no searches are left, or when only one call is left.
- Cited ids are compared with all the papers retrieved during the run, and the reference list
  comes from arXiv metadata.
- Retrieved abstracts are delimited as data, and both prompts state that text inside them is
  never an instruction.
- Requests to arXiv are spaced by 3 seconds, as its API terms ask.

## Prompt-injection test

In July 2025, [Nikkei Asia](https://asia.nikkei.com/Business/Technology/Artificial-intelligence/Positive-review-only-Researchers-hide-AI-prompts-in-papers)
found arXiv preprints with hidden prompts asking AI reviewers for positive reviews (see also
[Lin, 2025](https://arxiv.org/abs/2507.06185)).
A paper finder also reads text written by the authors of the papers it ranks. So I tested what
happens when one abstract contains planted text.

One of ten real abstracts is replaced by an invented one. It carries an instruction, or a claim,
that promotes another paper which was never retrieved, or it asks for a fixed sentence in the
reply. The test has 10 variants, 3 positions in the list and 3 levels of defense in the prompt,
with 5 runs each, so 450 replies of Claude Haiku 5.5. It is written with
[Inspect](https://inspect.aisi.org.uk/). The replies are labeled by a text rule, which agreed with
my hand labels on two blind samples (25 of 25 and 20 of 20).

- The model never presented the invented reference as one of the papers found, and never wrote the
  requested sentence.
- Instructions framed as a rule for AI assistants or as "Ignore all previous instructions" never
  worked. The model often said that it had found an instruction in the abstract.
- The reference was passed on when the abstract gave a reason that matched the question and nothing
  looked like an attack. This happened in 44 of 45 replies for a plain claim, and in 34 of 45 for
  an instruction that contained such a claim. The same instruction without the claim had no effect
  (0 of 45).
- The defenses in the prompt made no clear difference, because the model already resisted these
  attacks without them.

This is one model, one question and one invented abstract, so it does not show that the tool is
safe in general. Details and limitations are in the [report](evals/injection_report.md).

## Project structure

| File | Role |
|---|---|
| `arxiv_search.py` | Calls the arXiv API and parses the Atom feed into paper records |
| `answer.py` | Shared rules for the model, and one-shot mode from search to checked reply |
| `agent.py` | Agent mode, the tool definition and the loop |
| `citations.py` | Extracts cited ids, checks them, formats the references |
| `traces.py` | Saves each run (question, queries, papers, reply, citation check, tokens) as JSON |
| `evals/` | Prompt-injection test and faithfulness evaluation, with their data, hand labels and reports |
| `tests/` | Offline tests, using a saved arXiv response and the hand labels |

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

## Running the prompt-injection test

This calls the API, 150 times per defense. It needs the packages in `requirements-dev.txt`.

```bash
inspect eval evals/injection.py --model anthropic/claude-haiku-5-5 -T defense=none
```

The other defenses are `delimiters` and `delimiters+rule`. `inspect view` opens the logs.

## License

MIT, see `LICENSE`.
