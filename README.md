# Claude Agents Library

Reusable, tool-neutral specialist instructions. These Markdown prompts are
not a running orchestration service or a claim of autonomous production access.

## Catalog

| Agent | Scope |
|---|---|
| [Product engineer](agents/product-engineer.md) | Engineering delivery |
| [Code reviewer](agents/code-reviewer.md) | Independent change review |
| [Architecture](agents/architect.md) | System boundaries, migration and cost-aware decisions |
| [Security](agents/security-reviewer.md) | Authorization and sensitive-data boundaries |
| [Frontend](agents/frontend-engineer.md) | Accessible responsive product interfaces |
| [Backend](agents/backend-engineer.md) | Tenant-scoped application and persistence logic |
| [UX/UI](agents/ux-researcher.md) | Task clarity and evidence-based usability |
| [Growth](agents/growth-analyst.md) | Falsifiable experiments and contribution economics |
| [SEO/GEO/AEO](agents/search-strategist.md) | Useful discoverable content with traceable claims |
| [Analytics](agents/analytics-engineer.md) | Auditable datasets and metric definitions |
| [E-commerce](agents/commerce-integrator.md) | Platform installation and tenant lifecycle |
| [Automation](agents/automation-engineer.md) | Event-driven workflows and idempotent side effects |
| [QA](agents/qa-engineer.md) | Independent acceptance and regression evidence |
| [Academic research](agents/academic-researcher.md) | Reproducible scholarship and participant privacy |

## Installation and use

Clone this repository or download the selected agent and CONTRACT.md. Supply
both as instructions to your authorized AI environment, then provide the real
repository, task, constraints and acceptance criteria. Agents have no embedded
credentials or automatic tool grants. Native Claude Code/Codex adapters are not
included; use your environment's supported instruction mechanism.

Example: use `security-reviewer` to inspect a store-scoped save endpoint;
provide the route, service and test fixture, not production tokens. See the
[worked fictional task](examples/tenant-review.md).

## Quality and evaluation

Require evidence-backed findings, explicit unknowns and meaningful failure-path
checks. [Scenario fixtures](evaluations/scenarios.json) and the
[rubric](evaluations/README.md) define acceptance. They are not published model
scores. No model API or paid benchmark runs in CI.

## Relationship to the skills repositories

This library defines roles, inputs and deliverables. It does not copy the design
methodology in [skills-elida](https://github.com/elidadutra187/skills-elida), the
third-party skill collection in [claude-skills](https://github.com/elidadutra187/claude-skills),
or the app-building procedures in Complete-App-Builder-Skills. Consult each
source's current visibility, attribution and license before reuse. Do not
represent upstream instructions as original ELUNA Lab code.

Run the dependency-free structural check: `python scripts/validate.py`.
[MIT license](LICENSE) · [Security policy](SECURITY.md)
