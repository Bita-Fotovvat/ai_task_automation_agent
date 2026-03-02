from abc import ABC, abstractmethod
from typing import Dict, Any, Type
from ..utils.schemas import ActionType, ActionModel

class Action(ABC):
    @abstractmethod
    def validate(self, args: Dict[str, Any]) -> bool:
        pass

    @abstractmethod
    def execute(self, args: Dict[str, Any]) -> Dict[str, Any]:
        pass

class ActionRegistry:
    _registry: Dict[ActionType, Type[Action]] = {}

    @classmethod
    def register(cls, action_type: ActionType):
        def wrapper(action_cls: Type[Action]):
            cls._registry[action_type] = action_cls
            return action_cls
        return wrapper

    @classmethod
    def get_action(cls, action_type: ActionType) -> Action:
        action_cls = cls._registry.get(action_type)
        if not action_cls:
            raise ValueError(f"Action type '{action_type}' not registered.")
        return action_cls()
