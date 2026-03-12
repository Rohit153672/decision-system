import json


class RuleEngine:

    def __init__(self, workflow_type):

        with open("config/workflows.json") as f:
            config = json.load(f)

        self.rules = config[workflow_type]["rules"]

    def evaluate(self, data):

        for rule in self.rules:

            condition = rule["condition"]

            if eval(condition, {}, data):

                return rule["decision"], rule["name"]

        return "REJECTED", "no_rule_match"