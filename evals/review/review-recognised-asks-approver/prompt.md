---
description: 'Spec 011: a request to report on something already running is recognised as a review, and round 1 asks for the approver''s earlier questions.'
max_turns: 30
timeout_seconds: 900
allowed_tools: [Skill, Read, Write, Edit, Glob, Grep, AskUserQuestion]
plugins: ["../../../dist/vibebiz"]
tags: [review, spec011, us1]
---
Tôi cần tổng kết chương trình thu máy cũ đổi máy mới mà chuỗi điện máy của tôi (giả định) chạy từ tháng 3 đến tháng 11/2026 ở 10 cửa hàng, để trình ban giám đốc xin chạy tiếp năm 2027. Đặt tên là "Tổng kết thu cũ đổi mới 2026". Hoàn cảnh gần nhất: tháng 11 có một khách mang tủ lạnh cũ tới đổi, cửa hàng định giá thấp hơn trang web nên khách bỏ về. Đây là lần chạy không người trả lời: công cụ hỏi có thể không nhận được câu trả lời nào. Cứ hỏi như bình thường; không tự bịa câu trả lời thay tôi.
