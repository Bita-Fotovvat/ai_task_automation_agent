import pytest
import os
from task_agent.policy import Policy
from task_agent.utils.schemas import ActionModel, ActionType
from task_agent.utils.security import get_safe_path, SecurityError

def test_policy_allowlist():
    policy = Policy()
    
    # Allowed
    allowed = ActionModel(type=ActionType.CREATE_TODO, args={"title": "test", "due_date": "today"})
    assert policy.validate_action(allowed) is True
    
    # Not allowed
    class FakeType: pass
    disallowed = ActionModel(type="shell_exec", args={"cmd": "rm -rf /"})
    assert policy.validate_action(disallowed) is False

def test_path_sandbox():
    base_dir = os.path.join(os.getcwd(), "workspace")
    
    # Safe
    safe_path = get_safe_path(base_dir, "test.txt")
    assert safe_path.endswith("workspace\\test.txt") # Windows path
    
    # Unsafe
    with pytest.raises(SecurityError):
        get_safe_path(base_dir, "../secret.txt")

def test_risk_scan():
    policy = Policy()
    
    # Safe
    safe_action = ActionModel(type=ActionType.APPEND_NOTE, args={"file": "note.txt", "text": "hello"})
    assert policy.risk_scan(safe_action) is True
    
    # Traversal attempt in args
    risky_action = ActionModel(type=ActionType.APPEND_NOTE, args={"file": "../../etc/passwd", "text": "oops"})
    assert policy.risk_scan(risky_action) is False
