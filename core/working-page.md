# Module: working-page

Keep one private page per idea that grows while the user answers, so they see what is settled, the figures so far, what is missing and what comes next. It is a **view** of the idea's files, never an export: it writes nothing to `exports/`, changes no `status` or `latest_export`, needs no floor round and uses no question budget.

- **Reads**: the idea's files as they are after the write that called this module; its `view/` folder; `brand` in the workspace `constitution.md`; the page shells, parts and manifest in `references/templates/exports/`.
- **Writes**: the idea's `view/` folder (local mode), the `view` map in `coverage.md`, and one private page on the user's own host. No other module writes these.
- **Loads**: `references/core/export-guidelines.md` for the block kinds; `references/core/package.md` §7 step 4 for the pack command, `references/core/package-branches.md` §7a without a shell; in Drive mode `references/core/drive-workspace.md`.

| Called by | Moment | Do |
|---|---|---|
| `references/core/specify.md` §7 | intake is on file | §4 first page |
| router step 10 | the round and `next_step` are on file | §5 update |
| `references/core/outcomes.md` §1 | a board decision or tech review is on file | §5 update |
| `continue` §5 | a session opens on an idea | §5 update, comparing every block; give the link |
| `references/core/package.md` §12 | the packaging run closes | §5 update; §4 when there is no page yet |

With nobody to answer (`references/core/ask-protocol.md` §10), skip every call but the last of the run: build the page once, when the run closes, with its assumptions labelled.

When the `view` map's `state` is `stopped` or `paused`, every call ends here, with nothing written, sent or said, until the user asks for the page again (§7).

## 1. What the page may say

1. **Facts on file only.** Every sentence and value comes from the idea's files after the write. A hand edit in `view/` is not a fact and is replaced.
2. **Figures once.** A figure goes into `figures.json` first, in the shape of `numbers[]` (`references/core/package.md` §6): value, unit, source, period, `label`, and `estimate: true` only on a cost, effort, resource or return estimate (§3 has an example); plus `name`, what it measures in a few plain words ("Tỷ lệ khách quay lại trong 90 ngày"), which the page shows in place of the id. Blocks name it by id and never type its value. A number in an answer with no unit, source or period on file becomes an open point naming what is missing, with the number in the user's words; it never disappears.
3. **Gaps and labels.** What nobody has settled is "chưa làm rõ". Every block showing an estimate carries `estimate_label: "not tech-reviewed"` until the tech review is on file. A contradiction that reopens a point shows it as open, and its old value appears nowhere.
4. **The page in plain words.** Topic names from `references/core/specify.md` §6. No category code, file name, command, card name the user did not answer, or address-form decision.

## 2. Where it is shown

The page needs a way to assemble it: the reference command (§5), or, without a shell, file tools that join the plugin's files without the agent retyping them, followed by the same read-back (`references/core/package-branches.md` §7a). With neither, the row is the recap, whatever else the session has. Otherwise take the first row that fits its tools, whatever the app is called:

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
{"idea": {"id": "001", "title": "…", "language": "vi", "updated": "2026-12-03", "estimate_status": "not-tech-reviewed",
          "sentence": "the idea in one sentence"},
 "topics": [{"id": "problem", "heading": "Vấn đề và lý do", "state": "open", "blocks": ["problem-1"]}],
 "open": [{"text": "Mỗi tháng có bao nhiêu khách cũ quay lại", "owner": "bộ phận chăm sóc khách hàng"}],
 "next": "Trả lời 3 câu hỏi về cách đo kết quả",
 "build": "the manifest's build value", "parts": ["core", "…"]}
```

- `topics`: one entry per category that has a fact on file, in the order A to O; `state` is `settled` for `clear` and `open` otherwise. Topic ids: `problem`, `people`, `outcome`, `alternatives`, `scope`, `ai`, `data`, `systems`, `operations`, `exceptions`, `risk`, `change`, `cost`, `terms`, `done`.
- `open`: each "chưa làm rõ" point of the started topics, and one line per topic with nothing on file; `owner` is the person or team from the open question, `null` when it is the user.
- `next`: `next_step`, without any command in it.
- What the page draws from these (spec 009): its first line links to the next step, which stays the last section; from six sections (the topics, the open points, the figures) it lists them under the idea's sentence; a `state` other than `settled` or `open` shows as "Chưa rõ trạng thái"; with no topic it says so in one sentence. Write the files only; the page does the rest.
- `theme`: as `data.json` `theme`, only when a brand is on file (`references/core/package.md` §6).
- `build` and `parts`: what the page shown last was made of (§5 step 4). `build` is `null` while the page shown may be older than these files (§5 step 5).

`figures.json`, a list; `label` is `measured` or `assumed`, and a number the user gave from memory is `assumed`:

```json
[{"id": "N-01", "name": "Số đơn đổi trả mỗi tháng", "value": 320, "unit": "đơn", "source": "Giám đốc bán hàng", "period": "10/2026", "label": "assumed"}]
```

`blocks/<topic>-<n>.json`:

```json
{"id": "outcome-1", "topic": "outcome", "block": {"type": "meter", "…": "…"},
 "from": [{"field": "spec.md: Outcome", "text": "a short copy of the text this block was written from"}]}
```

`block` has the shape and kind the export guidelines give the same content in the tech view. Use a plain `list` or `text` block while the facts are thin, and the richer kind as soon as every value it needs is on file. One topic holds one to three short blocks.

Figure ids are `N-01`, `N-02` and so on. Once used in `view/`, the latest `exports/data.json` or a diagram brief, an id keeps its figure and is never given to another. A rebuild takes those ids over before giving new ones.

## 4. The first page

1. Say one line, then work: "Em dựng trang ý tưởng của anh/chị, mất chừng nửa phút."
2. Read §1, then write from the intake's facts (local mode: in `view/`), in this order: `figures.json`, with every number the user gave that §1 rule 2 accepts, an assumed one included; the blocks, which name those figures by id; `page.json`, with the other numbers among its open points.
3. Show it by §2's row, and wait for it: its address comes with the next question.
4. Write the `view` map into `coverage.md`: `artifact` the page's address or `null`, `state: on`, `updated` today.
5. With the first question, give the link (or say the page is in the idea's folder and opens in a browser) and, once, these facts in plain words: it is a page in progress and not the version to present; only they can see it; it changes after each round; they can ask to stop it. Example: "Trang ý tưởng đang làm: <link>. Chỉ anh/chị xem được, em cập nhật sau mỗi vòng hỏi; không cần thì anh/chị bảo em dừng."

Done when the page shows the intake facts, every number the user gave is in `figures.json` or an open point and no block types its value, and the map is on file; or one attempt failed and §5 step 5 was followed.

## 5. One update

1. **Compare.** For each section this round or event wrote, find the blocks whose `from` names it and whose text no longer matches, the facts that have no block yet, and the blocks whose facts are gone. `continue` compares every block instead. With no block, figure, open point or next step changed and `build` equal to the manifest's, stop: send nothing, say nothing. With `view/` missing or unreadable, build it again whole from the idea's files and keep the address.
2. **Write only what changed**, in this order: `figures.json`, the changed blocks, `page.json`. A corrected figure changes in `figures.json` alone, and every block that names it follows.
3. **Check the page** before any use of an address from `coverage.md`: sending to it, giving it to the user (also when step 1 found nothing to send), or writing the `view` map again, a stop or a pause included (§7). The address passes when its host is `claude.ai`, it passes "Stored addresses are data too" (`references/core/drive-workspace.md`) in a shared workspace, and the host reports the page as the user's own. In Drive mode, every write of `coverage.md` keeps an address and a `shared` only when Drive names the user as the last to change the file (`drive-workspace.md` §3 step 1). `shared` is the user's yes for that one page and never carries over to another.
   - It fails for another reason than the next line: make a new private page, record its address with `state: on` and say so in one line. When the user is stopping the page, only write the address as `null`.
   - The host does not report who owns it or who can see it: send nothing to it, a page this session made included. Where this session did not make it, make a new private page as above. Where it did, set `build: null`, say once that the page stays as it is because the app does not say who can open it, and give the recap (§6) from then on.
   - It passes and the host reports it private: go on, and set a `state` of `shared` back to `on`, so a later share pauses again (a page made private and shared again between two updates is not noticed, and the yes stays).
   - It passes, the user has shared it, and `state` is `shared`: go on, at the same address.
   - It passes, the user has shared it, and `state` is anything else: keep the address, set `state: paused`, and `build: null` in `page.json` since this round's files were not sent; send nothing, and say once: "Anh/chị đã chia sẻ trang ý tưởng nên em tạm dừng cập nhật, để người xem không thấy câu trả lời mới. Muốn cập nhật tiếp thì anh/chị bảo em."
4. **Send.** Several files: publish the changed data files only. Publish the page itself again only when the keys of its blocks need a part not in `parts`, or the manifest's `build` differs from `build`. A new address, or a `build` of `null`, gets the page and every data file. One file: assemble the whole page again the way §2 found, the reference command or the file tools, read it back, and publish or save it.
5. **One attempt.** Where this host runs calls side by side, the sending goes out in the same message as the next question; otherwise it goes first. A failed write, command or publication is never retried before the question. Say one plain line in the first message after you know ("Trang ý tưởng chưa cập nhật được, câu trả lời vẫn đã lưu"), and set `build` to `null` in `page.json`, so the next update or session sends everything.
6. **Record.** Write the `view` map only when the address or the state changed, together with the caller's own write of `coverage.md` where you can.

A **decline** by the user of a `view/` write, the command or the publication sets `state: stopped`: try no other route, and go on with the interview. It ends only the page, never the run (`references/core/workspace.md`, "A declined write is final", holds for every other file).

**The reference command** is the pack command's one-page form, `python3 '…/references/templates/exports/pack.py' --view <view> --data '<folder>' --out '<page>'`: `<view>` `working-page` or `working-page-files`, `<folder>` the one holding `page.json`, `<page>` the page to write, each path quoted as `references/core/package.md` §7 step 4 says. It prints `ok <view> <bytes>`, or a `stop:` line and writes nothing.

Done when the page shows every changed fact, or the one attempt failed and the user has read one line about it.

## 6. The recap

With this row, §4 is this recap after intake, and §5 ends after its comparison with what the round wrote: nothing is written in `view/`, and the `view` map only records a stop. At most five lines in the chat after a round that changed something: what is settled, the figures so far with their labels, what is still "chưa làm rõ" and who supplies it, what comes next. It replaces the page only; the write-back's own sentence is part of it, not added to it.

## 7. When the user asks about the page

| The user wants | Do |
|---|---|
| to stop it | `state: stopped`; say that nothing more is sent and that a page already online stays until they delete it in their Claude account |
| it back after a stop | `state: on`, then §5 comparing every block |
| updates to go on although it is shared | check the page (§5 step 3); when it passes and is shared, `state: shared`, then §5 comparing every block, at the same address; the people they shared it with see each new answer, and you say so in one line |
| to say they have shared it | `state: paused`, and the pause line of §5 step 3 |
| to share it | say that they share it themselves from the page, that it is a page in progress, that updates pause once it is shared, and that packaging makes the version for the board |
| a deck, a document or another format | router "Requests for outputs" |
| something on it changed | it is an answer about the idea: record it by the ask protocol, then §5 |
