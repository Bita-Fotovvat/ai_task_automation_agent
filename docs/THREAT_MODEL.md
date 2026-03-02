# Threat Model - AI Task Automation Agent

## Assets
- Local workspace files (`./workspace/`)
- OpenAI API Key (User environment)
- System integrity (outside workspace)

## Threats & Mitigations

### 1. Prompt Injection
- **Threat**: User or external data (if scraped) could trick the LLM into proposing malicious actions.
- **Mitigation**: LLM output is parsed into a strict Pydantic schema. Proposals are piped into a Policy layer that enforces an explicit allowlist.

### 2. Unauthorized File Access
- **Threat**: Agent tries to read/write files outside the workspace (e.g., `../.ssh/id_rsa`).
- **Mitigation**: Path sandboxing utility (`get_safe_path`) validates all file paths. Policy risk scan detects `..` traversal strings.

### 3. Execution of Arbitrary Code
- **Threat**: LLM proposes a `shell_exec` action.
- **Mitigation**: No shell execution tool exists in the registry. Policy blocks any action type not in the specific allowlist.

### 4. Secret Leakage
- **Threat**: API keys or sensitive data are printed to logs.
- **Mitigation**: Structured JSON logs include redaction logic for strings matching common secret patterns (e.g., `sk-`).

### 5. Infinite Loops / Resource Exhaustion
- **Threat**: Recursive tool calls or massive task lists.
- **Mitigation**: Timeouts on LLM calls. Human-in-the-loop requires manual approval for every action in `--execute` mode.
