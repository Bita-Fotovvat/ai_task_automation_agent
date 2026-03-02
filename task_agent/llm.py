import os
import json
import logging
from openai import OpenAI
from typing import Dict, Any, Type
from .utils.schemas import AgentPlan

class LLMClient:
    def __init__(self, model: str = "gpt-4o-mini", timeout: float = 30.0):
        self.client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        self.model = model
        self.timeout = timeout

    def get_action_proposal(self, prompt: str) -> AgentPlan:
        system_prompt = """
        You are a secure Task Automation Agent. 
        Your goal is to parse user intent into a structured plan and list of actions.
        ONLY use the following actions:
        - create_todo(title: str, due_date: str)
        - append_note(file: str, text: str)
        - search_notes(keyword: str)
        - create_markdown_report(summary: str)
        - list_workspace_files()

        All file operations must be relative to the workspace/ directory.
        Respond ONLY with a JSON object matching the AgentPlan schema.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"},
                timeout=self.timeout
            )
            
            content = response.choices[0].message.content
            plan_dict = json.loads(content)
            return AgentPlan(**plan_dict)
            
        except Exception as e:
            logging.error(f"LLM Error: {e}")
            raise RuntimeError(f"Failed to get proposal from LLM: {e}")
