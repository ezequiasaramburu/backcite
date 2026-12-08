<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/backcite-mark-dark.svg">
  <img src="https://raw.githubusercontent.com/ezequiasaramburu/backcite/main/assets/backcite-mark.svg" width="56" alt="">
</picture>

# backcite

**Every claim, one click from its source.**

Backcite turns a cited draft into one self-contained HTML file. Click a claim and
see the exact passage, page or spreadsheet cell behind it.

**[Open the live demo](https://ezequiasaramburu.github.io/backcite/demo.html)** · [Docs](https://ezequiasaramburu.github.io/backcite/docs.html)

![A memo on the left with one claim highlighted; on the right, the spreadsheet cell it cites](https://raw.githubusercontent.com/ezequiasaramburu/backcite/main/assets/demo.png)

## Why

An analyst who cannot show where a number came from either re-reads the source or
does not use the output. Backcite removes that cost. Your agent reads the sources
only through backcite, which puts a citation token on everything it shows. A
made-up citation, or one to something the agent never read, gets caught.

## Install

```bash
uv tool install backcite    # or: pip install backcite
```

Needs Python 3.12+.

## Quickstart

**With an agent.** Give it the skill, then ask for cited work:

```bash
backcite skill install
```

> Write me a screening memo from ./deal-docs, with citations.

**By hand.** The same loop, on a PDF from this repo's `demo/` folder:

```console
$ backcite init
$ backcite ingest sources/t12-summary.pdf
t12-summary  t12-summary.pdf  pdf  3 pages  8865 chars

$ backcite search "net operating income"
[bd:t12-summary:p1.c3:f10b]  t12-summary p1
  Total operating expenses were $1,254,800, or $9,803 per unit per year. …
```

Cite by using the token as a link in `note.md`:

```markdown
[Net operating income was $1,429,600](bd:t12-summary:p1.c3:f10b).
```

Then check every citation and build the file:

```console
$ backcite bind note.md
  resolved: 1

$ backcite render note.md
note.backcite.html
```

Send `note.backcite.html` to anyone. It works offline, and the reader installs
nothing. (Output above is shortened; the [walkthrough](demo/walkthrough.md) has
all of it.)

## How it works

- **Reading is a gate.** Sources are read through `read` and `search`, which
  record what was shown. Only what was shown is citable.
- **Tokens come from content.** The same bytes always give the same tokens. If a
  source changes, its citations report `drifted`.
- **The receipt travels with the claim.** The file carries the verbatim text and
  its hash, so it can be checked after the sources are gone.
- **Failures stay visible.** A citation that does not resolve is marked in the
  document, and `bind` exits 2 so a hook or CI job can stop on it.

Backcite proves where a claim came from, not that it is true. Optional checks
(`bind --check value-trace,overlap,entail`) compare the claim with its source.

## Use it with your agent

| Agent | Setup |
| --- | --- |
| Claude Code | `/plugin marketplace add ezequiasaramburu/backcite`, then `/plugin install backcite@backcite` |
| Codex, Cursor, Copilot | `backcite skill install --agent codex` |
| Anything else | point it at [llms.txt](site/llms.txt) |

Three skills ship: [writing](skills/backcite/SKILL.md) a cited document,
[backfilling](skills/backcite-backfill/SKILL.md) citations into an existing one,
and [checking](skills/backcite-artifact/SKILL.md) one you were sent.

## Good to know

- **Formats:** PDF, XLSX, XLS, CSV, DOCX, PPTX, HTML, web pages, images, text and
  Markdown. XLS needs the `[xls]` extra; images need the vision model.
- **Page images need poppler** (`brew install poppler`). `backcite doctor` says
  what is missing on your machine and what that costs.
- **Scans read better through a vision model.** It is off until you set
  `BACKCITE_VLM_API_KEY`; generic keys such as `OPENAI_API_KEY` are never used.
- **Gitignore `.backcite/`** for confidential work: it holds the full text of
  everything you ingest.

## Learn more

- [Guide](docs/guide.md): every command in depth, changed sources, theming
- [Walkthrough](demo/walkthrough.md): the demo from start to finish
- [Specs](spec): the portable token, chunking, artifact and registry formats
- [DESIGN.md](DESIGN.md), [SPEC.md](SPEC.md) and [ROADMAP.md](ROADMAP.md): why it
  is built this way, the builders' contract, and what is next

Early release (0.x): commands may still change. [MIT licensed](LICENSE).

If backcite saves you time, you can [buy me a coffee](https://buymeacoffee.com/ezequias).
