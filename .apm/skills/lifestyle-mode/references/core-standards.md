# Lifestyle Mode Shared Standards

- **1 Skill, 10 Playbooks**: `lifestyle-mode` routes requests to one of the 10 playbooks in `playbooks/` and invokes supporting skills for specialized steps.
- **Evidence Tags**: Use `[MEASURED]` for verified facts/logs, `[INFERRED]` for logical deductions, and `[GUESS]` for unverified assumptions.
- **On-Demand Audit**: When asked to show work or audit a decision, output the `show-me-your-work` table.
- **Reflect and improve**: Run `reflect-and-improve` in learn mode before the task, in quality-loop mode before every report (with `deep-review` and the playbook verification gate as part of that loop when the playbook already names them), and in end-of-task mode after the report.
