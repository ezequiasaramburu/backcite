# Roadmap

Where backcite is going, in order. There are no dates: what real users run into
comes first. The detailed specs are in [docs/backlog.md](docs/backlog.md).

**Using backcite on a real document?**
[Tell us what got in your way](https://github.com/ezequiasaramburu/backcite/issues).
It changes this list more than anything else.

## Next

**No silent failures**

- Catch a citation written without its `bd:` prefix. Today it counts as a plain
  link, and `bind` reports success.
- Say so when a draft is checked against a different reading session than before.
- Give `forget` a real preview, so nothing is withdrawn by accident.

**An easier first hour**

- Put the docs and the live demo online.
- Show how many pages a PDF has before a paid vision model reads it.
- Keep the web address of a page you saved by hand.

**Better for agents**

- JSON output for `search` and `locate`.
- Error codes an agent can act on without reading a sentence.

**When a source changes**

- Say clearly, everywhere, when cited text only moved and did not change.

## Later

- **Living documents:** re-check a finished document and see which claims cite
  something that changed, then and now.
- **More places to use it:** middleware for pipelines, and a viewer page that
  opens an artifact without uploading it.
- **Email as a source.**
- **Claude as a vision model** for PDFs, so sandboxed sessions can read scans.

## Not planned

- **Hosted documents.** The point of an artifact is that it needs no server.
- **Fact-checking.** Backcite shows where a claim came from. Whether it is true
  stays with the reader.
