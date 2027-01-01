# Lifestyle Mode Shared Standards

- **1 Skill, 10 Playbooks**: `lifestyle-mode` routes requests to one of the 10 playbooks in `playbooks/` and invokes supporting skills for specialized steps.
- **Evidence Tags**: Use `[MEASURED]` for verified facts/logs, `[INFERRED]` for logical deductions, and `[GUESS]` for unverified assumptions.
- **On-Demand Audit**: When asked to show work or audit a decision, output the `show-me-your-work` table.
- **Reflect and improve**: After every task, run `reflect-and-improve`. At the start of a task, apply the relevant lessons.
