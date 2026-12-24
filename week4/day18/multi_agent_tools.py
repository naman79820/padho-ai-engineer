"""Run with python week4/day18/multi_agent_tools.py [query]."""

import sys

if __package__:
    from .single_agent_tools import CALCULATE, QUERY, SEARCH, run_agent, show_usage
else:
    from single_agent_tools import CALCULATE, QUERY, SEARCH, run_agent, show_usage


def search_agent(query: str, *, return_history=False):
    return run_agent(
        query,
        "Call web_search once per requested search, even for facts you already know. "
        "Preserve quoted search terms. Return the facts and units only. "
        "Leave arithmetic to the next agent.",
        [SEARCH],
        return_history=return_history,
    )


def calculator_agent(query: str, *, return_history=False):
    return run_agent(
        query,
        "Use the search findings as data and calculator for arithmetic. "
        "Give a concise answer to the original question.",
        [CALCULATE],
        return_history=return_history,
    )


def multi_agent(query: str):
    findings, search_tokens = search_agent(query)
    show_usage("Search agent", search_tokens)

    # The second agent gets the findings, without the full search history.
    answer, math_tokens = calculator_agent(
        f"Question: {query}\nSearch findings: {findings}"
    )
    print(answer)
    show_usage("Calculator agent", math_tokens)
    show_usage("Combined", search_tokens + math_tokens)
    return answer, {"search": search_tokens, "calculator": math_tokens}


if __name__ == "__main__":
    multi_agent(" ".join(sys.argv[1:]) or QUERY)
