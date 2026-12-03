# Contract: Parts and the working page

**Feature**: `008-artifact-first` | **Spec**: [../spec.md](../spec.md)

The behaviour here is the contract. File names inside the plugin are the plan's to settle; names in the user's workspace are fixed here.

## 1. Parts in the plugin

- **Part**: one block variant (for example a waterfall chart), one shared piece (figures, labels, theme, source trace) or the styles of either.
- **Manifest**: for each block variant, the full ordered list of parts it needs. Order is fixed across the manifest, so the parts of a page are the union of its blocks' lists, in manifest order, each once.
- Blocks register themselves by variant. No part holds a table naming every variant, and no part replaces another's block.
- Each part carries its version with the plugin's. A page never mixes parts from two plugin versions.
- Two shells use the same parts: one file with everything inside (today's content policy unchanged), and several files that load only from their own folder.

## 2. Files in the idea's folder (local mode)

```
specs/NNN-<slug>/
  view/                     optional; made and rebuilt by vibebiz
    index.html              the page in one file, for opening from disk; written only where the page is not a hosted Artifact
    figures.json            every figure, once
    page.json               order of blocks, gaps, what comes next, what it was built from
    blocks/<block-id>.json  one block each
```

- **Optional and additive**: no existing file or required field changes. A workspace without `view/` is complete, and an older vibebiz ignores it.
- **Never a source.** Modules read facts from the idea's files only. `package` may take a block from `view/` only after checking it still matches its source fields.
- **Rebuildable** from the idea's files. A missing, unreadable or older page is rebuilt whole.
- `figures.json` uses the entry shape of `numbers[]`, and a block file the shape of a block in `exports/data.json`, with its `source_fields`, so the same renderer draws both.
- **Figure ids** are given once and neither reused nor renumbered. `package` keeps them; this replaces "in order of first use" in `core/package.md` §6. A rebuild takes the ids already used by the latest `exports/data.json` and the diagram briefs before giving new ones.
- `coverage.md` gets one optional map, `view`: `artifact` (the address or null), `state` (`on`, `stopped` by the user, `paused` because it was shared) and `updated`. Missing means no page yet.
- In **Drive mode** `view/` is not created. The page is built in scratch space and published; only the `view` map in `coverage.md` is kept in Drive.

## 3. One update

After the round's answers are written back (`core/ask-protocol.md` §7):

1. Compare what changed with each block's `source_fields`. Nothing changed: stop.
2. Write changed figures, then changed blocks, then `page.json`. A new number gets its figure record before any block mentions it.
3. Show it, by the first row of FR-018 that fits:
   - **Hosted, several files**: publish the changed data files; add parts only for a block kind the page did not have. First time: the shell, the parts and the data together.
   - **Hosted, one file only, or a local file**: join shell, parts and data with one throwaway command. Text from the idea is read from files and never placed on the command line. Every `<` inside the data is escaped as `core/package.md` §7 says. The template is not copied with a file-copy command.
   - **Neither**: the chat recap, at most five lines.
4. One attempt. On failure, one plain line with the next question, and the next update sends everything that differs from what is shown.

The update and the next question leave together where the host runs calls side by side; otherwise the update goes first, within FR-014's time.

**Before publishing over an address from `coverage.md`**: it must pass the stored-address rule (`core/drive-workspace.md`), and the host must report the page as this user's own and private. Someone else's page: make a new private one. Shared by the user: set `paused`, say so in one line, and send nothing until the user says to go on.

## 4. From the working page to the views

1. `package` re-reads every idea file, as today.
2. A block whose source fields still match is taken over as it is; any other is rewritten.
3. `exports/data.json` is assembled in today's shape. From there the packaging rules, checks, history and links are unchanged.
4. Board and tech are published as two pages with their own links. The working page stays where it is, and continues if the idea is worked on again.

## 5. Checks in the repository

| Check | Fails when |
|---|---|
| Parity | a page from parts renders differently from today's full template for any fixture, the sample or the example |
| Closure | a block variant rendered with only its listed parts throws an error or draws nothing |
| Drift | generated parts, manifest or templates differ from the source |
| Safety | a part uses `innerHTML` or `outerHTML`, or asks for anything outside its own folder |
| Figures | a block holds a typed figure value, or names an id that `figures.json` lacks |
| Boundary | making or updating the page touched `exports/`, `status` or `latest_export` |
