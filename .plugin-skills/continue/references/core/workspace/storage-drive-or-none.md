# Workspace: storage in Google Drive, or none

**When** the session has no local working folder (workspace §1 step 1 found none):

2. **Drive mode.** Without a local folder, check whether the session has Google Drive tools or skills that search the user's Drive and create files in it (Cowork's or Claude's Drive connector, Codex's Google Drive tools, Antigravity's Google Drive skill; "Connecting Google on this host" below). When it does, continue at §1a.
3. **Neither.** Say so plainly and stop. Write nothing, ask nothing else, do not continue partway. Give the message for this session's host as written, in the user's language (Vietnamese by default), changing only the form of address that `references/core/writing-rules.md` sets. Add nothing before or after it: no summary of the idea, no preview of the questions to come. Each message names both ways forward.

   **Cowork and claude.ai chat.** This happens in claude.ai chat, and in a Cowork session started on the web or in the mobile app without Google Drive connected: those run on Anthropic's servers, cannot reach a folder on the user's computer, and the files such a session keeps are not a folder the user chose. The message names the desktop app rather than "Cowork", since the user may already be in Cowork:
   - Vietnamese: "Phiên này không mở được thư mục nào trên máy tính của anh/chị và chưa nối Google Drive, nên em chưa ghi gì. Anh/chị chọn một trong hai cách rồi gõ lại lệnh này nhé: nối Google Drive trong phần kết nối (Connectors) của Cowork, để ý tưởng được lưu trong một thư mục Drive anh/chị chọn; hoặc mở ứng dụng Claude trên máy tính, vào Cowork và chọn một thư mục làm việc."
   - English: "This session cannot open a folder on your computer and Google Drive is not connected, so nothing was saved. Choose one of two ways, then run this command again: connect Google Drive in Cowork's Connectors, so your ideas are kept in a Drive folder you choose; or open the Claude desktop app, go to Cowork and choose a working folder."

   **Claude Code, Codex, Antigravity.** No folder is open in this session. Put this host's Drive step from the table below in place of `<Drive step>`:
   - Vietnamese: "Phiên này chưa mở thư mục làm việc nào và chưa nối Google Drive, nên em chưa ghi gì. Anh/chị chọn một trong hai cách rồi gõ lại lệnh này nhé: mở một thư mục làm việc trong ứng dụng đang dùng; hoặc <Drive step>, để ý tưởng được lưu trong một thư mục Drive anh/chị chọn."
   - English: "No working folder is open in this session and Google Drive is not connected, so nothing was saved. Choose one of two ways, then run this command again: open a working folder in this app; or <Drive step>, so your ideas are kept in a Drive folder you choose."

   **Connecting Google on this host.** The single source for how a user turns on Google Drive, Slides or Docs; `references/core/package.md` uses the same steps, naming Slides or Docs in place of Drive.

   | Host | Drive step (Vietnamese) | Drive step (English) |
   | --- | --- | --- |
   | Claude Code | nối Google Drive trong phần kết nối (Connectors) của ứng dụng Claude | connect Google Drive in the Claude app's Connectors |
   | Codex | cài plugin Google Drive trong Codex rồi đăng nhập tài khoản Google | install the Google Drive plugin in Codex and sign in with your Google account |
   | Antigravity | cài plugin Google Drive chính thức của Antigravity rồi đăng nhập tài khoản Google | install Antigravity's official Google Drive plugin and sign in with your Google account |

## Drive mode

Read `references/core/drive-workspace.md` and follow it for the whole run; `package` also follows section 13 of `references/core/package.md`. It finds or creates the workspace in the user's Google Drive (asking which folder when it must), checks who can see that folder before the first write, and changes files only by replacement. Every rule below about layout, markers, numbering, slugs and the table-of-contents data still applies; wherever a section below reads, creates or changes a file, do it the way that module says, never with local file tools.

Done when the run continues in Drive mode by `references/core/drive-workspace.md`, or the host's message above was given and nothing was written.
