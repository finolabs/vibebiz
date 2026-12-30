# Workspace module

This module chooses storage, finds the root, creates or repairs the workspace, names idea folders and rebuilds the table of contents after every write. Names are fixed and English except the idea slug.

**Writes**: workspace scaffold, idea folders, `index.html`.
**Fills**: layout and table of contents only; never a coverage category.

Messages to the user follow `references/core/writing-rules.md`, including how to address them; the Vietnamese examples below use its default form.

**A declined write is final.** When the host asks the user whether a command that writes files, or a file write, may run and the user declines (or you cannot tell whether the user or the host refused), write none of the files it would have written, by any other tool or step, in this run; that includes the section 7 restore.
**When** the user declines, or the host refuses or blocks, a write, a command or a publication: follow `references/core/workspace/declined-write.md` (the working page's own case, the stop message, and a host block that is not a decline).

## 1. Choose where the workspace lives

Pick storage once before workspace setup, in this order. A session never uses both modes.

When the request names a saved idea to resume or work on, find storage read-only until the picker selects the idea or the user chooses to start a new one. In Drive mode, defer folder creation and recording any sharing consent until then.

1. **Local mode.** Look for the folder the user opened: the folder chosen for a Cowork session, or the project or workspace folder a Claude Code, Codex or Antigravity session runs in; a user-chosen folder you can read and write with your file tools. A scratch or temporary location the platform gave you is not a working folder. When there is one, use it and continue at §2. Write nothing to Google Drive for the rest of the run: on the desktop the local folder wins and the two workspaces are never synced.
   **Where** the run looks facts up in documents (`references/core/router.md` "Facts before questions"), reading them is allowed, read only; only `package` writes to Drive in local mode, and only the Slides or Docs the user asked for.
2. **When** there is no local folder: follow `references/core/workspace/storage-drive-or-none.md` (Drive mode when the session has Google Drive tools or skills, otherwise the stop message for this host, with nothing written).
4. The skills that work without a workspace (`help` answering a documentation question) skip this section and write nothing.

Why: an entry skill that runs without a place to save would lose every answer when the session ends; the user would not know why.

## 1a. Drive mode

**When** the run is in Drive mode: follow `references/core/workspace/storage-drive-or-none.md` "Drive mode" for the whole run.

## 2. Locate the workspace root and the plugin's templates

**Workspace root**: check the opened folder first, then its `vibebiz/` subfolder for an existing workspace. Everything below is relative to the root. **Boundary**: never read or write outside it or through a link below the opened folder; on one, or on `vibebiz_ws.py` exit 3, say it points outside the workspace and write nothing at all. For a subfolder workspace, a source document the user names in the opened folder may be read by the router's document rules.

**Templates**: the build copies the plugin's templates into your own skill folder, at `references/templates/` (beside `references/core/`). Read them from there: `references/templates/workspace/` and `references/templates/idea/`. To read a file under `references/` (a module, a card, a template), use the file-reading tool, not a shell command: some hosts warn the user that a shell command in the plugin folder may change the host's own settings (UAT on claude.ai, 13/11/2026). A command that makes or renders a file from a template, as this module and `package.md` describe, is the only shell use there. When this document or another module says `templates/...`, it means that folder. Make a file from a template by reading the template and writing the new file (with a shell, one command that reads it and writes the copy; a command never carries workspace text such as a title on its command line, so pass such text through a scratch file written with the file tool); never use a file-copy command such as `cp` on it, which some hosts refuse because the plugin folder is protected. This applies in local mode; in Drive mode files are created through the connector (`drive-workspace.md` §3). When the host itself blocks such a command, read and write instead; a user's decline is final (top of this module).

If you cannot read `references/templates/workspace/index.html`, stop the scaffold. Tell the user in plain words that the plugin looks incomplete and ask them to reinstall it. Write no workspace file: do not recreate a template from memory, because fixed templates keep every workspace identical and checkable. Work that needs no new file (reading an idea, answering `status` from existing files) may continue.

## 3. Folder state

Ignore hidden files and operating-system litter (`.DS_Store`, `Thumbs.db`). A file counts as vibebiz's own only when it matches its marker:

| Piece | Marker |
|---|---|
| `index.html` | contains the `<script type="application/json" id="vibebiz-data">` block |
| `constitution.md` | frontmatter with `status` of `set` or `deferred` |
| `specs/` | holds a folder named `NNN-<slug>`, or is empty beside a matching `index.html` or `constitution.md` |

A file with a required name that does not match its marker is the user's own file. Never overwrite it, never rebuild it.

| State | Test | Action |
|---|---|---|
| Empty | no files left after ignoring litter | scaffold (section 4), then intake |
| Complete | `index.html`, `constitution.md` and `specs/` all present and matching their markers | no scaffold; intake |
| Partial | at least one vibebiz piece present, at least one missing | restore only what is missing and list it (section 5); intake |
| Unrelated files | files exist, none is a vibebiz piece | follow the rule below |

Unrelated files may sit beside a workspace. If the user's file takes a required name, treat the folder as Unrelated.

**When** the local folder state is Unrelated files: follow `references/core/workspace/unrelated-files.md` before any write. Drive follows §1a.

## 4. Scaffold

**When** section 3 finds the folder empty, or an idea folder is created: follow `references/core/workspace/scaffold.md`.

## 5. Repair a partial workspace

**When** section 3 finds a partial workspace: follow `references/core/workspace/repair.md`.

## 6. Number and name an idea folder

**When** a new idea folder is created: follow `references/core/workspace/new-idea-folder.md`.

## 7. Rebuild the table of contents after every write

Run this as the last step of any action that wrote or changed a workspace file, including the scaffold, a round write-back, a status change and a package. It also runs when the user deleted `index.html` and you restored it.

An idea exists only as a folder in `specs/`. The index is a derived list.

With a shell, run `python3 -I <this skill's folder>/references/templates/workspace/vibebiz_ws.py toc <opened folder>` and read its one-line summary. Tell the user about `unreadable` ideas whose coverage needs repair, without command, path or field names.

**When** there is no shell, or the command exits non-zero other than 3: follow `references/core/workspace/table-of-contents.md`, which is also the rule the command implements.

Done when the rebuild passed or the user knows why the index could not be updated.

## Contract boundaries

- File and folder names are fixed English names from the workspace contract; only `<slug>` varies.
- No file is written outside the workspace root, except the Google files `package` creates in the user's Drive at the user's request, and the private pages published on the user's own host.
- Nothing is made public or shared.
