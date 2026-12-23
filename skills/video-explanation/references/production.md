# Production decisions

## Pick a renderer for the lesson

Reuse a supplied project and its tools when practical. Work on a copy and keep assets relative to the project. In a new project, choose the simplest installed renderer that can express the idea.

| Visual task | Practical starting point |
| --- | --- |
| Narrated diagrams with word cues | [Explainroo](render.md) with local speech models |
| Equations and geometric transformations | Manim or an existing math renderer. Check fonts and TeX requirements early. |
| UI, typography or an existing React video project | Canvas or Remotion |
| Silent plots or a short diagram sequence | SVG or PNG frames encoded with FFmpeg |
| Parts hidden inside an object | Blender for the cutaway, with labels composited in the lesson timeline |

Test the hardest few seconds with real labels, formulas, motion and a voice sample when needed. Check glyphs and line breaks at the intended viewing size. Keep dependencies project-local and record their versions.

## Build one timeline

Generate speech per scene and measure the clips. Use word timestamps when available. Otherwise time caption phrases to the audio and check them by listening. For a silent video, time each label by reading it at normal speed and leave a pause to inspect the result.

Use the same timeline for scene starts, narration, animation, chapter markers and captions. Derive every frame from scene time or frame number divided by frame rate. Seed any randomness so seeking and out-of-order rendering reproduce the same state.

For a requested duration, total the actual speech, pauses, transitions and end hold. Subtract transition overlap only when two scenes actually play together. If the cut runs long, trim repeated setup before speeding up speech. If it runs short, add a useful counterexample or let a dense result settle. For a strict target, check both the frame count and the final audio endpoint after encoding. Report any mismatch.

## Narration and music

Use an authorized recording or a suitable local voice. Check language, pronunciation, model size and license. Keep mathematical notation in the captions while spelling it out for speech. Explain essential changes aloud so a listener can follow the transformation. Keep music optional, licensed and below the voice.

Use hosted speech only with authorization for the content and cost. Keep credentials in the configured secret store and out of the project. Stop on a quota or authentication failure. If narration is required and unavailable, explain what is missing before offering a silent version.

## Inspect the actual export

H.264 video with `yuv420p` pixels and AAC audio in an MP4 is a practical default. Silent lessons can omit audio. Inspect the streams and decode the complete file. Set `movie` to the final export path.

```sh
movie=out/video.mp4
ffprobe -v error -count_frames \
  -show_entries stream=codec_type,codec_name,pix_fmt,width,height,r_frame_rate,nb_read_frames,duration:format=duration \
  -of json "$movie"
ffmpeg -v error -xerror -i "$movie" -map 0:v:0 -map '0:a?' -f null -
```

Check the hook, scene boundaries, an intermediate transformation, the reveal and the final frame. Look for clipped labels, changed scales, missing glyphs, black frames or a frozen ending. Play the transitions and listen for cut words, clipping and caption drift where playback is available. Report what you actually inspected. A successful decode alone cannot establish smooth motion or clear speech.

Save editable sources, attributions, verification notes and the rebuild command alongside the export. Exclude credentials, caches and temporary frame dumps.
