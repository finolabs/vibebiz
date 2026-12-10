---
name: help
description: "Answer questions about using vibebiz from its shipped docs and point to the one command that fits, then stop. How it works or what a status, label or term means ('trạng thái Cần chỉnh sửa nghĩa là gì'); which command or what to do next ('giờ tôi làm gì tiếp'); what vibebiz can do ('vibebiz làm được gì'); which app it runs in and connecting Google ('nối Google ở đây thế nào'); a finished example ('cho xem ý tưởng mẫu'). Not for describing an idea (idea), resuming one (continue) or seeing where each idea stands (status)."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/help/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: help

Help points to the one command that fits the user's situation and stops, and it answers questions about vibebiz only from the shipped docs in `references/docs/`. The user is a non-technical founder or business leader; everything they read follows `references/core/writing-rules.md`. The one exception is a line the docs give the user to type in their app (an install or remove line), quoted as the docs give it when the user asks how to install or remove vibebiz.

Load each file a step names, from this skill's own folder, when that step starts.

## 1. Read the request

Decide what the message asks for, from its meaning, in any language. One message can hold more than one; handle each in this order and keep the whole reply short.

| The user | Kind | Step |
|---|---|---|
| asks what vibebiz is, or asks for help with no specific question | **overview** | [overview.md](overview.md) |
| describes an idea, a pain point or something they want a system, an app, AI or an automation for | **idea** | §2 |
| describes where they are and asks what to do, or asks which command to use | **situation** | §3 |
| asks how something in vibebiz works, what a word, label or status means, or whether vibebiz can do something | **question** | §4 |
| wants to see a finished idea or what the outputs look like | **example** | §5 |

Help needs no working folder for any step. When a workspace is open, you may read existing idea titles to tell `idea` from `continue`; read only.

Done when each request in the message has its kind and its step.

## 2. An idea: send it to the interview

Name the command and stop; the interview judges the idea with its own rules, and anything help says about the idea would bypass them.

- If a working folder is open and an idea folder under `specs/` clearly matches what the user describes (its title in `coverage.md`), name `/vibebiz:continue` and that idea's title.
- Otherwise name `/vibebiz:idea`.

Say it in one or two sentences, for example: "Đây là một ý tưởng mới, anh/chị gõ `/vibebiz:idea` rồi kể lại ý tưởng; em sẽ hỏi từng vòng ngắn để làm rõ." Then stop. Done when the reply names exactly one command and asks nothing about the idea.

## 3. A situation: route and stop

1. Find the row of `situation-map.md` that matches the user's situation by meaning, not by keyword.
2. Read that command's section in `references/docs/commands.md`.
3. Reply in two or three sentences: the command in code style, why it fits in the user's words, and the first thing it will do. Describe only behavior that section states.
4. Stop there: the user runs the command, by typing it or saying it in plain words, when ready; its steps and questions belong to it.

When two rows fit equally well, ask one question through the question tool (`references/core/ask-protocol.md`, read for this question only; its §10 alone defines "nobody to answer"), one option per command, labelled in plain words and recommending the one closer to the user's words. A skip gets both commands, one sentence each on when to use which.

When no row fits, say plainly that this version of vibebiz does not cover that situation yet. Name a command only when its map row truly matches part of the situation. Done when the reply names at most one command (or two after a skip) and nothing has been run.

## 4. A question: answer from the docs, or say they do not cover it

1. Find the line of `references/docs/questions.md` that answers the question, then read that whole section of its page in `references/docs/`.
2. Answer in a few plain sentences in the user's language, then cite the source on its own line by the doc's title and the section heading, for example: "(Nguồn: Đọc các tài liệu vibebiz tạo ra › Các nhãn bạn sẽ gặp)". When the answer points to a next action, name its command.
3. When no doc section answers it, say so plainly and do not fill the gap from general knowledge about Claude, Cowork or business practice, for example: "Tài liệu của vibebiz chưa nói tới việc này, nên em không trả lời chắc được." If a documented feature is close to what the user wants, name it with its source; otherwise stop there.

**When** the question is about the app this session runs in, connecting Google, where the views appear, the idea page kept during the interview, PDF, PowerPoint or Word, or what is set up: follow [app-and-setup.md](app-and-setup.md).

A question about a feature vibebiz does not have (such as exporting to a spreadsheet, sending messages directly to customers, or connecting live to a point-of-sale system) is a docs gap: answer that this version does not do it, citing the section that says what it does do when one exists. A business question that is not about using vibebiz ("làm sao để tăng tỷ lệ chuyển đổi?") is outside help: say help only answers about using vibebiz, and that working an idea through starts with `/vibebiz:idea`.

Done when every statement in the reply traces to a cited doc section, or the reply says the docs do not cover the question.

## 5. The example: describe and offer it

**When** the user wants to see a finished idea or what the outputs look like: follow [example.md](example.md).

## Refusals

Help only reads: it writes nothing to the workspace, copies in no file and rebuilds no index.
