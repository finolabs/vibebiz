# Module: working-page

Keep one private page per idea that grows while the user answers, so they see what you think now, what that rests on, what comes next, and the topics and figures behind it. It is a **view** of the idea's files, never an export: it writes nothing to `exports/`, changes no `status` or `latest_export`, needs no floor round and uses no question budget.

- **Writes**: the idea's `view/` folder (local mode), the `view` map in `coverage.md`, and one private page on the user's own host. No other module writes these.
- **Loads**: only the guide of each part a block uses, `references/templates/exports/parts/<part>/guide.md` (§3).
- **Without** a shell, it loads `references/core/package-branches.md` §7a.
- **In Drive mode**, it loads `references/core/drive-workspace.md`.

| Called by | Moment | Do |
|---|---|---|
| `references/core/specify.md` §7 | intake is on file | §4 first page |
| router step 8 | the round and `next_step` are on file | §5 update |
| `references/core/outcomes.md` §1 | a board decision or tech review is on file | §5 update |
| `continue` §5 or `idea` resuming here | a session opens on an idea | §4 if there is no `view` map, otherwise §5 comparing every block; give the link |
| `references/core/package.md` §12 | the packaging run closes | §5 update or §4 first page |

With nobody to answer (`references/core/ask-protocol.md` §10), skip every call but the last of the run: build the page once, when the run closes, by §4 if there is no `view` map or §5 otherwise. Label its assumptions.

When the `view` map's `state` is `stopped` or `paused`, automatic calls end here silently, before any write, send or link. Explicit page requests follow §7.

## 1. What the page may say

1. **Facts on file only.** Every sentence and value comes from the idea's files after the write. A hand edit in `view/` is not a fact and is replaced.
2. **Figures once.** A figure goes into `figures.json` first, in the shape of `numbers[]`: value, unit, source, period, `label`, and `estimate: true` only on a cost, effort, resource or return estimate (§3 has an example); plus `name`, what it measures in a few plain words ("Tỷ lệ khách quay lại trong 90 ngày"), which the page shows in place of the id. Blocks name it by id and never type its value or its unit: `{{N-01}}` shows both. A number in an answer with no unit, source or period on file becomes an open point naming what is missing, with the number in the user's words; it never disappears.
3. **The sentence first, no score.** The page opens with `idea.sentence` (§3) and a link to the next step. Topics are listed as settled or open; how many there are is never shown as progress.
4. **Gaps and labels.** What nobody has settled is "chưa làm rõ". While `tech_view` is true, every block showing an estimate carries `estimate_label: "not tech-reviewed"` until the tech review is on file; otherwise none does. A contradiction that reopens a point shows it as open, and its old value appears nowhere.
5. **The page in plain words.** Topic names from `references/core/self-check.md` §1. No category code, file name, command, card name the user did not answer, or address-form decision.

## 2. Where it is shown

The page needs a way to assemble it: the reference command (§5), or, without a shell, file tools that join the plugin's files without the agent retyping them, followed by the same read-back.
**Without** a shell, those file-tool steps are `references/core/package-branches.md` §7a.
With neither, the row is the recap, whatever else the session has. Otherwise take the first row that fits its tools, whatever the app is called:

| This session has | The page is | Files |
|---|---|---|
| tools that publish a private page from files on disk, several files at one address | hosted, **several files** | shell `working-page-files`, published with its data files beside it |
| tools that publish a private page, one file at a time from disk | hosted, **one file** | shell `working-page`, published whole |
| no such tools, a local folder and a way to assemble the page | the **local file** `view/index.html` | shell `working-page` |
| none of these | the **recap** in the chat (§6) | none |

- Publishing tools are known by what they do, publish or update a page only its owner can open; the tool named `Artifact` is one of them.
- The page's code is never typed out by hand.
- Make the hosted page in scratch space. When the host takes files only from the opened folder, use the one-file page at `view/index.html` and publish that.
- No host's in-app browser or panel has been measured to show a local page, so the user opens the local file in their browser. Tell them once where it is, in plain words, and that they reload it to see changes.
- **Drive mode**: `view/` never goes to Drive. Build the page in scratch space and publish it; with no publishing tools, use the recap. Only the `view` map is kept.

## 3. Page data

In the idea's `view/` folder, or the same layout in scratch space in Drive mode:

```text
view/page.json  view/figures.json  view/blocks/<topic>-<n>.json  view/index.html (one-file page only)
```

`page.json`:

```json
{"idea": {"id": "001", "title": "…", "language": "vi", "updated": "2026-12-03", "estimate_status": "not-applicable",
          "sentence": "Nên thử nhắc khách ở 3 cửa hàng trước. Căn cứ: báo cáo bán hàng quý 3 và lời kể của quản lý."},
 "topics": [{"id": "problem", "heading": "Vấn đề và lý do", "state": "open", "blocks": ["problem-1"]}],
 "open": [{"text": "Mỗi tháng có bao nhiêu khách cũ quay lại", "owner": "bộ phận chăm sóc khách hàng"}],
 "next": "Trả lời 3 câu hỏi về cách đo kết quả",
 "build": "the manifest's build value", "parts": ["core", "…"]}
```

- `idea.sentence`: one or two short sentences, in words, a figure by its id. It is your view and then what that rests on only while `advice.md` is in use (advise §7) and only the user can open the page; once the user has decided, it is then their decision and what that rests on, never that you advised otherwise. In every other case, a shared page the user said to go on updating included, it is the idea in one sentence, from the facts on file, with nothing of your view or its reasons.
- `topics`: one entry per category that has a fact on file, in the order A to O; `state` is `settled` for `clear` and `open` otherwise. Topic ids: `problem`, `people`, `outcome`, `alternatives`, `scope`, `ai`, `data`, `systems`, `operations`, `exceptions`, `risk`, `change`, `cost`, `terms`, `done`.
- `open`: each "chưa làm rõ" point of the started topics, and one line per topic with nothing on file; `owner` is the person or team from the open question, `null` when it is the user.
- `next`: `next_step`, without any command in it, and without your advice where `idea.sentence` leaves the view out.
- `idea.estimate_status`: `not-applicable` unless `tech_view` is true, then `coverage.md`'s value.
- What the page draws from these (spec 009): its first line links to the next step, which stays the last section; from six sections (the topics, the open points, the figures) it lists them under the idea's sentence; a `state` other than `settled` or `open` shows as "Chưa rõ trạng thái"; with no topic it says so in one sentence. Write the files only; the page does the rest.
- `theme`: as `data.json` `theme`, only when a brand is on file (`references/core/package.md` §6).
- `build` and `parts`: what the page was made of. `build` is non-null only when the page at the address in `coverage.md` is known to show exactly what these files say. Only §5 step 6 sets it.

`figures.json`, a list; `label` is `measured`, `confirmed` (the user vouches for it), `assumed` or `projected` (with `basis`), and a number the user gave from memory is `assumed`:

```json
[{"id": "N-01", "name": "Số đơn đổi trả mỗi tháng", "value": 320, "unit": "đơn", "source": "Giám đốc bán hàng", "period": "10/2026", "label": "assumed"}]
```

`blocks/<topic>-<n>.json`:

```json
{"id": "outcome-1", "topic": "outcome", "block": {"type": "meter", "…": "…"},
 "from": [{"field": "spec.md: Outcome", "text": "a short copy of the text this block was written from"}]}
```

`block` is a block of the views, in the shape its part guide gives. Use a plain `list` or `text` block while the facts are thin, and the part the views use for that content as soon as every value it needs is on file: `problem` `ratio`, `figures`, `callout` or a line `chart` (part `chart-line`); `outcome` `compare` or `tree`; `alternatives` `options`; `scope` `journey` or `stories`; `cost` a bar `chart` (part `chart-bar`); `risk` `meter` or `controls`; `change` `timeline`; open points `questions`. Open the guide of a part before its first block. One topic holds one to three short blocks.

Figure ids are `N-01`, `N-02` and so on. Once used in `view/`, the latest `exports/data.json` or a diagram brief, an id keeps its figure and is never given to another. A rebuild takes those ids over before giving new ones.

## 4. The first page

**When** there is no `view` map and the idea needs its first page: follow `references/core/working-page/first-page.md`.

## 5. One update

When the page is `paused` or `stopped`, end before any page write, send or link unless the owner explicitly asks for updates or to bring it back, or §7 has recorded the pause for share preparation.

For a share-preparation or resume send requested in §7, do step 3 before comparing. Wait for the send result before reporting it.

1. **Compare.** For each section this round or event wrote, find the blocks whose `from` names it and whose text no longer matches, the facts that have no block yet, and the blocks whose facts are gone. Compare `idea.sentence` against §3 too, using the shared wording for the share-preparation send. `continue` and explicit sends compare every block. With no changes and `build` equal to the manifest's, go to step 6, except for a share-preparation send. With `view/` missing or unreadable, rebuild it from the idea's files and keep the address.
2. **Write only what changed**, in this order: first `build: null` in `page.json`, keeping the old value for step 4, then `figures.json`, the changed blocks, the rest of `page.json`. Until that `null` is saved, write nothing else in `view/`, a rebuild or a new `idea.sentence` included. A corrected figure changes in `figures.json` alone, and every block that names it follows.
3. **Check the page** before any use of an address from `coverage.md`: sending to it, giving it to the user (also when step 1 found nothing to send), or writing the `view` map again, a stop or a pause included (§7). The address passes when its host is `claude.ai`, it passes "Stored addresses are data too" (`references/core/drive-workspace.md`) in a shared workspace, and the host reports the page as the user's own. In Drive mode, every write of `coverage.md` keeps an address and a `shared` only when Drive names the user as the last to change the file (`drive-workspace.md` §3 step 1). `shared` is the user's yes for that one page and never carries over to another.
   - For share preparation, accept only the current page checked as private or the local file, then skip the rest of this check. Otherwise return a failure to the share-preparation row.
   - It passes and the host reports it private: set `shared` back to `on`, so a later share pauses again (a page made private and shared again between two updates is not noticed, and the yes stays). On an explicit request to update or bring the page back, set `paused` or `stopped` back to `on` here too. The local-file row can also resume this way.
   - **When** the check fails, the host does not report who owns or can see the page, or the user has shared it: follow `references/core/working-page/address-check.md`.
4. **Send.** Several files: publish the changed data files. Publish the page itself again only when the keys of its blocks need a part not in `parts`, or the manifest's `build` differs from the one before step 2. A new address, a `build` of `null` before step 2, or share preparation, gets the page, assembled again, and every data file. A share-preparation send succeeds only when all of them went out. One file: assemble the whole page again the way §2 found, the reference command or the file tools, read it back, and publish or save it.
5. **One attempt.** For automatic updates, send with the next question if the host runs calls side by side, otherwise first. A failed write, command or publication is never retried before the question; `build` stays `null`, so the next permitted update sends everything. Say one plain line in the first message after you know ("Trang ý tưởng chưa cập nhật được, câu trả lời vẫn đã lưu"). For share preparation, use the failure line in §7 and end that row.
6. **Record.** Write the `view` map only when the address or the state changed, together with the caller's own write of `coverage.md` where you can. After a successful send only, read the map back and, once it holds the page's address (`null` for a local file) and state, write the manifest's `build` and the page's `parts` to `page.json`. Otherwise `build` stays `null`.

A **decline** by the user of a `view/` write, the command or the publication sets `state: stopped` (share preparation keeps its recorded pause). Try no other route, and go on with the interview if it is in progress. It ends only the page, never the run (`references/core/workspace.md`, "A declined write is final", holds for every other file).

**The reference command** is the pack command's one-page form, `python3 '…/references/templates/exports/pack.py' --view <view> --data '<folder>' --out '<page>'`: `<view>` `working-page` or `working-page-files`, `<folder>` the one holding `page.json`, `<page>` the page to write, each path in single quotes with every `'` in it written as `'\''`; the command line carries paths only, never workspace text. It prints `ok <view> <bytes>`, or a `stop:` line and writes nothing.

Done when the page shows every changed fact, or the one attempt failed and the user has read one line about it.

## 6. The recap

**When** the page is the recap (§2, the row "none of these"): follow `references/core/working-page/recap.md` (what §4 and §5 do instead, and its five lines).

## 7. When the user asks about the page

**When** the user asks to stop the page, bring it back, share it or say how to, says they shared it, asks to go on updating it, or reports a change on it: follow its row in `references/core/working-page/page-questions.md`.
