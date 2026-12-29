---
name: readme-generator
description: Create or substantially refresh a project's README from its source, including a verified quickstart, examples, a custom banner and navigation. Use for README generation or redesign. Skip isolated typo fixes, reviews, PR descriptions and standalone architecture tours.
---

# README Generator

Help a new reader decide whether the project fits, get one useful result and find the implementation behind it. Match the requested scope and the repository's style. Keep a draft-only request in chat.

## Establish the facts

- Identify the intended project, branch and README. In a monorepo, check whether the request covers the whole repository or one package. Check local instructions and pending changes.
- Read manifests, entry points, example code, tests and CI. Trace one real input through the public interface to its output. Use this same example for the quickstart, illustration and architecture explanation when practical.
- Confirm installation names, minimum versions, credentials, defaults and platform limits. Distinguish released packages from the current checkout. Omit unsupported badges, invented output, private values and unmeasured performance claims.
- Check what consumes the README. Preserve required anchors, generated regions, attribution, package metadata and release-note headings. Edit the source of a generated README and run its normal generator when applicable.

## Protect existing work

Keep the change to the requested README and supporting assets. Check the target paths and their parents before editing. Avoid symlinks, shared hard links and paths outside the project. Reuse the project's own banner path on later runs if it still belongs to the README. Preserve unrelated artwork and edits.

When a backup is requested and the README is a regular file, save the **current working file** before editing it. From its real containing directory, point `SKILL_DIR` at this installed skill and run the [backup helper](scripts/backup_readme.py) with Python 3.

```sh
python3 "$SKILL_DIR/scripts/backup_readme.py" README.md
```

The helper verifies a temporary copy before creating `README-v1.md`. It uses a hard link to publish the copy without overwriting an existing file, then removes the temporary name. This requires a filesystem that supports hard links. If the copy fails, resolve the error and verify the backup before editing. Pass the actual filename for other casing. Use `--backup NAME` for a different requested filename. For a first README, skip the backup.

If a backup differs, keep it intact. On a repeat refresh, an existing verified original satisfies a request to retain that original. If a fresh snapshot is required, use a free versioned name when permitted. Resolve a conflicting exact filename before replacing the README. Never update a backup to make a comparison pass. Link the retained copy in the new document when appropriate.

If a tracked root README links to a package guide, preserve the link by default. For a requested standalone root guide, verify the unchanged tracked link and its regular, tracked target inside the repository. The helper refuses links. For a requested backup, copy the verified target’s bytes to a new root file with exclusive creation and compare them. Replace only the root link with the prepared guide, never write through it, and verify the package file stayed unchanged.

Before staging, inspect new files including backups for local-only secrets and unrelated uncommitted work. Keep sensitive or unrelated content out of the patch. Check that Git filters have preserved exact backup bytes.

## Design the top of the page

For GitHub, use a centered, responsive SVG banner, a short row of linked badges and navigation to useful headings. Keep project name and purpose in the text as well. Use plain Markdown when the destination strips HTML or the user wants a text-only guide.

[Row Tally](assets/row-tally.svg) is an editable example for a fictional line counter. Its bars show the exact counts from the example below. Replace the drawing, wording, palette and paths with details from the actual project. Keep the SVG self-contained with a viewBox, accessible title and description, system fonts and high contrast. Avoid scripts, remote fonts and external images.

```html
<h1 align="center">
  <img src="docs/row-tally.svg" width="100%" alt="Row Tally, count repeated lines">
</h1>

<p align="center">
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/Python-3.11%2B-216c69" alt="Python 3.11 or newer"></a>
</p>

<p align="center">
  <a href="#quickstart"><strong>Quickstart</strong></a> ·
  <a href="#input-format">Input format</a> ·
  <a href="#development">Development</a>
</p>
```

Link badges to their evidence. For CI use the real workflow path and branch. Keep private repository identifiers out of third-party badge requests.

## Write the guide

- Lead with who uses the project, what they give it and what they get back. Use direct language and short headings. Avoid em dashes in new prose. Preserve historical files byte for byte.
- Provide the shortest reproducible path from prerequisites through installation to an observable result. Include the starting directory, a small input, expected output and cleanup for anything persistent. Prefer a local fixture over a paid service when the project supports one.
- For example, from Row Tally's project root, `printf 'a\nb\na\n' | python3 tally.py` should print `a 2` and `b 1` on separate lines. For a library, show the import and returned value. For a service, show startup, a request, the response and shutdown.
- Add the next useful workflow, configuration with scope and defaults, and a short explanation of how data moves between linked modules. Include development checks, important limits and fixes for common failures where supported. Link deeper guides and remove empty sections.

## Verify before delivery

Run safe commands in a disposable directory or isolated environment. Check both success and the documented output. Protect credentials and avoid live writes. Confirm the installed or built version matches the example. Distinguish local fixtures, mocks, live service tests and checks you could not run.

Render the SVG locally and inspect it at full and narrow widths. For example, replace the sample path and use a temporary preview directory.

```sh
preview=$(mktemp -d)
gdk-pixbuf-thumbnailer -s 1200 docs/row-tally.svg "$preview/wide.png"
gdk-pixbuf-thumbnailer -s 384 docs/row-tally.svg "$preview/narrow.png"
```

Use another trusted renderer if needed. Check cropping, contrast, fallback text and link placement. Verify both Markdown and HTML links, case-sensitive asset paths, heading fragments, badges and fenced examples in the intended renderer. Recheck any README-dependent scripts and inspect the diff for unrelated changes. Report the files, checks and gaps. Publish only when the user has authorized it.
