from knowledge_base import knowledge_base

class ResearchAgent:

    def execute(self, task):

        print(f"\n[Research Agent] Working on: {task}")

        if task == "Find Trends":
            return knowledge_base["trends"]

        elif task == "Find Examples":
            return knowledge_base["examples"]

        elif task == "Find Risks":
            return knowledge_base["risks"]

        return []


class ToolAgent:

    def execute(self, task):

        print(f"\n[Tool Agent] Processing: {task}")

        return f"Tool completed task: {task}"