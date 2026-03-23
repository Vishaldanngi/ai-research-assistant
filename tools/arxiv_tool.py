import arxiv

def search_arxiv(query):
    papers = []

    search = arxiv.Search(query=query, max_results=3)

    for paper in search.results():
        papers.append(f"ARXIV: {paper.title}")

    return papers