# AI Task Automation Agent

A secure, modular AI Task Automation Agent in Python that prioritizes control, limitation, and safety.

## Key Features
- **Least Privilege**: Only performs actions from a strict allowlist.
- **Human Approval Gate**: Requires confirmation before executing any action.
- **Audit Logs**: Every decision and tool call is logged in structured JSON.
- **Sandboxed Workspace**: File operations are restricted to the `./workspace/` directory.
- **Structured LLM Interface**: Deterministic JSON-only communication with the LLM.

## Architecture
- `task_agent/cli.py`: CLI Entrypoint.
- `task_agent/agent.py`: Orchestration logic.
- `task_agent/policy.py`: Security policy enforcement.
- `task_agent/actions/`: Modular action implementations.
- `task_agent/llm.py`: OpenAI wrapper.

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install openai pydantic
   ```
3. Set your OpenAI API key in your environment:
   - **Windows (PowerShell):** `$env:OPENAI_API_KEY = "your-key-here"`
   - **Linux/macOS:** `export OPENAI_API_KEY="your-key-here"`

## Usage
```bash
python -m task_agent "Create a todo for tomorrow" --dry-run
```

## Security
See [THREAT_MODEL.md](docs/THREAT_MODEL.md) for detailed security considerations.
