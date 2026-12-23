# Render with Explainroo

The included project uses [Explainroo](https://github.com/vincentsch/explainroo) 0.6.2, Node.js 20.11 or newer, Chrome or Chromium, FFmpeg and ffprobe. Use an existing compatible installation when available. The commands below assume a POSIX shell and `explainroo` on PATH.

If the CLI is missing, run these commands from a tools workspace outside the skill. Keep the same shell when changing directories.

```sh
npm install --prefix ./tools explainroo@0.6.2
export PATH="$PWD/tools/node_modules/.bin:$PATH"
explainroo doctor
```

If the doctor reports missing voice or timing models, `explainroo doctor --fetch` downloads them. Local English narration uses Kokoro. With the models already cached, set `EXPLAINROO_OFFLINE=1` for offline rendering.

## Run the example

Start in the directory containing this skill's `SKILL.md`. These commands create a unique temporary copy. For a deliverable, keep the project in a new, durable directory in the user’s workspace.

```sh
project=$(mktemp -d "${TMPDIR:-/tmp}/index-lookup.XXXXXX") && (
  set -eu
  printf 'Project saved in %s\n' "$project"
  cp -R assets/index-lookup/. "$project/"
  explainroo doctor "$project"
  explainroo voice "$project"
  explainroo check "$project"
  explainroo sheet "$project"
)
```

## Adapt a project

For a different subject, start in the output workspace with `explainroo init my-lesson --size 9:16 --theme clean` or copy the example. Use a fresh name. Inspect `explainroo docs scene-api` and `explainroo sizes` for the installed version.

- **Settings.** Set `size`, `fps`, `voice`, `captions`, `cover` and `watermark` in `video.json`. The example uses 1080 × 1920, 30 fps, bold captions and no watermark. For platform overlays use a matching preset such as `shorts` or `reels`. Recompose wide layouts and check the result after a size change.
- **Duration.** Run `explainroo voice "$project" --estimate` before generating speech. Without a fixed target, let the script set the runtime. For an exact three-minute request, draft close to the target and set `"targetSeconds": 180` in `video.json`. Explainroo 0.6.2 distributes spare time across holds. It can warn about an overrun without shortening the speech. Revise the script and verify the encoded length. Leave this setting out for an upper bound so a shorter lesson stays short.
- **Timing.** Each `## name` in `script.md` maps to a function named `name` in the default export of `scenes.js`. Put `[#go]` just before a spoken cue and reference it as `'#go'`. Use `{42|forty two}` to keep the numeral on screen. Rerun `voice` after narration changes and inspect `explainroo words "$project"` for the measured timing.
- **Motion.** Derive each frame from scene time. Use `s.p('#go', 0.6)` for eased movement over 0.6 seconds or `s.mark('end') - s.mark('go')` for the interval between two markers. Keep coordinates relative to `s.safe`. The renderer can sample frames out of order, so avoid timers and mutable counters.
- **Preview.** Inspect `out/sheet.jpg`. For a difficult transition, sample both sides with `explainroo sheet "$project" --times 3.7,3.9,4.1` using times from the current cut. Check every warning. A custom canvas can move between registered element entrances, so compare pacing hints with frames. Verify the highlighted data, caption band and contrast with the sound off.

## Export and verify

Use the same shell so `project` still points at the preview. For your own project, set `project` to its directory first.

```sh
(
  set -eu
  explainroo render "$project" --workers 3 --quality fast
  explainroo verify "$project"
  ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration \
    -of json "$project/out/video.mp4"
  explainroo sheet "$project/out/video.mp4"
)
```

The fast setting produces a full-size export without motion blur. Omit `--quality fast` for the default motion blur. Inspect the encoded frames and listen to the mix, especially where speech verification flags a word. Check `out/video.srt` against the speech and check `out/video.cover.jpg` at thumbnail size. Use an uncluttered, settled frame for the cover. A cue such as `"cover": "search@1.5"` refers to seconds within a named scene.

Record the actual commands and tool versions in the project. Keep render caches out of the handoff unless needed to reproduce a specific recording. If a check fails, diagnose that step before repeating the render.
