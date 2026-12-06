---
name: media-law-checker
description: Generic media regulation and legal compliance checker that looks up the target country's local media, AI-disclosure, copyright, and defamation laws and validates a drama script or storyboard against them.
---

# Media Law Checker

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Use this skill after `drama-storyboarder` (and before `ai-video-prompter`) to ensure the script, characters, and visual concepts comply with the target country's local media regulations.

## Execution Steps

1. **Confirm Target Jurisdiction**:
   - Identify the country/region where the video will be published or produced (if not specified by the user, ask or default to the user's stated jurisdiction).
2. **Look Up Local Media & Content Regulations**:
   - Search authoritative government/regulator sources for the target country's rules on:
     - **AI-Generated Content Disclosure** (e.g., mandatory synthetic media / deepfake labeling).
     - **Defamation, Privacy & Likeness** (real people, public figures, impersonation).
     - **Copyright & IP** (parody/fair use boundaries, trademarked characters/franchises like Star Wars).
     - **Content Restrictions** (hate speech, violence, minors, misinformation, political/religious sensitivity).
3. **Validate Script & Storyboard**:
   - Check every frame, dialogue line, and visual element against those rules.
   - Output a **Compliance Verdict** (`PASS`, `PASS WITH EDITS`, or `HIGH RISK`) with specific flagged lines/frames and safe rewrite suggestions.
