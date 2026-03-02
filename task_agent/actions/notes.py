import os
import glob
from .base import Action, ActionRegistry
from ..utils.schemas import ActionType
from ..utils.security import get_safe_path

WORKSPACE_DIR = os.path.join(os.getcwd(), "workspace")

@ActionRegistry.register(ActionType.APPEND_NOTE)
class AppendNoteAction(Action):
    def validate(self, args: dict) -> bool:
        return "file" in args and "text" in args

    def execute(self, args: dict) -> dict:
        safe_path = get_safe_path(WORKSPACE_DIR, args["file"])
        with open(safe_path, "a") as f:
            f.write(args["text"] + "\n")
        return {"status": "success", "message": f"Appended to {args['file']}"}

@ActionRegistry.register(ActionType.SEARCH_NOTES)
class SearchNotesAction(Action):
    def validate(self, args: dict) -> bool:
        return "keyword" in args

    def execute(self, args: dict) -> dict:
        results = []
        # Search all .txt and .md files in workspace
        for file_path in glob.glob(os.path.join(WORKSPACE_DIR, "*.*")):
            if file_path.endswith((".txt", ".md")):
                with open(file_path, "r") as f:
                    if args["keyword"] in f.read():
                        results.append(os.path.basename(file_path))
        return {"status": "success", "results": results}

@ActionRegistry.register(ActionType.LIST_FILES)
class ListFilesAction(Action):
    def validate(self, args: dict) -> bool:
        return True

    def execute(self, args: dict) -> dict:
        files = os.listdir(WORKSPACE_DIR)
        return {"status": "success", "files": files}
