import os
import json
from typing import List, Dict, Any

class TodoStore:
    def __init__(self, workspace_path: str):
        self.file_path = os.path.join(workspace_path, "todos.json")
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump([], f)

    def add_todo(self, title: str, due_date: str):
        todos = self.get_all()
        todos.append({"id": len(todos) + 1, "title": title, "due_date": due_date, "status": "pending"})
        with open(self.file_path, "w") as f:
            json.dump(todos, f, indent=2)

    def get_all(self) -> List[Dict[str, Any]]:
        with open(self.file_path, "r") as f:
            return json.load(f)
