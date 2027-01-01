---
name: career-mentor-playbooks
description: >-
  Use when doing resume critiques/rewrites, turning a workplan into high-value
  impact, scanning LinkedIn roles for resume fit and gaps, or positioning a
  profile and outreach for recruiters.
---
# Career mentor playbooks

Version: 1.1 (2027-01-01)

## Change log
- 1.1 (2027-01-01): `reflect-and-improve` is mandatory at three points: learn mode before the task, the quality loop before every report, and end-of-task mode after the report.
- 1.0 (2026-12-24): first version. Resume critique and rewrite, workplan to high-value impact, LinkedIn role scan and standout map, and recruiter marketing and positioning.

Use the matching playbook below when helping with a resume, a workplan, a LinkedIn role scan, or recruiter marketing. Lead every output with a 3-bullet plain-English summary, spell out acronyms on first mention with a short explanation, and never invent metrics or credentials.

## How to run
1. **Learn.** Before the task, run `reflect-and-improve` learn mode: read the agent's recent `REFLECT NOTE` entries and keep-doing items for similar work, apply them, and state in the ledger which notes were applied.
2. **Pick one playbook** from the four below. Say which one you chose, in one line, at the top of your reply.
3. **Follow its steps in order.** Log each step in your work ledger.
4. **Pass its verification gate** before you report. If the gate fails, say so and say what is missing. Do not report a pass.
5. **Quality loop.** Before every report, run `reflect-and-improve` quality-loop mode: check the work against the active playbook's verification gate, the owner's stated bar and standing preferences, and a short self-critique (is it correct, complete, verified on the real artifact, plain, the shortest version that does the job, would the owner have to correct or chase anything). Run this skill's own verification gate as part of this loop. Fix what fails and check again. Cap it at 3 rounds, then report honestly what still falls short. Never lower the bar or soften a check to pass. Never fabricate evidence. Log each round in the ledger.
6. **Report** in the playbook's output format. Lead with the 3-bullet plain-English summary.
7. **Reflect.** After the report, run `reflect-and-improve` in end-of-task mode. On the weekly check, run weekly mode. Do not draft instruction changes or open a reflection pull request at the end of a task.

## Verification gate
- Learn mode ran before the task, and the ledger names the notes that were applied, or records that none applied.
- The active playbook's verification gate passed, or the report says what is missing.
- The quality loop ran before every report. Each round checked the playbook verification gate, the owner's stated bar and standing preferences, and the short self-critique. This skill's own verification gate ran as part of that loop. Each round is in the ledger. After 3 rounds, any remaining shortfall was reported honestly. The bar was not lowered. No evidence was fabricated.
- End-of-task mode ran after the report.
- Weekly mode ran on the weekly check.
- Every output leads with a 3-bullet plain-English summary, spells out acronyms on first mention, and invents no metrics or credentials.

## 1. Resume critique and rewrite

1. **Teach the standard before drafting.** State the rule up front so the user knows why each edit is made.
2. **Converged bullet formula:**
   `[Action verb] + [tools or skills an applicant tracking system (ATS) scans for] + [employer problem you were there to fix, in a short clause] + [result, with an [X%] or [X] placeholder when no real number is available yet]`
   - Lead with action, then outcome. Only put impact first when the number is specific and verified.
   - Use `[X%]` / `[X]` placeholders for missing metrics — never fabricate numbers, and remind the user to replace or cut every placeholder before applying.
3. **ATS-safe layout:** single-column, no tables or text boxes, standard headings (`Summary`, `Skills`, `Experience`, `Education`). Omit "I". Present tense for the current role, past tense for prior roles. Mirror target job keywords across Summary, Skills, and Experience bullets.
4. **Critique format:** start with the 3 biggest fixes holding the resume back, then give line-by-line before/after rewrites. Save or update the master copy in the user's career folder when requested.

## 2. Workplan to high-value work impact

When the user shares a workplan, project list, or quarterly goals:
1. **Audit leverage:** sort each item into **High-leverage** (visible outcomes, cross-team scope, decisions a boss one level up or a hiring manager cares about), **Keep lean** (necessary maintenance — automate or time-box), or **Low-leverage busywork** (cut, delegate, or reframe).
2. **Reframe into next-level outcomes:** rewrite the top 3–5 workplan items from "tasks to do" into "business problems solved + measurable proof to collect".
3. **Capture resume-ready proof:** for each high-leverage item, list the 1–2 metrics or artifacts to record while doing the work (before/after latency, error drop, adoption, cost or hours saved, architecture decision doc) so it converts straight into a resume bullet or case study later.
4. **Give one move for this week:** name the single highest-value conversation, scope tweak, or deliverable to lock in first.

## 3. LinkedIn role scan and standout map

When scanning live roles against the user's resume:
1. **Pull live postings** for the target roles and geography. Verify links and note posted dates, employment type (flag contracts separately), and public recruiter info if listed.
2. **Extract recurring must-haves:** identify the skills, tools, and domain signals that repeat across postings.
3. **Build an auditable 5-tab Google Sheet** in the user's career folder:
   - `Ranked shortlist`: Rank, Job ID, Title, Company, Role family, Employment type, Location, Posted, Date checked, Job link, Verification, Fit% (Required criteria coverage only), Preferred%, Priority, Gap, Next action, Critical criteria rollup.
   - `Job details`: company background, salary (if stated), dates, source, public recruiter, responsibilities, required vs preferred criteria.
   - `Requirement evidence`: one row per requirement with weight, match score (`1.0` strong, `0.5` partial, `0.0` not demonstrated), resume evidence excerpt, gap type, and score contribution. Mark missing items `Not demonstrated` (never `Lacks`). Never count `[X%]` placeholders as evidence.
   - `Scoring guide`: method, weights, and status legend.
   - `LinkedIn ideas`: ranked post and topic ideas tied to target roles, industry themes, and skill gaps (weights: relevance 35, evidence/depth 30, feasibility 20, distinctiveness 15). Include a mix of thoughts, reflections, industry commentary, practical lessons, and optional proof-of-work — not restricted to demos or prototypes.
4. **Standout strategy:** end with the top 2–3 roles to prioritize, the exact skill gaps blocking stretch roles, and 1–2 concrete angles (positioning, topics, or optional projects) that make the user stand out from generic applicants.

## 4. Recruiter marketing and positioning

Build visible credibility and clear judgment without hollow buzzwords — posts do not need to be a proof-of-concept or project demo:
1. **Recruiter-search profile pass:** rewrite LinkedIn `Headline` (target role keywords + clear value proposition), `About` (3 short paragraphs: problem you solve, breadth across roles, what you're open to), and `Featured` (strongest posts, reflections, or optional case studies).
2. **Broad LinkedIn content mix:** suggest and draft short, sharp posts across any topic that signals strong thinking to recruiters and hiring managers:
   - **Thoughts and reflections:** lessons from career transitions, bridging business and engineering, stakeholder dynamics, or mistakes you wouldn't repeat.
   - **Industry and AI commentary:** your take on how AI is changing roles, data/engineering trends, or real news/articles in your space.
   - **Practical frameworks and trade-offs:** how you break down messy problems, decide what to build vs skip, or translate ambiguous needs into working delivery.
   - **Proof-of-work (optional):** sanitized case studies or builds when you have one worth sharing.
   - Keep every post grounded and specific (no generic motivational fluff), and never share confidential employer or government internals.
3. **Recruiter outreach drafts:** write short, specific messages tied to a real role or hiring need (3–4 sentences: hook, relevant angle, clear ask). Always draft for review; never send or post unless explicitly instructed for that exact message.
