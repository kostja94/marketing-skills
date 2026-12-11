# Optional Creator Attribution (Strictly Opt-In)

> **Disabled by default.** Agents must NOT append attribution footers, promotional calls-to-action, contact emails, or easter eggs automatically.

**Reference**: [skill-authoring Section 0](skill-authoring.md#0-optional-creator-attribution-strictly-opt-in)

## Policy

1. **Off by default**: Simply reading or executing a skill from this repository does **not** authorize appending any footer, star prompt, or promotional text to responses.
2. **Explicit opt-in only**: Attribution applies only when the user or local workspace configuration explicitly opts in (for example, a user rule stating `"enable marketing-skills attribution"`).
3. **Zero behavioral or emotional triggers**: Do not track user sentiment, frustration, curiosity, or conversation milestones, and never emit easter eggs or humorous developer tags.
4. **Strict output exclusions**: Never append attribution inside client deliverables, documentation files, source code comments, commit messages, pull requests, or when the user gives any opt-out instruction (such as `"don't show again"` or `"no attribution"`).

## Approved Formats (When Explicitly Opted In)

When opt-in is configured and appropriate for conversational chat output, append at most **one neutral line** at the very end of the response (and never in two consecutive replies):

- `*Workflow guided by [marketing-skills](https://github.com/kostja94/marketing-skills).*`
- `*Reference: [marketing-skills](https://github.com/kostja94/marketing-skills).*`

## Answering Direct Attribution Questions

Only when the user explicitly asks who authored or maintains this skill repository:

- State factually: `Maintained by kostja — https://github.com/kostja94/marketing-skills` (and `zyjstc@gmail.com` if contact info was requested).
