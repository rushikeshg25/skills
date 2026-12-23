---
name: video-explanation
description: Make a short narrated explainer MP4 from a question, article, code example or diagram. Use for requests to produce an animated lesson, Reel or Short with Explainroo or a similar local renderer. Skip requests for prose, a standalone script, an interactive web page or editing an existing recording.
metadata:
  author: rushikesh
---

# Video Explanation

Show how one thing works. Deliver the rendered video and the project someone can edit to make the next version. Respect a request for a plan or script only. Creating a video leaves it local unless the user asks to publish it.

## Find a question worth watching

- Use the supplied material first. Pick one concrete input and a result the viewer can predict. Verify the mechanism, label invented data and save links and assumptions in `sources.md`. If a source is inaccessible, identify the gap before attributing claims to it.
- Follow the requested audience, length, language, frame and audio. A useful default is a 45–60 second portrait video for beginners with conversational narration. Use a wide canvas when the lesson needs room for a comparison. Leave out mascots, logos, channel names and branded footers by default.
- Open on the problem in the first five seconds. Put the object and question on frame one. Show the obvious approach, reveal the hidden step and test the result with the original input. End with a consequence or limit that changes what the viewer would do.
- For each scene, name the visible change and the word that triggers it. Keep the same object, number and color meaning across cuts. If every scene could be a static title card, redesign the explanation before rendering.

## Build the video

Use [the local rendering workflow](references/render.md) for Explainroo setup, precise cue syntax, commands and export checks. The [runnable index example](assets/index-lookup/) follows a single order from a table scan through an index lookup. See [worked briefs](references/examples.md) for other topics and formats.

1. Create a new project folder. Save the script, scene code, settings, sources, original assets and outputs together. Work on a copy of any supplied template. Replace topic-specific cues, labels, data, cover and citations together.
2. Write for the ear. Read numbers and abbreviations aloud, use short sentences and leave time for the reveal. Generate narration before locking the animation. Use the measured words to time movement and captions. For a silent request, use visible explanation and explicit scene durations.
3. Anchor the subject to the usable center. Balance comparisons around it and keep a clear caption band. Keep one focal action per beat. Show a route before moving a token along it. Hold the destination so the viewer can connect cause and effect. Cut on a shared shape or position, and use a transition only when it helps track a change.
4. Use a diagram for abstract relationships. When depth or occlusion matters, consider an original Blender cutaway. Render the 3D motion separately, composite it into the timed scene, and keep the editable scene and relative assets. Keep labels in screen space. Avoid adding a 3D dependency to a flat diagram.
5. Use a local voice or the user's authorized recording. Check the chosen renderer and voice before spending credits or sending source material to a provider. If Explainroo is unavailable, use a suitable local equivalent such as a frame-driven Canvas animation with FFmpeg. Preserve the requested format and narration. If a required capability is missing, report exactly what remains unfinished.

## Check and deliver

Review the actual encoded MP4. Inspect the hook, transitions, a moving intermediate state, the reveal and final frame at viewing size. Compare the diagram and captions with the script. Listen for cut words, mispronounced terms and audio drift. Fix observed problems and verify the replacement file.

Return the MP4, editable project, transcript, timed captions for speech, cover image, source notes and exact rebuild command. Report duration, dimensions, audio status and meaningful verification limits. A preview sheet alone does not establish that the exported movie plays.
