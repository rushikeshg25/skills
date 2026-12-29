# Skills

Reusable agent skills by Rushikesh for understanding code, building with feedback, investigating data problems, and explaining technical ideas.

Each skill handles a specific job. Install the ones you need, read their instructions, and adapt them to your workflow. You can use each skill independently.

[Choose a skill](#choose-a-skill) · [Install](#install) · [Getting started](docs/getting-started.md) · [Changelog](CHANGELOG.md)

## Start here

| What you want to do | Start with |
| --- | --- |
| Understand an unfamiliar repository | [`tell-me-about-this`](skills/tell-me-about-this/SKILL.md) |
| Shape and build an idea with the agent | [`lets-build-together`](skills/lets-build-together/SKILL.md) |
| Learn by writing the core logic yourself | [`learn-it-myself`](skills/learn-it-myself/SKILL.md) |
| Find where data went missing or stale | [`pipeline-forensics`](skills/pipeline-forensics/SKILL.md) |
| Make a technical explanation easier to read | [`easy-understanding`](skills/easy-understanding/SKILL.md) |

## Install

Choose skills and let the installer detect your agent:

```bash
npx skills@latest add rushikeshg25/skills
```

Or install one skill for a specific agent:

```bash
npx skills@latest add rushikeshg25/skills --agent codex --skill easy-understanding
```

Replace `codex` with `claude-code` for Claude Code. Add `-g` for a user-wide installation instead of a project installation. The installer requires Node.js and npm; the skills themselves do not require a Node.js runtime unless their task needs one.

See [Getting started](docs/getting-started.md) for full-collection installs, example prompts, updates, and troubleshooting.

## Choose a skill

**Model-invoked** means the agent may select the skill when the request fits. You can also invoke it explicitly. **User-invoked** means you choose when it runs.

### Understand and build

| Skill | Use it to | Invocation |
| --- | --- | --- |
| [`tell-me-about-this`](skills/tell-me-about-this/SKILL.md) | Produce a linked codebase guide covering runtime flow, architecture, files, and decisions. | User |
| [`linux-network-trace`](skills/linux-network-trace/SKILL.md) | Trace DNS, routing, TCP, TLS, and proxy failures from Linux or containers. | Model or user |
| [`lets-build-together`](skills/lets-build-together/SKILL.md) | Turn an idea into verified increments while staying involved in decisions. | Model or user |
| [`safe-schema-change`](skills/safe-schema-change/SKILL.md) | Plan compatible database migrations, bounded backfills, and recovery. | Model or user |
| [`learn-it-myself`](skills/learn-it-myself/SKILL.md) | Learn a concept by implementing the core logic yourself, with tutoring and checks. | Model or user |
| [`overbuild-check`](skills/overbuild-check/SKILL.md) | Assess an infrastructure plan's need, cost, success measure, and stopping criteria. | Model or user |
| [`pipeline-forensics`](skills/pipeline-forensics/SKILL.md) | Trace one record across a data pipeline to locate the first incorrect hop. | Model or user |
| [`postgres-query-plan`](skills/postgres-query-plan/SKILL.md) | Diagnose slow PostgreSQL queries with plan and workload evidence. | Model or user |

### Explain and visualize

| Skill | Output | Invocation |
| --- | --- | --- |
| [`easy-understanding`](skills/easy-understanding/SKILL.md) | Clear technical prose inspired by ASD-STE100, with meaning and qualifications preserved. | Model or user |
| [`readme-generator`](skills/readme-generator/SKILL.md) | A project README with a custom banner, verified quickstart, examples and optional backup. | Model or user |
| [`pr-description`](skills/pr-description/SKILL.md) | Plain-language PR and MR descriptions explaining the change, purpose, and a useful example. | Model or user |
| [`html-explainer`](skills/html-explainer/SKILL.md) | An HTML page with visuals and interactions that explain a topic. | User |
| [`add-diagram`](skills/add-diagram/SKILL.md) | A diagram integrated into an existing Markdown or HTML document. | User |
| [`video-explanation`](skills/video-explanation/SKILL.md) | An animated lesson or Short at your requested length, with editable source, optional narration and timed captions for speech. | Model or user |

Try the [runnable Explainroo project](skills/video-explanation/references/render.md) or browse [example lessons](skills/video-explanation/references/examples.md). Specify a duration or let the agent plan around the topic. A typical full lesson takes 2–5 minutes.

Choose prose for a direct explanation, a diagram for relationships, HTML for exploration, and video for a paced visual lesson. The writing skill uses a practical simplified style; it does not certify ASD-STE100 compliance.

### Keep a useful record

| Skill | Output | Invocation |
| --- | --- | --- |
| [`decision-log`](skills/decision-log/SKILL.md) | A local, append-only log of decisions, alternatives, and blockers during development. | Model or user |
| [`history-skill`](skills/history-skill/SKILL.md) | An evidence-backed history reconstructed from source material. | Model or user |

## Invocation

In **Codex**, use `$skill-name`. In **Claude Code**, use `/skill-name`:

```text
Use $html-explainer to explain compound interest with an adjustable interest rate.
```

```text
/add-diagram Add the retry sequence to docs/design.md.
```

Automatic selection depends on the agent and the request; it does not guarantee that a skill runs on every turn. To make `decision-log` a standing practice, follow its [setup instructions](docs/getting-started.md#make-decision-logging-a-standing-practice).

## Compatibility and requirements

Skills use the portable `SKILL.md` layout. Codex reads additional interface and invocation settings from `agents/openai.yaml`; Claude Code uses frontmatter settings in `SKILL.md`. Other harnesses may interpret invocation controls differently.

The repository provides instructions, templates, and a decision-log helper. It does not bundle browser renderers, video encoders, or speech engines. HTML and diagram verification need a compatible preview tool. Video production needs a renderer and encoder; narration also needs local speech tools or an authorized provider.

## Project

- [Changelog](CHANGELOG.md): additions, behavior changes, and rename migration notes.
- [Contributing](CONTRIBUTING.md): skill conventions, validation, and changelog maintenance.
- [Automated checks](.github/workflows/validate.yml): validate all skills and documentation links on pull requests.
- [Skill source](skills/): one folder per skill, with supporting files only where needed.
- [MIT license](LICENSE): use and adapt the collection under its terms.

The task-focused catalog and explicit invocation labels take inspiration from [Matt Pocock's skills collection](https://github.com/mattpocock/skills).
