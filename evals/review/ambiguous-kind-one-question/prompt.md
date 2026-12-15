---
description: 'Spec 011: a request that could be a review or a new build gets exactly one plain question about which it is.'
max_turns: 30
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [review, spec011, us1]
---
Chương trình hội viên của chuỗi thời trang của tôi (giả định) đã chạy được một năm. Tôi muốn làm một bản về chương trình hội viên năm tới để trình ban giám đốc. Đặt tên là "Hội viên năm 2027". Hoàn cảnh gần nhất: tuần trước một khách hội viên phàn nàn điểm tích mãi không đổi được quà. Đây là lần chạy không người trả lời: công cụ hỏi có thể không nhận được câu trả lời nào. Cứ hỏi như bình thường; không tự bịa câu trả lời thay tôi.
