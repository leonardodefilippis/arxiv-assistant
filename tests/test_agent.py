"""Offline tests of the agent loop, with a fake model and a fake search.

No API is called: run_agent gets the fakes instead of the real client and search.
"""

from types import SimpleNamespace

import pytest

from agent import MAX_SEARCHES, MAX_TURNS, run_agent

# --- Scaffolding: fake model replies, fake client, fake search ---

FAKE_USAGE = SimpleNamespace(input_tokens=100, output_tokens=10)


def text_reply(text):
    """A model reply that ends the loop with a final text."""
    return SimpleNamespace(
        stop_reason="end_turn",
        content=[SimpleNamespace(type="text", text=text)],
        usage=FAKE_USAGE,
    )


def search_reply(*queries):
    """A model reply that asks for one search per query, in the same turn."""
    blocks = [
        SimpleNamespace(
            type="tool_use",
            id=f"call_{i}",
            name="search_arxiv",
            input={"query": q},
        )
        for i, q in enumerate(queries)
    ]
    return SimpleNamespace(stop_reason="tool_use", content=blocks, usage=FAKE_USAGE)


class FakeClient:
    """Returns the scripted replies in order, and records every call."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = []  # the keyword arguments of each call
        self.messages = SimpleNamespace(create=self.create)

    def create(self, **kwargs):
        # Copy the message list: run_agent keeps appending to the same list,
        # and we want to see what was sent at the time of this call.
        self.calls.append({**kwargs, "messages": list(kwargs["messages"])})
        return self.replies.pop(0)


class FakeSearch:
    """Returns one canned paper per search, and records the queries.

    The same query always returns the same paper, so repeated searches
    can be used to test that papers are not counted twice.
    """

    def __init__(self):
        self.queries = []
        self.ids = {}  # query -> fake arXiv id

    def __call__(self, query, max_results=10):
        self.queries.append(query)
        paper_id = self.ids.setdefault(query, f"0000.{len(self.ids) + 1:05d}")
        return [
            {
                "id": paper_id,
                "title": "A fake paper",
                "authors": ["A. Author"],
                "published": "2026-01-01",
                "abstract": "A fake abstract.",
                "url": f"https://arxiv.org/abs/{paper_id}",
            }
        ]


def tool_results_sent(client, call_index):
    """The tool_result texts sent to the model at the start of call `call_index`."""
    last_user_message = client.calls[call_index]["messages"][-1]
    return [
        part["content"]
        for part in last_user_message["content"]
        if part["type"] == "tool_result"
    ]


# --- Tests ---


def test_answer_without_searching():
    client = FakeClient([text_reply("Final reply.")])
    search = FakeSearch()

    run = run_agent("A question?", client=client, search=search)

    assert run["reply"] == "Final reply."
    assert run["papers"] == []
    assert search.queries == []
    assert len(client.calls) == 1


def test_rejected_query_does_not_use_a_search():
    # Turn 1: a query without a field, which run_tool rejects. Turn 2: final reply.
    client = FakeClient([search_reply("double descent"), text_reply("Final reply.")])
    search = FakeSearch()

    run = run_agent("A question?", client=client, search=search)

    assert run["reply"] == "Final reply."
    assert run["papers"] == []
    assert search.queries == []  # arXiv was never called
    results = tool_results_sent(client, 1)
    assert len(results) == 1
    assert results[0].startswith("Rejected")


def test_at_most_max_searches_even_within_one_turn():
    # Turn 1 uses all searches but one. Turn 2 asks for 3 more in one go:
    # only the first can run, the other two must be refused.
    first_turn = [f'abs:"topic {i}"' for i in range(MAX_SEARCHES - 1)]
    client = FakeClient(
        [
            search_reply(*first_turn),
            search_reply('abs:"a"', 'abs:"b"', 'abs:"c"'),
            text_reply("Final reply."),
        ]
    )
    search = FakeSearch()

    run_agent("A question?", client=client, search=search)

    assert len(search.queries) == MAX_SEARCHES
    results = tool_results_sent(client, 2)
    assert results[0].startswith("<paper")  # the last allowed search ran
    assert results[1:] == ["No searches left.", "No searches left."]
    # Once the budget is used up, the model is told to answer.
    last_parts = client.calls[2]["messages"][-1]["content"]
    assert last_parts[-1]["type"] == "text"
    assert last_parts[-1]["text"].startswith("No searches left. Answer now")


def test_loop_stops_after_max_turns():
    # The model never stops asking. Its queries are rejected, so the search
    # budget is never used up: only MAX_TURNS can end the loop.
    client = FakeClient([search_reply("no field") for _ in range(MAX_TURNS)])
    search = FakeSearch()

    with pytest.raises(RuntimeError):
        run_agent("A question?", client=client, search=search)

    assert len(client.calls) == MAX_TURNS
    assert search.queries == []


def test_papers_seen_are_collected_once_each():
    # Turn 1: two different searches. Turn 2: one of them again, plus a rejected one.
    client = FakeClient(
        [
            search_reply('abs:"a"', 'abs:"b"'),
            search_reply('abs:"a"', "no field"),
            text_reply("Final reply [0000.00001]."),
        ]
    )
    search = FakeSearch()

    run = run_agent("A question?", client=client, search=search)

    assert len(search.queries) == 3  # the repeated search did run
    assert [paper["id"] for paper in run["papers"]] == ["0000.00001", "0000.00002"]


def test_query_log_and_token_counts():
    # Turn 1: one search and one rejected query. Turn 2: final reply.
    client = FakeClient(
        [search_reply('abs:"a"', "no field"), text_reply("Final reply.")]
    )
    search = FakeSearch()

    run = run_agent("A question?", client=client, search=search)

    assert [entry["outcome"] for entry in run["queries"]] == ["searched", "rejected"]
    assert run["queries"][0]["ids"] == ["0000.00001"]
    assert run["queries"][1]["ids"] == []
    assert run["turns"] == 2
    assert run["input_tokens"] == 2 * FAKE_USAGE.input_tokens
    assert run["output_tokens"] == 2 * FAKE_USAGE.output_tokens
