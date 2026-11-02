import time

from answer import MODEL, client, format_papers
from arxiv_search import search_arxiv

SEARCH_TOOL = {
    "name": "search_arxiv",
    "description": (
        "Search arXiv for papers relevant to a research question. "
        "Returns the id, title and date and abstract of each paper. "
        "If the results are poor, try again with a different query. "
        "A query is made of blocks connected by the logical operators AND, OR, ANDNOT, combined with parentheses. "
        'Use at most one AND, and put alternative terms inside parentheses: e.g. abs:"topic" AND (abs:"term one" OR abs:"term two"). '
        "Each block has the format field:term, where field is abs (abstract), au (author), cat (arXiv category), ti (title) or all (all fields). "
        "Use double quotes for exact phrases. "
        "Every block needs a field: plain sentences return irrelevant papers. "
        "Start broad, with at most two blocks; add more only if there are too many irrelevant results. "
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


SYSTEM_PROMPT = """Use the search tool to retrieve papers relevant to the research question from arXiv. 
You can use memory or lexicon from the abstract retrieved in previous searches to build the query.
In particular, you can attempt to search for synonyms or alternative technical lexicon that is not included in the research question.
Answer the question using only the information contained in the retrieved abstracts, never from memory."""

FIELDS = ["abs:", "ti:", "au:", "all:", "cat:"]


def run_tool(name: str, tool_input: dict) -> str:
    """Run the tool the model asked for and return the result as text."""
    if name == "search_arxiv":
        if not any(field in tool_input["query"] for field in FIELDS):
            return "Rejected query: every block needs a field, e.g. abs:term, ti:term, cat:term."
        if tool_input["query"].count(" AND ") > 1:
            return 'Rejected: use at most one AND. Put alternatives in parentheses, e.g. abs:"topic" AND (abs:"term one" OR abs:"term two")'
        time.sleep(3)
        papers = search_arxiv(**tool_input)
        if not papers:
            return """No papers found: no paper matches all these terms together. 
Try fewer AND terms, or different words for the same idea."""
        else:
            return format_papers(papers)
    else:
        raise ValueError("This tool does not exist.")


MAX_TURNS = 5


def run_agent(question: str) -> str:
    """Let the model search arXiv in a loop, and return its final answer."""
    messages = [{"role": "user", "content": question}]

    for turn in range(MAX_TURNS):
        response = client.messages.create(
            model=MODEL,
            system=SYSTEM_PROMPT,
            max_tokens=4000,
            tools=[SEARCH_TOOL],
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            text = "".join(
                block.text for block in response.content if block.type == "text"
            )
            return text
        if response.stop_reason != "tool_use":
            raise RuntimeError(f"Unexpected stop_reason: {response.stop_reason}")

        tool_results = []

        for block in response.content:
            if block.type == "tool_use":
                print(f"Turn {turn + 1}: {block.input}")
                result = run_tool(block.name, block.input)
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    }
                )
        if turn == MAX_TURNS - 2:
            tool_results.append(
                {
                    "type": "text",
                    "text": "No searches left. Answer now using the papers you have.",
                }
            )
        messages.append({"role": "user", "content": tool_results})

    raise RuntimeError(f"No answer after {MAX_TURNS} turns.")


if __name__ == "__main__":
    print(run_agent("What causes double descent?"))
