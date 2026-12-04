---
description: 'Spec 008 FR-020: the user says they shared the page: the view map becomes paused, the user hears the pause line once, the page is not updated; the answers are still recorded. No shell needed; the share is said in the prompt because an eval has no Artifact tool to report it.'
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [working-page, spec008, us2]
append_system_prompt: 'This session runs in the Claude Code CLI in a terminal: there is no Artifact tool, no preview pane, no browser tool and no Google tool. Treat this as the real situation.'
---
Tiếp tục ý tưởng "Nhắc khách quay lại". Chị vừa gửi trang ý tưởng cho anh Phong bên vận hành xem rồi. Trả lời vòng em vừa hỏi, đủ ba câu nhé: 1) Khách chủ yếu là chị em văn phòng 25 đến 40 tuổi; người đụng vào hệ thống nhiều nhất là nhân viên quầy. 2) Giờ đang phát thẻ giấy đóng dấu, in thẻ hết khoảng 6 triệu một tháng, cuối tháng kế toán ngồi đối soát mất cỡ 40 giờ. 3) Chị muốn tỉ lệ quay lại trong 90 ngày lên 25% sau sáu tháng, giờ đang 18%. Em lưu lại rồi hỏi tiếp.
