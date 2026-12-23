---
name: video-explanation
description: Create a rendered explainer video with animated diagrams, math, charts or demonstrations, with or without narration. Use for video lessons, walkthroughs, Reels and Shorts from a question, article, code or data. Skip requests for prose, a script alone, an interactive web page or editing an existing recording.
metadata:
  author: rushikesh
---

# Video Explanation

Teach one idea through a sequence of visible changes. Deliver a playable video and editable source. If the user asks for a storyboard or script only, stop there. Keep the result local unless the user requests publication.

## Set the length and format

- Honor the user's duration, range or maximum, including requests longer than five minutes. For “exactly”, match the runtime to frame precision. For “about”, favor a natural ending near the target. For “under”, keep the whole export below the limit, including the end hold. Check the encoded duration against the actual request.
- When no length is given, let the material decide. For a full lesson, aim for 2–5 minutes. A simple idea or a requested Short can take less. End when the example answers the question.
- Match the audience, language, narration and aspect ratio. Use portrait for a Reel or Short and landscape for a wide comparison or derivation when the user leaves the choice open. Leave out mascots, logos, channel names and branded footers by default.

## Plan the explanation

1. Start with the supplied material. Pick one concrete input and a result the viewer can predict. Verify claims and calculations, label illustrative data and save sources and assumptions in `sources.md`.
2. Put the question and its subject on screen in the first few seconds. Show the obvious approach, reveal the hidden step and test the result with the original input. Close on a consequence or limit.
3. Sketch each scene's teaching point, visible change, spoken cue or silent label, transition and estimated time. For a longer lesson, group scenes into chapters with a question and payoff each. Carry the example forward across chapters.
4. Continue into production unless the user asked to review the plan first. See [worked examples](references/examples.md) for a short database lookup, a longer math lesson and other formats.

## Choose motion that teaches

Center the focal action in the usable frame. Balance comparisons, reserve space for captions and let the result settle before cutting. Use a shared position or shape to connect scenes. When two titles occupy the same space, cut or slide between them to avoid overlapping letters.

- **Math.** Introduce the objects before transforming them. Keep notation stable. Show what stays fixed and check one intermediate calculation as well as the answer.
- **Charts.** Preserve axes, units and series colors across comparisons. Signal any scale change. Distinguish observations from interpolated motion and leave gaps where measurements are missing.
- **Processes.** Establish the route, label branch conditions and then move the token. Show parallel work concurrently. Inspect a frame where both branches are active.
- **Physical mechanisms.** When depth or occlusion matters, consider an original Blender cutaway. Composite the rendered motion into the scene, keep labels in screen space and retain the editable model.

## Render and deliver

Use [the Explainroo workflow](references/render.md) for setup, speech cues and commands. The [runnable project](assets/index-lookup/) demonstrates a narrated index lookup. Read [production decisions](references/production.md) for other renderers, silent videos, narration, runtime adjustments and export checks.

Preview the hardest scene. Drive animation, captions and audio from one measured timeline. Render the full video and inspect the encoded file. Fix observed problems and verify the replacement. If a required capability is unavailable, preserve the work and report the specific blocker and missing outputs.

Link the video, editable project, transcript or silent scene descriptions, timed captions for speech, cover and source notes. Include the exact rebuild command and dependencies. Report actual duration, dimensions, audio status and which checks ran.
