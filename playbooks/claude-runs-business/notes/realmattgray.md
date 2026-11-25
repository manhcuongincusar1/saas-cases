---
video_id: 3Bfx4osqbfE
channel: realmattgray
speaker: "Matt Gray, founder Founder OS (creator/educator kinh doanh)"
title: "I built a complete \"business operating system\" using claude code"
date: 2026-05-29
url: https://www.youtube.com/watch?v=3Bfx4osqbfE
transcript: youtube-other/realmattgray/2026-05-29_i-built-a-complete-business-operating-system-using-claude-code/transcript.md
views: 57834
duration: "19:01"
kind: product_walkthrough
business: "Founder OS: dịch vụ/chương trình xây 'social media machine' cho founder (sản phẩm Velocity), cohort 3 tháng, workshop, ít phần mềm, sách sắp ra. Matt nói 17 người, 700.000 USD/tháng (claimed). Khách là founder doanh nghiệp. Có chiếu dashboard."
claude_surface: [claude-code, connectors-mcp]
functions: [ops-admin, strategy, hiring]
evidence: partly_shown
bias: "Video đăng trên kênh của chính người bán. Mô tả và cuối video dẫn tới Founder OS Velocity, workshop miễn phí, tuyển dụng, 'Founder Freedom Score'. Sản phẩm mà video đang quảng bá cũng là 'operating system' cho founder nên đây là quảng cáo cho dịch vụ. Quảng bá gần như toàn bộ nửa sau."
---

## Tóm tắt
- Matt chiếu "ops machine": dashboard dựng bằng Claude Code + Vercel ("versell" theo caption) trên dữ liệu HubSpot, gồm command center (mục tiêu tuần/tháng/quý), họp Level 10, scoreboard, OKR/initiatives, scorecard team [00:00:00] [00:01:59].
- Điểm "Claude" cụ thể nhất: ghi âm mọi cuộc họp bằng Fathom rồi tự động đẩy vào Claude Code để cập nhật dashboard và nhịp họp [00:05:14].
- Phần lớn video là triết lý quản trị (Level 10, flywheel, tuyển dụng, advisor), không phải cách làm marketing bằng Claude. Không có prompt, không có CLAUDE.md, không cho thấy dựng thế nào.
- Số liệu doanh thu/đội ngũ chỉ là lời nói.

## Setup: cho Claude hiểu business thế nào
- Stack: Claude Code + Vercel + dữ liệu lưu trong HubSpot, ra một dashboard "một điểm dừng" [00:00:00]. Chi tiết (repo, skill, memory, connector) không nói.
- Nguồn tri thức tự động: họp Zoom, ghi bằng Fathom, tự đẩy sang Claude Code; dashboard và nhịp họp "tự cập nhật", hết cảnh "tuần trước mình nói gì" [00:05:14]. Cách pipe (MCP? webhook?) không nói.
- Ý tưởng "company brain": mọi cuộc họp phải ghi lại và cho Claude ăn [00:05:14].
- Cố vấn: sau cuộc gọi với advisor (ví dụ Neil Patel trong video), Claude đẩy khuyến nghị và kế hoạch hành động vào tab initiatives; Matt chỉ ra "LTV expansion plan" đã được thêm [00:06:53]. Không rõ Claude nhận transcript từ đâu cho các cuộc này (có thể cũng là Fathom, không nói).
- Triết lý sản phẩm: "systems have become skills", "my brain can be poured into an orchestrator"; thành viên Founder OS nhận "brain" và các skill Matt dùng để chạy business tự động [00:16:56]. Đây là lời bán, không có skill nào được chiếu.

## Workflow
| # | Chức năng | Kích hoạt | Input → Claude làm gì → Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | ops-admin | Sau mỗi cuộc họp (tự động, theo Matt) | Bản ghi Fathom → Claude Code cập nhật dashboard, nhịp họp, task | Dẫn họp, quyết định ở mục "identify, discuss, solve" | Zoom, Fathom, Claude Code | [00:05:14] |
| 2 | strategy | Sau cuộc gọi advisor | Nội dung cuộc gọi → khuyến nghị và kế hoạch được thêm vào initiatives | Matt chọn và triển khai | Claude Code, dashboard | [00:06:53] |
| 3 | ops-admin | Hằng tuần | Dashboard theo dõi thanh tiến độ mục tiêu tuần, tháng, quý | Đội tick hoàn thành | Dashboard | [00:01:22] |
| 4 | hiring | Liên tục | Recruiting leaderboard theo dõi pipeline ứng viên (Claude có tham gia hay không: không nói) | Matt phỏng vấn ("30% công việc") | Dashboard | [00:08:47] [00:09:36] |

Chỉ dòng 1 và 2 nói Claude làm gì; dòng 3 và 4 là tính năng dashboard, không rõ phần nào do Claude.

## Marketing: làm cụ thể thế nào
- Marketing ở đây là mô tả business của Matt, không phải cách Claude làm marketing. Khung: media (YouTube, Instagram, LinkedIn, X) → email list "quarter million" tăng trưởng organic → workshop hằng tháng → cohort mỗi 3 tháng → sản phẩm chính Velocity [00:12:44] [00:13:08].
- Initiatives tab theo dõi các sáng kiến media (kiểu infographic mới, nội dung "raw rant") cho các nền tảng [00:06:05].
- Velocity: 75 ngày, 7 cuộc gọi, khoảng 60 asset; gồm onboarding, brand deep dive, brand positioning, content GPS (pillars, conversion assets), content machine, gói monetization, workshop/email/newsletter [00:10:03] [00:10:46]. Đây là dịch vụ Matt bán, không phải quy trình Claude chạy.
- Bài học dùng lại được về tăng trưởng: "people don't buy what you sell, they buy what other people want to buy"; làm tốt cho khách rồi khách tự lan truyền [00:12:17].
- Không có phần nói Claude viết content, SEO, hay đo lường.

## Prompt / file mẫu được nói rõ
- Không có prompt nào. Cấu trúc "Level 10 meeting" (từ sách Traction của Gino Wickman): wins, scoreboard, sáng kiến, danh sách issue theo ưu tiên (identify-discuss-solve) [00:01:22] [00:05:14]. Đây là khung họp, không phải file Claude.
- Scoreboard gồm cash collected, margin, số FSM đã tuyển, close rate, show rate [00:01:59].

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| 17 người, 700.000 USD/tháng | Quy mô Founder OS | claimed (nói trong lúc chiếu dashboard, không thấy số doanh thu trong transcript) | [00:00:00] |
| Mục tiêu 2 triệu USD/tháng | Hướng phát triển | claimed | [00:04:13] |
| CSM từ 5 lên 12 trong 4 tháng | Kế hoạch mở rộng | claimed | [00:03:37] |
| Email list ~250.000, toàn organic | Tài sản marketing | claimed | [00:12:44] |
| Velocity 75 ngày, 7 call, ~60 asset | Cấu trúc sản phẩm | claimed (mô tả) | [00:10:03] |
| 5 advisor/tuần | Thói quen học | claimed | [00:13:08] |

## Chỗ hỏng, giới hạn, cảnh báo
- Video không kể bất kỳ lỗi nào của Claude, không chi phí, không giới hạn. Ngược lại, kết luận là "kỷ luật hệ thống" và mời mua dịch vụ.
- Không rõ dashboard là sản phẩm hoàn chỉnh hay prototype; Matt nói đây là "những sản phẩm tôi đang cố làm ra" cho founder triển khai [00:03:37].
- Nói là "ops machine" cho 17 người nhưng không nói ai bảo trì, ai sửa khi Claude cập nhật sai.
- Fathom ghi mọi họp rồi đẩy vào Claude: video không nhắc quyền riêng tư của người tham gia hay dữ liệu nhạy cảm.

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:** (1) "Company brain": ghi lại mọi cuộc gọi (khách, advisor, bản thân tự nói) rồi cho Claude biến thành initiatives/task [00:05:14] [00:06:53]. (2) Dashboard một trang gồm mục tiêu tuần, tháng, quý và scoreboard vài chỉ số cốt lõi [00:01:22]. (3) Mô hình flywheel: sản phẩm tốt → khách thành công làm nội dung → thu hút khách [00:12:17].
- **Bỏ qua / không hợp:** Level 10, recruiting leaderboard, scorecard team 17 người, Velocity. Đó là vận hành đội ngũ và dịch vụ cao cấp, không hợp một người.
- **Rủi ro khi chép:** Nhầm "dashboard đẹp" là "Claude chạy business"; không có bằng chứng Claude làm marketing hay tăng trưởng trong video. Doanh thu chỉ là lời nói và video là phễu bán dịch vụ.

## Trích nguyên văn
> "And your head is not a system." [00:00:00]
> "Make sure that any meeting that you're on inside of your company, you've got that recorded, right?" [00:05:14]
> "Now these days I think that systems have become skills right and I believe that my brain can be poured into an orchestrator." [00:16:56]
