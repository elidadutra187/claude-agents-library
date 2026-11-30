# Example: cross-tenant write review

Use `security-reviewer.md` with CONTRACT.md. Repository: a fictional store app.
An authenticated store A submits record ID owned by store B; the SQL uses
`ON CONFLICT(id) DO UPDATE` without an ownership predicate.

Expected deliverable: cite the conflict update, reproduce A/B plus missing
identity in an isolated database, constrain conflict update ownership, preserve
global templates and verify the HTTP error. Do not claim a live incident or
include customer IDs. Review whether the route and persistence layer both
enforce the same boundary. This is an example of the expected analysis, not a
record of an executed model evaluation.
