import time

from answer import MODEL, client, format_papers
from arxiv_search import search_arxiv

SEARCH_TOOL = {
    "name": "search_arxiv",
    "description": (
        "Search arXiv for papers relevant to a research question. "
        "Returns the id, title, authors, date and abstract of each paper. "
        "If the results are poor, try again with a different query. "
        "A query is made of blocks connected by the logical operators AND, OR, ANDNOT, combined with parentheses. "
        "Each block has the format field:term, where field is abs (abstract), au (author), cat (arXiv category), ti (title) or all (all fields). "
        "Use double quotes for exact phrases. "
        "Every block needs a field: plain sentences return irrelevant papers. "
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
Answer the question using only the information contained in the retrieved abstracts, never from memory."""


def run_tool(name: str, tool_input: dict) -> str:
    """Run the tool the model asked for and return the result as text."""
    if name == "search_arxiv":
        time.sleep(3)
        papers = search_arxiv(**tool_input)
        if not papers:
            return "No papers found."
        else:
            return format_papers(papers)
    else:
        raise ValueError("This tool does not exist.")


messages = [{"role": "user", "content": "What causes double descent?"}]

response = client.messages.create(
    model=MODEL,
    system=SYSTEM_PROMPT,
    max_tokens=4000,
    tools=[SEARCH_TOOL],
    messages=messages,
)

messages.append({"role": "assistant", "content": response.content})

tool_results = []
for block in response.content:
    if block.type == "tool_use":
        result = run_tool(block.name, block.input)
        tool_results.append(
            {
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": result,
            }
        )

messages.append({"role": "user", "content": tool_results})

response = client.messages.create(
    model=MODEL,
    system=SYSTEM_PROMPT,
    max_tokens=4000,
    tools=[SEARCH_TOOL],
    messages=messages,
)

print("stop_reason:", response.stop_reason)
for block in response.content:
    print(block)
