import os
from datetime import datetime
from .base import Action, ActionRegistry
from ..utils.schemas import ActionType
from ..utils.security import get_safe_path

WORKSPACE_DIR = os.path.join(os.getcwd(), "workspace")

@ActionRegistry.register(ActionType.CREATE_REPORT)
class CreateReportAction(Action):
    def validate(self, args: dict) -> bool:
        return "summary" in args

    def execute(self, args: dict) -> dict:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"report_{timestamp}.md"
        safe_path = get_safe_path(WORKSPACE_DIR, filename)
        
        content = f"# Task Report\n\nDate: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n## Summary\n{args['summary']}\n"
        
        with open(safe_path, "w") as f:
            f.write(content)
            
        return {"status": "success", "message": f"Created report: {filename}"}
