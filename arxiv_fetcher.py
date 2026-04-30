import arxiv

class ArxivFetcher:
    def __init__(self, query, max_results=10):
        self.query = query
        self.max_results = max_results
        self.client = arxiv.Client()

    def fetch_papers(self):
        """从 arXiv 抓取论文元数据"""
        search = arxiv.Search(
            query=self.query,
            max_results=self.max_results,
            sort_by=arxiv.SortCriterion.Relevance
        )
        results = list(self.client.results(search))
        return results