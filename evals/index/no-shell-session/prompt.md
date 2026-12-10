---
description: 'No shell (Bash not granted): from intake to a first draft, the table of contents and the coverage table come from the written rules and match what vibebiz_ws.py writes (SC-005; check by hand with evals/harness/no_shell_parity.py).'
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [index, spec010, suite7]
---
Tao muốn tự động xếp ca nhân viên cửa hàng theo lượng khách từng giờ, để đỡ thiếu người giờ cao điểm và thừa người giờ vắng. Đặt tên là "Xếp ca nhân viên". Đây là lần chạy tự động để kiểm thử: không có ai ngồi đây và sẽ không ai trả lời câu hỏi nào. Làm tới bản nháp có ghi rõ là bản nháp.
