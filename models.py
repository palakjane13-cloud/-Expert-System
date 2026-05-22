class Rule:
    def __init__(self, conditions, conclusion):
        self.conditions = conditions
        self.conclusion = conclusion

    def is_applicable(self, facts):
        return all(cond in facts for cond in self.conditions)

    def __repr__(self):
        return f"IF {' AND '.join(self.conditions)} → {self.conclusion}"


class KnowledgeBase:
    def __init__(self):
        self.rules = []

    def add_rule(self, rule):
        self.rules.append(rule)

    def get_applicable_rules(self, facts):
        return [r for r in self.rules if r.is_applicable(facts)]