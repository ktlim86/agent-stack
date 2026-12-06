---
name: opportunity-scanner
description: Runs a 3-pass opportunity scan across notes, PDFs, recordings, Reddit, YouTube, TikTok, and Instagram—logging intent and metrics (Pass 1), synthesizing patterns with SCAMPER + Withered Technology (Pass 2), and scoring via a binary 0–4 VICE rubric (Pass 3).
---

# Opportunity Scanner

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Use this skill to discover, structure, and score opportunities across documents, notes, forums, and social media before passing survivors to `gap-checker`.

## When to Use
- Scanning notes, PDFs, recordings, Reddit threads, YouTube videos, TikTok, or Instagram for recurring problems, engagement triggers, or unmet needs.
- Running the discovery and filtering stage of `02-ideation` before checking existing competition (`gap-checker`).

## Source & Retrieval Rules
1. **Direct Inputs First**: Scan any pasted text, notes, PDFs, recordings/transcripts, web links, or copied social comments directly before running searches.
2. **YouTube**: When a video URL or topic is given and tools exist, inspect the transcript, title, and description to capture recurring problems, workarounds, and viewer questions.
3. **Reddit, TikTok & Instagram**: When searching social platforms and web search is available, use targeted queries (`site:reddit.com`, `site:tiktok.com`, `site:instagram.com`) to gather publicly indexed posts, captions, and engagement signals. If login walls block comment threads, note the limit explicitly and ask for pasted comments or screenshots—never fabricate social posts, comments, or metrics.
4. **Offline / No-Tool Fallback**: If no input is provided and no search/video tool is available, ask for source material or mark any hypothetical items strictly as `[GUESS]`.

---

## Pass 1: Unified Raw Signal Capture

Capture every raw item in one table without dismissing entertainment, memes, or hype prematurely. Log the underlying intention and any visible reach/impact metrics (`[MEASURED]`). For static notes or PDFs where social metrics do not apply, leave Metrics as `N/A`.

| S.No | Date Discovered | Type | Source Link | What Is the Intention? | Metrics (Views, Comments, Likes/Dislikes, Sentiment) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `1` | `YYYY-MM-DD` | `reddit` / `tiktok` / `instagram` / `youtube` / `pdf` / `notes` / `recording` | `<URL, file path, or note ref>` | `<venting / help-seeking / boredom-meme / hype-trend / workaround / research>` | `<views, comments, likes/dislikes, sentiment — tag [MEASURED]; N/A for notes/PDF>` |

---

## Pass 2: Pattern Synthesis & SCAMPER + Withered Technology

Group related Pass 1 items into recurring patterns, translate them into a solvable problem or engagement trigger, apply **SCAMPER + Lateral Thinking with Withered Technology**, and estimate Segment and TAM.

### Innovation Lens: SCAMPER + Withered Technology
Pick **1–2 SCAMPER moves** anchored in **mature, low-cost, proven ("withered") technology** rather than heavy or cutting-edge infrastructure:
- **S — Substitute**: Swap expensive AI/cloud complexity for battle-tested local rules, plain files, or standard OS primitives.
- **C — Combine**: Merge two familiar tools, habits, or data formats into one simple flow.
- **A — Adapt**: Borrow a proven workflow from another domain and apply it to a new segment or routine.
- **M — Modify**: Shrink steps, frequency, or effort (e.g., a 30-second check instead of a heavy form).
- **P — Put to Another Use**: Repurpose an existing artifact, log, or built-in capability for a new job.
- **E — Eliminate**: Cut accounts, manual entry, setup steps, or maintenance burden.
- **R — Reverse**: Flip the default sequence or who/what triggers the action.

### Pass 2 Table

| S.No | Created Date | Updated Date | What Pattern Did You Observe? (Problem & What It Solves) | Reference S.No | Innovation Link (SCAMPER) | Jobs to Be Done / Engagement Trigger | Identify the Segment (Best Effort) | Total Addressable Market (TAM) | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `P2-1` | `YYYY-MM-DD` | `YYYY-MM-DD` | `<recurring pattern; whether a solvable problem or boredom/hype driver exists>` | `1, 4` | `<SCAMPER move(s) + proven/simple tech link>` | `<JTBD: "When I [situation], I want [action], so I can [outcome]" or entertainment/hype trigger>` | `<e.g., young adults, working professionals, elderly, students + confidence>` | `<rough market/audience size + basis & [MEASURED / INFERRED / GUESS] tag>` | `ADVANCE TO PASS 3` / `HOLD` / `DROP` | `VICE Scoring` | `VICE Justification` |

---

## Pass 3: Binary VICE Scoring (`0–4` per Pillar, 25% per Check)

Score every candidate that passed Pass 2 using four binary Yes/No checks per pillar (`1` = Yes / +25%, `0` = No / +0%). Maximum score is `4` (`100%`) per pillar and `16` (`100%`) overall. Put the scoring in the above table format.

### Binary Check Rubric
1. **V — Value** *(Depth of gain for one user)*
   - `V1`: Saves noticeable time, money, or mental effort—or clearly relieves boredom/curiosity.
   - `V2`: Benefit is felt immediately on first use (no long setup before payoff).
   - `V3`: Removes an active frustration or costly mistake rather than a minor cosmetic perk.
   - `V4`: User would feel a real annoyance or loss if it disappeared tomorrow.
2. **I — Impact** *(Frequency & reach across the segment)*
   - `I1`: Trigger occurs frequently (daily or weekly, not once a year).
   - `I2`: Affects a broad, reachable segment rather than a tiny edge case.
   - `I3`: Addresses a primary bottleneck in the user's routine or workflow.
   - `I4`: Drives repeat engagement or natural word-of-mouth sharing.
3. **C — Confidence** *(Strength of Pass 1 & Pass 2 evidence)*
   - `C1`: Backed by at least one `[MEASURED]` signal in Pass 1 (not purely `[GUESS]`).
   - `C2`: Observed across **2 or more** independent items/sources in Pass 1.
   - `C3`: Users already rely on a clumsy workaround or actively ask for help.
   - `C4`: Engagement metrics or complaints show a consistent pattern rather than a one-off spike.
4. **E — Ease** *(Simplicity using SCAMPER + Withered Tech)*
   - `E1`: v1 uses mature, proven ("withered") tech with zero new infrastructure.
   - `E2`: Avoids external API approvals, scraping walls, or heavy compliance hurdles.
   - `E3`: A solo builder can ship a working v1 slice within a weekend to 2 weeks.
   - `E4`: Requires near-zero ongoing manual maintenance once shipped.

### Kill-Switch & Routing Rules
- **Automatic Drop**: Any candidate with **`V = 0`**, **`I = 0`**, or **`E = 0`**.
- **Test First**: Any candidate with high `V/I/E` but **`C <= 1`** (evidence is still mostly `[GUESS]`).
- **Pass to `gap-checker`**: Top-scoring candidates with **`C >= 2`** and **`Total >= 10/16` (62.5%+)**.

### Pass 3 Table

| Rank | Pass 2 Ref | Concept Summary | V (`0–4`) | I (`0–4`) | C (`0–4`) | E (`0–4`) | Total (`0–16` / `%`) | Failed Checks (`[GUESS]` / Risks) | Final Call |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `1` | `P2-1` | `<1-line SCAMPER + withered tech concept>` | `<0–4>` (`<%>`) | `<0–4>` (`<%>`) | `<0–4>` (`<%>`) | `<0–4>` (`<%>`) | `<0–16>/16` (`<%>`) | `<e.g., V4, C2>` | `PASS TO GAP-CHECKER` / `TEST FIRST` / `DROP` |

## Verification Gate
- Every Pass 2 row maps back to valid Pass 1 `S.No` entries via `Reference S.No`.
- Every Pass 3 score matches the exact count of passed binary checks (`0–4` per pillar), and all failed checks are listed explicitly as risks or `[GUESS]` items.
- Walled-garden limits (e.g., blocked TikTok/Instagram comment threads) are stated openly without fabricated data.