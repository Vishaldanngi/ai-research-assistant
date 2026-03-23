import requests
from bs4 import BeautifulSoup


def web_search(query):

    url = "https://duckduckgo.com/html/"
    params = {"q": query}

    results = []

    response = requests.post(url, data=params)

    soup = BeautifulSoup(response.text, "html.parser")

    links = soup.select(".result__a")

    for link in links[:5]:

        title = link.get_text()
        href = link.get("href")

        results.append({
            "title": title,
            "link": href
        })

    return results