"""Run all three architectures with python week4/day18/compare_agents.py [query]."""

import sys
from collections import Counter

if __package__:
    from .single_agent_tools import MODEL, single_agent
    from .multi_agent_tools import multi_agent
    from .supervisor_agent_tools import supervisor_agent
else:
    from single_agent_tools import MODEL, single_agent
    from multi_agent_tools import multi_agent
    from supervisor_agent_tools import supervisor_agent


BENCHMARK = (
    "Use two separate web searches, one for 'Burj Khalifa total height metres' "
    "and one for 'Eiffel Tower total height including antenna metres 2022'. "
    "Then use the calculator twice, once to add the heights and once to subtract "
    "the shorter from the taller. Report both heights, sum and difference in metres."
)


def compare(query: str):
    print(f"Model: {MODEL}\nQuery: {query}")
    totals = {}
    for name, run in [
        ("Single", single_agent),
        ("Sequential", multi_agent),
        ("Supervisor", supervisor_agent),
    ]:
        print(f"\n--- {name} ---")
        _, usage = run(query)
        totals[name] = usage if isinstance(usage, Counter) else sum(usage.values(), Counter())

    print("\nArchitecture   LLM calls  Searches  Calculations    Prompt  Completion     Total")
    for name, counts in totals.items():
        print(f"{name:<14}{counts['calls']:>10}{counts['web_search']:>10}"
              f"{counts['calculator']:>14}{counts['prompt']:>10}"
              f"{counts['completion']:>12}{counts['total']:>10}")
    if query == BENCHMARK:
        for name, counts in totals.items():
            if (counts["web_search"], counts["calculator"]) != (2, 2):
                print(f"Warning: {name} did not complete exactly two searches and two "
                      "calculations. Its token count covers a different workload.")
    return totals


if __name__ == "__main__":
    compare(" ".join(sys.argv[1:]) or BENCHMARK)
