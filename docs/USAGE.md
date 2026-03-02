# Usage Guide - AI Task Automation Agent

## Setup
1. Set your OpenAI API Key:
   ```bash
   $env:OPENAI_API_KEY = "sk-..."
   ```
2. Install dependencies:
   ```bash
   pip install openai pydantic
   ```

## Mode: Dry-run (Default)
Safe mode. Shows what the agent *would* do without touching your files.
```bash
python -m task_agent "Create a todo to buy milk"
```

## Mode: Execute
Requires human manual confirmation ('y') for every single action.
```bash
python -m task_agent "Search for 'Project Mars' in my notes" --execute
```

## Supported Actions
- **CREATE_TODO**: Adds a title and due date to `workspace/todos.json`.
- **APPEND_NOTE**: Adds text to a file in `workspace/`.
- **SEARCH_NOTES**: Finds files in `workspace/` containing a keyword.
- **CREATE_REPORT**: Generates a markdown report in `workspace/`.
- **LIST_FILES**: Lists all files in the `workspace/` folder.

## Audit Logs
All activities are logged to `agent_audit.log` in structured JSON format for easy auditing.
