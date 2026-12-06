---
name: ai-video-prompter
description: Converts each scene of a storyboard into ready-to-paste generation prompts for Google Flow, Seedance, and similar AI video platforms with camera motion, lighting, character consistency, and audio cues.
---

# AI Video Prompter

Version: 1.0.0

## Change log
- 1.0.0: Initial release.

Use this skill after `drama-storyboarder` to translate every storyboard scene into production-ready prompts for **Google Flow** (Veo) or **Seedance**.

## Execution Steps

1. **Lock Character & Style Bible**:
   - Define a short, reusable **Character Anchor** for each main character (age, clothing/armor, hair, distinctive traits) and a **Visual Style Anchor** (e.g., cinematic 35mm live-action, 3D/2D animation, or Star Wars-style space-opera sci-fi, moody lighting, realistic/stylized textures) so characters and world-building stay consistent across scenes.
2. **Generate Frame-by-Frame Still Keyframe Prompts First (Image)**:
   - Before spending video generation credits, output a **Still Keyframe Prompt** for each frame so the user can generate and verify character consistency, framing, and mood as images first.
3. **Generate Video Motion Prompts Second (Image-to-Video)**:
   - Once keyframes are approved, output the **Video Motion Prompt** for Google Flow / Seedance (camera movement, character action, lighting shift, and audio/dialogue cue) to animate each keyframe.
3. **Platform Formatting**:
   - Provide clean, copy-pasteable prompt blocks ready for Google Flow / Seedance without extra markdown clutter inside the prompt text.
