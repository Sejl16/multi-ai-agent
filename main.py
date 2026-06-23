from planner import PlannerAgent
from router import RouterAgent
from memory import save_memory, get_memory


class FinalSynthesizer:

    def generate_report(self, memory):

        report = "\n\n========== FINAL REPORT ==========\n"

        report += "\n1. KEY TRENDS\n"

        for item in memory["Find Trends"]:
            report += f"- {item}\n"

        report += "\n2. REAL WORLD EXAMPLES\n"

        for item in memory["Find Examples"]:
            report += f"- {item}\n"

        report += "\n3. RISKS\n"

        for item in memory["Find Risks"]:
            report += f"- {item}\n"

        report += """
4. FINAL SUMMARY

AI is transforming healthcare through
diagnosis, personalized medicine,
medical imaging and predictive analytics.

Organizations such as IBM Watson,
DeepMind and PathAI are already using AI
in healthcare.

However, challenges such as privacy,
security and algorithm bias must be
addressed for safe adoption.
"""

        return report


def main():

    print("=" * 50)
    print("MULTI AGENT AI RESEARCH ASSISTANT")
    print("=" * 50)

    query = input("\nEnter Research Topic: ")

    planner = PlannerAgent()
    router = RouterAgent()
    synthesizer = FinalSynthesizer()

    tasks = planner.create_plan(query)

    print("\nGenerated Tasks:")

    for task in tasks:
        print("-", task)

    for task in tasks:

        result = router.route_task(task)

        save_memory(task, result)

    final_report = synthesizer.generate_report(
        get_memory()
    )

    print(final_report)


if __name__ == "__main__":
    main()