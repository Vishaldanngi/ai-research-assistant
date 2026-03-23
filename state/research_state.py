class ResearchState:
    def __init__(self, query):
        self.query = query
        self.plan = []
        self.research_notes = []
        self.pro_arguments = []
        self.con_arguments = []
        self.fact_checks = []
        self.critique = ""
        self.final_report = ""