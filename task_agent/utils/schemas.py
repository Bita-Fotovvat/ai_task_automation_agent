from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from enum import Enum

class ActionType(str, Enum):
    CREATE_TODO = "create_todo"
    APPEND_NOTE = "append_note"
    SEARCH_NOTES = "search_notes"
    CREATE_REPORT = "create_markdown_report"
    LIST_FILES = "list_workspace_files"

class ActionModel(BaseModel):
    type: ActionType
    args: Dict[str, Any]

class AgentPlan(BaseModel):
    intent: str
    plan: List[str]
    actions: List[ActionModel]

class TaskResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
