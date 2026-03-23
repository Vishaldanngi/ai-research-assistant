from tools.wikipedia_tool import search_wikipedia
from tools.web_search import web_search


def research_agent(state):

    print("\n[Research Agent] Searching for information...")

    # Wikipedia research
    wiki_data = search_wikipedia(state.query)

    state.research_notes.append({
        "source": "Wikipedia",
        "content": wiki_data
    })

    # Web search results
    web_results = web_search(state.query)

    for r in web_results:

        state.research_notes.append({
            "source": "Web Search",
            "content": r["title"],
            "link": r["link"]
        })

    return state