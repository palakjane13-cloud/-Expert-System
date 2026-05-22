from models import Rule, KnowledgeBase
from rules import load_rules


class ForwardChainer:
    def __init__(self, knowledge_base):
        self.kb = knowledge_base

    def infer(self, initial_facts):
        facts = set(initial_facts)
        log = []
        changed = True
        while changed:
            changed = False
            for rule in self.kb.get_applicable_rules(facts):
                if rule.conclusion not in facts:
                    facts.add(rule.conclusion)
                    log.append(f"  Rule fired: {rule} → '{rule.conclusion}'")
                    changed = True
        return facts, log


class ExpertSystem:
    def __init__(self):
        self.kb = load_rules()
        self.engine = ForwardChainer(self.kb)

    def diagnose(self, symptoms):
        user_facts = [s.strip().lower() for s in symptoms]
        final_facts, log = self.engine.infer(user_facts)

        # Remove user symptoms — only return inferred diseases
        inferred = final_facts - set(user_facts)

        # Print inference log
        if log:
            print("\n--- Inference Log ---")
            for entry in log:
                print(entry)

        return inferred


if __name__ == "__main__":
    expert_system = ExpertSystem()

    print("Welcome to the Medical Expert System!")

    while True:
        raw = input("\nEnter your symptoms (comma-separated) or 'quit' to exit: ")

        if raw.strip().lower() == "quit":
            print("Goodbye!")
            break

        if not raw.strip():
            print("No symptoms entered. Please try again.")
            continue

        user_symptoms = raw.strip().split(",")
        result = expert_system.diagnose(user_symptoms)

        if result:
            print("\nDiagnosis:")
            for i, disease in enumerate(sorted(result), 1):
                print(f"  {i}. {disease.replace('_', ' ').title()}")
        else:
            print("\nDiagnosis: No disease detected. Try adding more symptoms.")