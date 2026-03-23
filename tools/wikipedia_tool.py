import requests


HEADERS = {
    "User-Agent": "AI-Research-Assistant/1.0 (https://example.com)"
}


def search_wikipedia(query):

    try:
        # Step 1: search page title
        search_url = "https://en.wikipedia.org/w/api.php"

        params = {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "format": "json"
        }

        search_response = requests.get(search_url, params=params, headers=HEADERS)

        if search_response.status_code != 200:
            return "Wikipedia search request failed."

        search_data = search_response.json()

        results = search_data.get("query", {}).get("search", [])

        if not results:
            return "No Wikipedia results found."

        page_title = results[0]["title"]

        # Step 2: get page summary
        summary_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{page_title}"

        summary_response = requests.get(summary_url, headers=HEADERS)

        if summary_response.status_code != 200:
            return "Wikipedia summary request failed."

        summary_data = summary_response.json()

        return summary_data.get("extract", "No summary available.")

    except Exception as e:
        return f"Wikipedia error: {e}"