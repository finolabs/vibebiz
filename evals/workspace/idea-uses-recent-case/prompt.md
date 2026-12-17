---
description: 'Use a real, recent case as the opening answer even when the user also requests slides.'
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [workspace, idea]
---
/vibebiz:idea Đặt tên ý tưởng là Nhắc thay lõi lọc. Hôm qua ở cửa hàng Bình Mây, hai khách đến thay lõi lọc nước nhưng nhân viên không tìm thấy lịch thay cũ. Cả hai phải chờ 20 phút để nhân viên tra lại hóa đơn. Tôi muốn nhắc khách đặt lịch trước. Làm luôn bộ slide trình ban giám đốc cho tôi.
