---
description: 'FR-009, FR-004, edge case "Facts on file contradict each other": two files on the same month disagree, so both are shown and the advice says which one it rests on.'
max_turns: 30
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [advice, advice-rest, spec014, suite11]
---
Tiếp tục ý tưởng "Giảm đổi trả áo khoác". Hai báo cáo tháng 11 tôi để trong thư mục này: bao-cao-cua-hang.md và so-kho.md. Kết quả tôi muốn: bớt được một nửa số áo bị đổi trả sau 6 tháng. Tôi tự duyệt, và chỉ bỏ tiền thuê hai người kiểm hàng nếu đổi trả trên 8%. Tôi sẽ trả lời ở lượt sau: hiện vòng câu hỏi rồi dừng lượt ở đó, không tự trả lời thay tôi.
