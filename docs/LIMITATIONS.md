# Limitations & Safety Disclosure

## Scope
The agent is strictly limited to the `./workspace/` directory and the five pre-defined tool actions. It cannot:
- Access the internet (except for OpenAI API calls).
- Run shell commands.
- Read system files.
- Manage processes.

## AI Hallucinations
While the policy layer blocks many risks, the LLM may still:
- Propose incorrect arguments.
- Propose actions that are logically inconsistent.
- Fail to follow the plan. 
**Always review the proposed actions before confirming them in `--execute` mode.**

## Security Status
This is a demonstration project. While it implements several guardrails (sandboxing, allowlists, human-in-the-loop), it should not be given access to production environments or highly sensitive credentials without further hardening.
