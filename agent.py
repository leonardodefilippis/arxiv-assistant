"""
Find the arXiv papers most likely to answer a research question, with an agent
that searches arXiv in a loop.

Usage: python agent.py "What causes double descent?"
"""

import argparse
import time

from answer import FINDER_RULES, MODEL, client, format_papers
from arxiv_search import search_arxiv
from citations import citation_report
from traces import make_trace, save_trace

SEARCH_TOOL = {
    "name": "search_arxiv",
    "description": (
        "Search arXiv for papers relevant to a research question. "
        "Returns the id, title and date and abstract of each paper. "
        "If the results are poor, try again with a different query. "
        "A query is made of blocks connected by the logical operators AND, OR, ANDNOT, combined with parentheses. "
        'Use at most one AND, and put alternative terms inside parentheses: e.g. abs:"topic" AND (abs:"term one" OR abs:"term two"). A small OR inside parentheses is fine. If the results are dominated by one of the alternatives, search the others separately. '
        "Each block has the format field:term, where field is abs (abstract), au (author), cat (arXiv category), ti (title) or all (all fields). "
        "Use double quotes for exact phrases. "
        "Every block needs a field: plain sentences return irrelevant papers. "
        "Start broad, with at most two blocks; add more inside the parentheses only if there are too many irrelevant results. "
        'Example: abs:"double descent" AND cat:stat.ML'
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "arXiv search query in the format described above",
            },
            "max_results": {
                "type": "integer",
                "description": "Number of papers to return (default 10)",
            },
        },
        "required": ["query"],
    },
}


SYSTEM_PROMPT = (
    FINDER_RULES
    + """
Use the search tool to retrieve papers relevant to the research question from arXiv.
Your memory or lexicon from the abstracts retrieved in previous searches can be used to build the query. Never use memory for statements about papers.
You can attempt to search for synonyms or alternative technical lexicon that is not included in the research question.
If the papers found are not relevant, search again with other terms. Report that nothing relevant was found only when you have no searches left.
"""
)

FIELDS = ["abs:", "ti:", "au:", "all:", "cat:"]


def polite_search(query: str, max_results: int = 10) -> list[dict]:
    """Search arXiv after a 3 second pause, as the arXiv API terms ask."""
    time.sleep(3)
    return search_arxiv(query, max_results)


def run_tool(
    name: str, tool_input: dict, search=polite_search
) -> tuple[str, list[dict] | None]:
    """Run the tool the model asked for.

    Returns (text for the model, papers). Papers is None if the query was rejected,
    and a list, possibly empty, if arXiv was called.
    """
    if name == "search_arxiv":
        if not any(field in tool_input["query"] for field in FIELDS):
            return (
                "Rejected query: every block needs a field, e.g. abs:term, ti:term, cat:term.",
                None,
            )
        if tool_input["query"].count(" AND ") > 1:
            return (
                'Rejected: use at most one AND. Put alternatives in parentheses, e.g. abs:"topic" AND (abs:"term one" OR abs:"term two")',
                None,
            )
        papers = search(**tool_input)
        if not papers:
            return (
                """No papers found: no paper matches all these terms together.
Try fewer AND terms, or different words for the same idea.""",
                papers,
            )
        else:
            return format_papers(papers), papers
    else:
        raise ValueError("This tool does not exist.")


MAX_TURNS = 8
MAX_SEARCHES = 5


def run_agent(question: str, client=client, search=polite_search) -> dict:
    """Let the model search arXiv in a loop.

    Returns a dict with:
    - reply: the final reply;
    - papers: all the papers returned by the searches, once each, in the order
      they first appeared;
    - queries: one entry per query the model asked for, with its outcome
      ("searched", "rejected" or "no searches left") and the ids returned;
    - turns, input_tokens, output_tokens: summed over all calls to the model.

    `client` and `search` can be replaced by fakes in tests, so that no API is called.
    """
    messages = [{"role": "user", "content": question}]
    searches_left = MAX_SEARCHES
    papers_seen = {}
    queries = []  # for the trace
    input_tokens, output_tokens = 0, 0

    for turn in range(MAX_TURNS):
        response = client.messages.create(
            model=MODEL,
            system=SYSTEM_PROMPT,
            max_tokens=4000,
            tools=[SEARCH_TOOL],
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})
        input_tokens += response.usage.input_tokens
        output_tokens += response.usage.output_tokens

        if response.stop_reason == "end_turn":
            text = "".join(
                block.text for block in response.content if block.type == "text"
            )
            return {
                "reply": text,
                "papers": list(papers_seen.values()),
                "queries": queries,
                "turns": turn + 1,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
            }
        if response.stop_reason != "tool_use":
            raise RuntimeError(f"Unexpected stop_reason: {response.stop_reason}")

        tool_results = []

        for block in response.content:
            if block.type == "tool_use":
                print(f"Turn {turn + 1}: {block.input}")
                entry = {"turn": turn + 1, "input": block.input, "ids": []}
                if searches_left == 0:
                    result = "No searches left."
                    entry["outcome"] = "no searches left"
                else:
                    result, papers = run_tool(block.name, block.input, search)
                    if papers is not None:
                        for paper in papers:
                            paper_id = paper["id"]
                            papers_seen[paper_id] = paper
                        searches_left -= 1
                        entry["outcome"] = "searched"
                        entry["ids"] = [paper["id"] for paper in papers]
                    else:
                        entry["outcome"] = "rejected"
                queries.append(entry)
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    }
                )
        if searches_left == 0 or turn == MAX_TURNS - 2:
            tool_results.append(
                {
                    "type": "text",
                    "text": "No searches left. Answer now using the papers you have.",
                }
            )
        messages.append({"role": "user", "content": tool_results})

    raise RuntimeError(f"No answer after {MAX_TURNS} turns.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Let an agent search arXiv for the papers most likely to answer a question."
    )
    parser.add_argument(
        "question", help="research question, e.g. 'what causes double descent?'"
    )
    args = parser.parse_args()
    run = run_agent(args.question)
    reply, papers = run["reply"], run["papers"]

    print(reply)
    print()
    print(citation_report(reply, papers))
    print()
    searched = sum(entry["outcome"] == "searched" for entry in run["queries"])
    print(
        f"[{run['turns']} turns, {searched} searches, {len(run['queries'])} queries; "
        f"{len(papers)} distinct papers seen; "
        f"{run['input_tokens']} input tokens, {run['output_tokens']} output tokens]"
    )

    trace = make_trace(
        mode="agent",
        model=MODEL,
        system_prompt=SYSTEM_PROMPT,
        question=args.question,
        reply=reply,
        papers=papers,
        input_tokens=run["input_tokens"],
        output_tokens=run["output_tokens"],
        details={
            "queries": run["queries"],
            "turns": run["turns"],
            "max_turns": MAX_TURNS,
            "max_searches": MAX_SEARCHES,
        },
    )
    print(f"Trace saved to {save_trace(trace)}")


if __name__ == "__main__":
    main()
