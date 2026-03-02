import os
from .base import Action, ActionRegistry
from ..utils.schemas import ActionType
from ..storage.todo_store import TodoStore

@ActionRegistry.register(ActionType.CREATE_TODO)
class CreateTodoAction(Action):
    def validate(self, args: dict) -> bool:
        return "title" in args and "due_date" in args

    def execute(self, args: dict) -> dict:
        # Note: In a real app, workspace path should be injected
        workspace = os.path.join(os.getcwd(), "workspace")
        store = TodoStore(workspace)
        store.add_todo(args["title"], args["due_date"])
        return {"status": "success", "message": f"Created todo: {args['title']}"}
