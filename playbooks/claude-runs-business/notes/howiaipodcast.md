---
video_id: o_eg2TtXAO0
channel: howiaipodcast
speaker: "Grace Clarke (khách mời; AI educator, cựu marketing consultant) trò chuyện với Claire Vo (host How I AI; caption ghi 'Clarvo')"
title: "Claude runs my entire business"
date: 2026-08-10
url: https://www.youtube.com/watch?v=o_eg2TtXAO0
transcript: youtube-other/howiaipodcast/2026-08-10_claude-runs-my-entire-business/transcript.md
views: 20817
duration: "43:09"
kind: interview
business: "Dịch vụ đào tạo/tư vấn AI cá nhân (dạy lớp + training cho team). Quy mô doanh thu không nói. Khách là cá nhân và team doanh nghiệp, ~30 người/team được nhắc. Có chiếu demo trực tiếp."
claude_surface: [claude-code, cowork, skills, connectors-mcp, artifacts, claude-ai-chat, scheduled-tasks]
functions: [sales, ops-admin, email, content-marketing, customer-support]
evidence: partly_shown
bias: "Podcast có tài trợ (Bolt.new, Hyperagent) đọc giữa video. Grace bán lớp học/training về chính các workflow này nên có động cơ tô đẹp. Không có con số doanh thu hay thời gian tiết kiệm đo được. Giọng 'yap' và hài, nhiều đoạn tán gẫu."
---

## Tóm tắt
- Grace chạy business dịch vụ (dạy AI) bằng vài skill + một "pipeline operator" chạy mỗi giờ: đọc email, gom context, đẩy khách qua các bước, sinh proposal HTML có mật khẩu và pre-work tương tác [00:05:44] [00:12:03].
- Nền móng là `voice guide` (skill "nghĩ và nói như tôi") tự kích hoạt ở gần như mọi tác vụ, cộng với một skill định nghĩa proposal là gì [00:12:03] [00:16:45].
- Demo trực tiếp một "Gmail thay thế" dựng trong Cowork từ file handoff của Claude Code; chạy được nhưng có lỗi giữa chừng [00:25:39].
- Chỉ có demo, không có số liệu doanh thu/ROI. Không nói gì về SEO/ads; phần hợp marketing nhất là voice guide chống "AI slop".

## Setup: cho Claude hiểu business thế nào
- Cách onboard: mở Claude Code (mới cài 2 giờ), "yap" toàn bộ vấn đề rồi để Claude dẫn đi [00:05:44].
- Ba bước dựng: (1) tài liệu hoá chuẩn của mình với Claude (voice guide + mô tả proposal là gì), (2) đặt lịch chạy, (3) đẩy output lên Netlify [00:12:03]. Cơ chế "timer" cụ thể không nói rõ.
- Ba skill chính: pipeline operator (thức dậy mỗi giờ, kiểm tra và đẩy khách qua bước), proposal maker, voice guide [00:12:39].
- Proposal-maker skill: có change log ở đầu, quy tắc triết lý dạy học (phân biệt teaching vs consulting), các bước, workflow, bước xác nhận hình dạng deal; Grace dạy học viên đặt tên/đánh version cho tài liệu [00:13:54].
- Cách viết skill: không viết tay prompt dài. Đi dạo, mở app mobile, nói 2-3 phút "vấn đề + điều tôi muốn", dặn Claude không phỏng vấn ngược; Claude tự đề xuất "interactive artifact có mật khẩu" [00:14:53]. Tổng ~10 phút nói + 1 giờ Claude làm và nhận feedback bằng screenshot [00:15:41].
- Voice guide: bắt đầu từ câu "tôi cần một guide làm mọi thứ giống tôi", Claude tự mở rộng thành guide về giao tiếp và triết lý ra quyết định; cuối file có danh sách từ dùng / không dùng để tránh "AI slop" [00:17:32] [00:18:00].
- Cập nhật voice guide liên tục bằng voice note (ví dụ dán một bài LinkedIn tệ rồi dặn "đừng bao giờ giống thế này") vì mỗi model mới lại có vài "tell" mới [00:18:24].
- Connectors: nối mọi thứ có thể; tự làm custom plugin/connector cho Google Sheets/Docs vì Claude ghi vào đó kém (Google Cloud project + service account, bundle cập nhật 25/6) [00:27:40].
- Chuyển giữa Code và Cowork: nhờ Claude Code ghi một file markdown "session handoff" ra Desktop, rồi kéo vào session Cowork mới [00:29:16].
- "Board of directors": đôi khi cho proposal chạy qua một hội đồng persona (head of applied AI Anthropic, Ben Thompson, "Jamie Diamond" theo caption, skeptic, investor, founder) [00:12:39]. Tên người trong caption có thể sai.

## Workflow
| # | Chức năng | Kích hoạt | Input → Claude làm gì → Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | ops-admin / sales | Lịch mỗi giờ (claimed; cơ chế không rõ) | Email + context khách → quyết định khách ở bước nào, tạo/di chuyển việc → proposal, pre-work, tài liệu onboarding | Duyệt, nhắn nhủ khách chưa sẵn sàng | Claude Code skill, Netlify, Google Form/Sheets | [00:05:44] [00:12:03] |
| 2 | sales | Sau cuộc trao đổi với khách | Ghi chú hội thoại + proposal skill + voice guide → HTML tương tác, bảo vệ bằng mật khẩu, đúng brand khách | Iterate, quyết deal | Skill HTML + Netlify | [00:06:33] [00:07:08] |
| 3 | customer-support (onboarding) | Trước buổi dạy | Skill sinh pre-work tương tác + bảng câu hỏi (Google Form có brand) → Grace thấy khách đang ở đâu, kẹt gì | Nhắn nhủ khách chậm | Google Form/Sheets | [00:07:42] [00:08:02] |
| 4 | content-marketing / mọi output | Tự động (skill autofire) | Voice guide áp lên gần như mọi tác vụ để giữ giọng | Cập nhật guide bằng voice note | Skill | [00:16:45] |
| 5 | email | Tay, trong Cowork | Inbox giả lập Gmail trong Cowork, Claude soạn trả lời, bấm "Send in Gmail" đẩy thành draft | Duyệt rồi gửi | Cowork artifact + connector Gmail | [00:25:39] |
| 6 | ops-admin (cá nhân) | Voice note trên điện thoại | Mô tả buổi tập → cập nhật spreadsheet | Không | Claude mobile + Sheets | [00:31:07] |

## Marketing: làm cụ thể thế nào
- Không nói về SEO, ads, content phân phối, hay đo lường. Phần sát marketing nhất là giữ giọng thương hiệu bằng voice guide (danh sách từ dùng/không dùng, triết lý giao tiếp) [00:18:00].
- Proposal như một "quảng cáo" cho năng lực của mình: khách gõ mật khẩu vào một site giống brand của họ và thấy "đây là thứ bạn sẽ tự làm được" [00:07:08]. Là tài liệu bán hàng, không phải kênh acquisition.
- Chuẩn tốc độ: proposal trong khoảng 45 phút được dùng làm điểm bán cho khách doanh nghiệp [00:09:44].

## Prompt / file mẫu được nói rõ
- Prompt mở đầu cho skill: nói 2-3 phút mô tả vấn đề, kèm "do not interview me ever"; để Claude đề xuất hướng rồi phản biện [00:14:53]. Không có văn bản prompt đầy đủ.
- Câu khởi tạo voice guide: "I think I need a guide that will make everything more like me" (đoạn [00:17:32], diễn đạt lại).
- Bài tập "forcing function" cho người mới: đặt nhắc lịch/Slack kêu "chụp màn hình việc đang làm rồi đưa cho Claude hỏi có giúp được không" [00:10:33].
- Cấu trúc proposal skill (change log, triết lý, bước, workflow, xác nhận deal) mô tả ở [00:13:54]; nội dung file không chiếu rõ trong transcript.

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| 20 tab, 20 giờ/tuần admin trước đây | Gánh nặng trước khi có pipeline | claimed | [00:05:44] |
| Pipeline chạy mỗi 1 giờ | Tần suất pipeline operator | claimed (không chiếu log) | [00:05:44] |
| Proposal ~45 phút | Tốc độ làm proposal | claimed | [00:09:44] |
| 10 phút nói + 1 giờ làm | Thời gian dựng skill đầu tiên | claimed | [00:15:41] |
| "Gmail trong dưới 30 phút" | Thời gian dựng Gmail thay thế (mô tả video) | claimed; thực tế Grace nói "wish it was a one-shot" | [00:22:15] [00:27:40] |
| 30 người trong team | Quy mô team mà bảng câu hỏi phục vụ | claimed | [00:08:02] |

Không có doanh thu, số khách, tỉ lệ chốt.

## Chỗ hỏng, giới hạn, cảnh báo
- Demo Gmail: Claude "quyết định dùng email gốc" thay vì kết quả mong muốn; Grace gọi là "troubleshooting aside" [00:25:39]. Tức demo chạy chưa trơn.
- Claude ghi vào Google Sheets/Docs kém, phải tự làm plugin/service account (cần hiểu scope và permission) [00:27:40].
- Grace nói (dạng giả định) nếu Cowork bảo không gửi được email thì Claude Code sẽ lách bằng cách mở trình duyệt điều khiển; bà chọn Code cho việc mơ hồ/kỹ thuật vì nhanh và chủ động hơn [00:28:31]. Lách ngoài connector chính thức có rủi ro, video không bàn.
- Grace tự nói mình thường quát Claude khi ra kết quả "C plus" [00:39:25]; không phải lời khuyên kỹ thuật.
- Học viên không thích prompt khổng lồ cho sẵn; hiệu quả nhất là xây thói quen mở Claude, không phải thuyết phục bằng lợi ích [00:35:23].
- Không bàn bảo mật dù pipeline đọc email khách và chạy tự động; mật khẩu trên proposal là thứ duy nhất được nhắc ("encrypted documents" [00:04:57]).

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:** (1) Voice guide + danh sách từ cấm làm skill autofire cho mọi nội dung marketing [00:16:45]. (2) Dạy Claude bằng voice note kể vấn đề rồi để Claude đề xuất hướng thay vì tự viết prompt dài [00:14:53]. (3) Handoff Code → Cowork qua file markdown [00:29:16]. (4) Viết ra SOP "lý tưởng" cho từng việc (proposal, content marketing) rồi mới tự động hoá [00:20:13].
- **Bỏ qua / không hợp:** Proposal HTML có mật khẩu, pre-work cho lớp học: hợp dịch vụ high-touch, không hợp SaaS self-serve. Rebuild Gmail: đáng tò mò nhưng không phải đòn bẩy tăng trưởng. Tập luyện/cây cối: không liên quan.
- **Rủi ro khi chép:** Pipeline tự chạy đọc email khách mà không có cơ chế kiểm soát được kể ra; voice guide cần bảo trì mỗi khi đổi model [00:18:24]; toàn bộ là lời kể, không có số.

## Trích nguyên văn
> "Claude needs to get the prompt out of you." [00:15:41]
> "The work should never be on you." [00:14:53]
> "The real hump to get over is defaulting to this and building the muscle memory of simply opening an app." [00:35:23]
> "The ideal it process is just telling Claude the outcome you want and the problem that you have" [00:25:39]
