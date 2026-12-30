# Contract: Parts and the working page

**Feature**: `008-artifact-first` | **Spec**: [../spec.md](../spec.md)

The behaviour here is the contract. File names inside the plugin are the plan's to settle; names in the user's workspace are fixed here.

> **Since spec 013 (16/12/2026)**: unchanged for the working page. The board and tech views are no longer assembled from parts, so the parity check against the template built at a48ee14 no longer exists; the working page is checked by its own fixtures.

## 1. Parts in the plugin

- **Part**: one block variant (for example a waterfall chart), one shared piece (figures, labels, theme, source trace) or the styles of either.
- **Manifest**: for each block variant, the full ordered list of parts it needs. Order is fixed across the manifest, so the parts of a page are the union of its blocks' lists, in manifest order, each once.
- Blocks register themselves by variant. No part holds a table naming every variant, and no part replaces another's block.
- The manifest holds each part file's hash. A page never mixes parts from two plugin versions: when the hashes of its parts differ from the plugin's, the parts are sent again.
- Increment 1 fixes the parts, the manifest and the one-file page in [template-parts.md](template-parts.md); the several-file shell comes with increment 2.
- Two shells use the same parts: one file with everything inside (today's content policy unchanged), and several files that load only from their own folder.

## 2. Files in the idea's folder (local mode)

```
specs/NNN-<slug>/
  view/                     optional; made and rebuilt by vibebiz
    index.html              the page in one file, for opening from disk; written where the page is not a hosted Artifact, or where the host publishes only from the opened folder
    figures.json            every figure, once
    page.json               order of blocks, gaps, what comes next, what it was built from
    blocks/<block-id>.json  one block each
```

- **Optional and additive**: no existing file or required field changes. A workspace without `view/` is complete, and an older vibebiz ignores it.
- **Never a source.** Modules read facts from the idea's files only. `package` may take a block from `view/` only after checking it still matches its source fields.
- **Rebuildable** from the idea's files. A missing, unreadable or older page is rebuilt whole.
- `figures.json` uses the entry shape of `numbers[]` plus `name`, the plain words the page shows in place of the id. A block file wraps a block in the shape `exports/data.json` uses, so the same renderer draws both, together with page-only notes: the idea fields it came from and a short copy of the text it was written from. Today `data.json` names sources by slide and section, not by block, and only by heading or record id; the copy is what shows that a source changed. The notes are dropped when `data.json` is built, so its shape stays (FR-006).
- **Figure ids** are not reused or renumbered while `view/`, the latest export or a diagram brief holds them. `package` keeps them; this replaces "in order of first use" in `core/package.md` §6. A rebuild takes the ids already used by the latest `exports/data.json` and the diagram briefs before giving new ones.
- `coverage.md` gets one optional map, `view`: `artifact` (the address or null), `state` (`on`, `stopped` by the user, `paused` because it was shared or is held for sharing, `shared` when the user shared it and said to go on updating it) and `updated`. Missing means no page yet.
- **One owner**: a new core module for the working page is the only writer of `view/` and of the `view` map. It writes the map when the address or the state changes, not at every update, together with the round's own write of `coverage.md` where the timing allows, so a normal round needs no extra write and no extra rebuild of the table of contents.
- In **Drive mode** `view/` is not created. The page is built in scratch space and published; only the `view` map in `coverage.md` is kept in Drive. With no page data there to compare, `continue` rebuilds the page once when a session opens.

## 3. One update

After the round's answers are written back (`core/ask-protocol.md` §7) and the router has written `next_step` (the end of its loop, so the page never shows the previous round's next step), or after a change recorded outside a round (`core/outcomes.md`):

1. Find the blocks whose source text differs from their copy, the topics that now have facts but no block, and the blocks whose facts are gone. None of these, no change to gaps or the next step, and `build` equal to the manifest's: stop.
2. Write `build: null` in `page.json`, then changed figures, then changed blocks, then the rest of `page.json`. A new number gets its figure record before any block mentions it.
3. Show it, by the first row of FR-018 that fits:
   - **Hosted, several files**: publish the changed data files; add parts only for a block kind the page did not have. First time, and before the owner shares the page without vibebiz's view: the shell, the parts and every data file together. The page itself holds no data.
   - **Hosted, one file only, or a local file**: join shell, parts and data with one throwaway command or, without a shell, with file tools that join the plugin's files without the agent retyping them, followed by the same read-back; every later update uses the same way. Text from the idea is read from files and never placed on the command line. Every `<` inside the data is escaped as `core/package.md` §7 says. The template is not copied with a file-copy command.
   - **Neither**: the chat recap, at most five lines.
4. One attempt. On failure, one plain line in the first message sent after it is known (after the answer, when update and question left together), and the next update sends everything. `build` in `page.json` is non-null only when the page at the recorded address is known to show exactly what the local files say: it is written once, after a successful send and after the `view` map is verified to hold the page's address and state.
5. **A decline** of a `view/` write, the assembling command or the publication sets the page to `stopped`, is not tried by another route, and leaves the interview running. This is an exception to "A declined write is final" in `core/workspace.md`, for the page only; a declined write of the idea's files keeps that rule.

The first publication always finishes before the question, because its link comes with it. Later, the update and the next question leave together where the host runs calls side by side; otherwise the update goes first and the user waits for all of it, which is measured as the waiting time of FR-014.

**Before publishing over an address from `coverage.md`**: it must pass the stored-address rule (`core/drive-workspace.md`), and the host must report the page as this user's own, and private unless `state` is `shared`. Someone else's page: make a new private one. Shared by the user: keep the address, set `paused`, say so in one line, and send nothing until the user says to go on (`shared`), which then sends to that same shared page. `shared` holds for that one page: a new page, an address that fails the check, or the same page made private again sets it back to `on`. An update goes only to a page whose owner and sharing the host reports; the first publication is not an update. Not reported: send nothing to that address, a page made in this session included; a session that did not create the page makes a new private one, the session that did tells the user and goes on with the chat recap. The sharing is read at an update, so a page made private and shared again between two updates keeps `shared`.

## 4. From the working page to the views

1. `package` re-reads every idea file, as today.
2. A block whose source text still matches its copy, and whose own statements that source supports, is taken over as it is; any other is rewritten.
3. `exports/data.json` is assembled in today's shape. From there the packaging rules, checks, history and links are unchanged.
4. Board and tech are published as two pages with their own links. The working page stays where it is, and continues if the idea is worked on again.

## 5. Checks in the repository

| Check | Fails when |
|---|---|
| Parity | a page from parts renders differently from the full template built at a48ee14 (kept as the baseline, FR-003) for any fixture, the sample or the example |
| Closure | a block variant rendered with only its listed parts throws an error or draws nothing |
| Drift | generated parts, manifest or templates differ from the source |
| Safety | a part uses `innerHTML` or `outerHTML`, or asks for anything outside its own folder |
| Figures | a block holds a typed figure value, or names an id that `figures.json` lacks |
| Boundary | making or updating the page touched `exports/`, `status` or `latest_export` |
