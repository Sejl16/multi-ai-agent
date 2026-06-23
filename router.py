from workers import ResearchAgent, ToolAgent

class RouterAgent:

    def __init__(self):
        self.research_agent = ResearchAgent()
        self.tool_agent = ToolAgent()

    def route_task(self, task):

        print(f"\n[Router Agent] Routing task: {task}")

        if task in [
            "Find Trends",
            "Find Examples",
            "Find Risks"
        ]:
            return self.research_agent.execute(task)

        return self.tool_agent.execute(task)