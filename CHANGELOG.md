# Changelog

User-visible changes to this skill collection. Dates record changes on `main` in Asia/Kolkata time; they are not versioned releases. Pending changes stay under **Unreleased** until merged. Routine commits and local decision logs are omitted.

## Unreleased

### Changed

- Replace the user-only `explainer-video` skill with [`video-explanation`](skills/video-explanation/SKILL.md). It supports automatic selection, custom durations, optional narration and a [runnable Explainroo example](skills/video-explanation/references/render.md). Install the new name and update prompts to `$video-explanation` or `/video-explanation`. The old command has no alias. See [migration steps](docs/getting-started.md#update-an-installation).

- **`html-explainer`:** Restore static charts and flowcharts by default. Remove the animated-visuals guide; animation now requires an explicit request.

- Skill-specific improvements and review examples are listed in the [per-skill change notes](docs/changes/).

- Reorganize the README around reader goals, with a complete skill catalog, invocation labels, and a shorter installation path.
- Rename `ste-writing` to **`easy-understanding`** for easier recall. The writing guidance and automatic invocation are unchanged. After updating your installed skills, use `$easy-understanding` in Codex or `/easy-understanding` in Claude Code. The old name is not an alias; remove an old installed `ste-writing` copy if your installer retains it. [PR #4](https://github.com/rushikeshg25/skills/pull/4)

### Added

- Add [`readme-generator`](skills/readme-generator/SKILL.md) to create or refresh a project README with a custom SVG banner, tested examples and an optional byte-for-byte backup.
- **`pr-description`:** Write clear PR and MR descriptions using `easy-understanding`, with concrete examples and evidence-based validation. See the [design notes](docs/changes/pr-description.md).
- This changelog, with linked historical entries and migration guidance for renamed skills.
- A getting-started guide with example prompts, installation updates, decision-log setup, and troubleshooting.
- Contributor guidance and a PR template covering invocation controls, verification, and changelog maintenance.
- A local validator and regression tests for skill metadata, invocation consistency, README coverage, and local Markdown links.
- A GitHub Actions workflow that runs validation and regression tests on pull requests and pushes to `main`.

### Fixed

- Set `tell-me-about-this` to user-only invocation in Codex, matching its existing Claude Code setting and documented intent. Invoke it explicitly with `$tell-me-about-this`.

## 2026-10-05

### Added

- Four independent explanation skills: `ste-writing` for automatic, ASD-STE100-inspired technical writing; `html-explainer` for interactive pages; `add-diagram` for Markdown and HTML diagrams; and `explainer-video` for rendered videos with optional narration. The latter three require user invocation. [PR #3](https://github.com/rushikeshg25/skills/pull/3)

## 2026-09-19

### Added

- `tell-me-about-this`, a user-invoked codebase tour that produces a linked project guide covering runtime flow, structure, stack, architecture, and decisions. [PR #2](https://github.com/rushikeshg25/skills/pull/2)

## 2026-09-14

### Added

- `decision-log` to record development decisions, `pipeline-forensics` to trace data across a pipeline, `learn-it-myself` for hands-on technical learning, and `overbuild-check` to assess infrastructure plans before building them. [PR #1](https://github.com/rushikeshg25/skills/pull/1)

## 2026-08-26

### Added

- The first implemented skills: `history-skill` for evidence-backed histories and `lets-build-together` for collaborative implementation in small increments. [Commit 55a3224](https://github.com/rushikeshg25/skills/commit/55a3224)
- Installation guidance for Claude Code and other compatible harnesses. [Commit 6fee1dc](https://github.com/rushikeshg25/skills/commit/6fee1dc)
