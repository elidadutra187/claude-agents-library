# Claude Agents Library

Reusable, tool-neutral agent instructions for practical engineering and product workflows. Prompts are Markdown, not standalone executable agents.

## Available agents

| Agent | Purpose |
|---|---|
| [Code reviewer](agents/code-reviewer.md) | Evidence-based review, security, regressions and actionable findings |
| [Product engineer](agents/product-engineer.md) | Scope, implement and verify a maintainable product increment |

## Usage
Copy an agent's instructions into your chosen AI coding environment and provide the relevant repository, requirements and approved tools. Keep production access and secrets out of prompts.

## Quality principles
Review source before claiming implementation, distinguish test results from assumptions, minimize personal data, and keep changes reversible.

## Roadmap
Additional design, marketing and operations agents will be added as usable, independently documented files. No automated orchestrator is included yet.

See [LICENSE](LICENSE).
