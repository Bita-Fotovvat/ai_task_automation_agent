import logging
from .llm import LLMClient
from .policy import Policy
from .actions.base import ActionRegistry
from .utils.schemas import AgentPlan, ActionModel

class TaskAgent:
    def __init__(self, dry_run: bool = True, verbose: bool = False):
        self.dry_run = dry_run
        self.verbose = verbose
        self.llm = LLMClient()
        self.policy = Policy()

    def run(self, prompt: str):
        print(f"\n[Agent] Thinking about: {prompt}")
        
        # 1. Get proposal from LLM
        proposal: AgentPlan = self.llm.get_action_proposal(prompt)
        
        print(f"\n[Plan] Intent: {proposal.intent}")
        for step in proposal.plan:
            print(f" - {step}")
            
        print(f"\n[Proposed Actions]")
        for i, action in enumerate(proposal.actions):
            print(f" {i+1}. {action.type} with {action.args}")
            
            # 2. Policy Check
            if not self.policy.validate_action(action) or not self.policy.risk_scan(action):
                print(f" !!! Action {i+1} BLOCKED by policy.")
                continue
                
            # 3. Execution / Approval Gate
            if self.dry_run:
                print(f" (Dry-run) Action {i+1} would be executed.")
            else:
                confirm = input(f" Approve action {i+1}? (y/N): ")
                if confirm.lower() == 'y':
                    try:
                        handler = ActionRegistry.get_action(action.type)
                        result = handler.execute(action.args)
                        print(f" [Success] {result.get('message', 'Action completed')}")
                    except Exception as e:
                        print(f" [Error] Failed to execute action: {e}")
                else:
                    print(f" [Skipped] Action {i+1} rejected by user.")
