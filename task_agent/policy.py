import logging
from .utils.schemas import ActionModel, ActionType
from .actions.base import ActionRegistry

class Policy:
    def __init__(self):
        self.allowed_actions = [
            ActionType.CREATE_TODO,
            ActionType.APPEND_NOTE,
            ActionType.SEARCH_NOTES,
            ActionType.CREATE_REPORT,
            ActionType.LIST_FILES
        ]

    def validate_action(self, action: ActionModel) -> bool:
        # Check allowlist
        if action.type not in self.allowed_actions:
            logging.warning(f"Policy Violation: Action type '{action.type}' not in allowlist.")
            return False
        
        # Check action-specific validation
        try:
            handler = ActionRegistry.get_action(action.type)
            if not handler.validate(action.args):
                logging.warning(f"Validation Failed: Invalid arguments for action '{action.type}'.")
                return False
        except Exception as e:
            logging.error(f"Policy Error: {e}")
            return False
            
        return True

    def risk_scan(self, action: ActionModel) -> bool:
        """
        Scan for high-risk patterns in arguments.
        """
        # Block directory traversal strings just in case
        for val in action.args.values():
            if isinstance(val, str) and (".." in val or "/" == val[0] or "\\" == val[0]):
                logging.warning(f"Risk Detected: Possible directory traversal in arguments.")
                return False
        return True
