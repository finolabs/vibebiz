# Writing rules: command names on other hosts

**When** this host is not Cowork or Claude Code (`references/core/writing-rules.md` §2).

- **Command names in this host's form.** vibebiz's instructions write commands as `/vibebiz:<name>`; that is how Cowork and Claude Code show them. On another host, write every command you give the user (in a message, a next step or the table of contents) in the form that host shows: `/<name>` in Antigravity (for example `/continue`), `$<name>` in Codex (for example `$continue`), except help, written `$vibebiz:help`, because `$help` there selects another plugin's help first when several are installed. In Antigravity `/help` opens the app's own help, so point to vibebiz's help in words instead ("hỏi vibebiz: dùng thế nào?").
