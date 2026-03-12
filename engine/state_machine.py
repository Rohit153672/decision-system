import json
from services.external_service import fraud_check
from services.retry_handler import retry_operation
from engine.rule_engine import RuleEngine


class StateMachine:

    def __init__(self, workflow_type):

        with open("config/workflows.json") as f:
            config = json.load(f)

        self.workflow = config[workflow_type]

        self.transitions = self.workflow["transitions"]

        self.rule_engine = RuleEngine(workflow_type)


    def run(self, data):

        current_state = "SUBMITTED"

        state_trace = []

        while True:

            if current_state == "SUBMITTED":

                next_state = self.transitions[current_state]


            elif current_state == "VALIDATED":

                try:

                    retry_operation(fraud_check)

                    next_state = self.transitions[current_state]

                except:

                    return "MANUAL_REVIEW", "fraud_service_failure", state_trace


            elif current_state == "FRAUD_CHECK":

                next_state = self.transitions[current_state]


            elif current_state == "RULE_EVALUATION":

                decision, rule = self.rule_engine.evaluate(data)

                return decision, rule, state_trace


            state_trace.append((current_state, next_state))

            current_state = next_state