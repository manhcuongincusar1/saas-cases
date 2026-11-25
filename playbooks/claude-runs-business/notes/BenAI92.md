---
video_id: f_CC5GRbiYA
channel: BenAI92
speaker: "Ben van Sprundel (Ben AI), chủ agency AI và cộng đồng AI Accelerator; công ty ở Brazil"
title: "Anthropic Just Dropped Claude for Small Businesses (44 Skills)"
date: 2026-09-17
url: https://www.youtube.com/watch?v=f_CC5GRbiYA
transcript: youtube-other/BenAI92/2026-09-17_anthropic-just-dropped-claude-for-small-businesses-44-skills/transcript.md
views: 175957
duration: "13:39"
kind: product_walkthrough
business: "Agency AI + cộng đồng của chính tác giả (công ty Brazil; có sales rep, Stripe, Fireflies, đội support); người nói chiếu màn hình dashboard (làm mờ dữ liệu riêng); khách là chủ SMB không kỹ thuật"
claude_surface: [skills, scheduled-tasks, connectors-mcp, artifacts, claude-ai-chat, cowork, khác:plugin Small Business]
functions: [ops-admin, finance, sales, customer-support, hiring, email, lead-gen-outbound, research]
evidence: partly_shown
bias: "Bán AI Accelerator (khoá học/community) và agency (nhắc hai lần giữa và cuối video [00:06:14], [00:12:32]); link affiliate n8n, Make, Apify, Relevance AI, Wispr Flow. 'Speed to lead' nói là automation agency mình bán cho khách [00:09:41]."
---

## Tóm tắt (≤4 dòng)
Walkthrough plugin "Small Business" của Anthropic (44 skills, 35 connectors) và 10 skill đáng dùng: SMB onboard, inbox manager, report builder, month-end prep, proposal builder, invoice chase, speed to lead, hiring screener, marketing Monday, review reputation. Mẫu lặp lại: skill chạy một lần, tạo dashboard, đọc "business context" lưu ở memory, tuỳ biến bằng cách nói với Claude hoặc ghi lại màn hình, rồi hẹn lịch. Tác giả nói tốt nhưng chưa có số kết quả kinh doanh.

## Setup: cho Claude hiểu business thế nào
- Cài: Customize, Plugins, Discover, tìm "small business", bấm add; toàn bộ skill bật sẵn [00:00:37].
- Chạy `/SMB onboard` đầu tiên: nối phần mềm, hỏi vài câu về business, tạo "business context file" lưu vào memory của Claude, gồm cả màu thương hiệu; các skill khác tự đọc nó [00:02:24], [00:03:01].
- Nhờ vậy dashboard/báo cáo xuất ra tự theo style thương hiệu [00:03:01].
- Voice profile: inbox manager xây hồ sơ giọng từ các email đã trả lời trước đây để soạn bản nháp giống giọng [00:03:23].
- Connector dùng trong demo: email, Stripe, Fireflies, Slack (đề cập), Google/Facebook/YouTube reviews [00:08:44], [00:09:41], [00:12:32].

## Workflow
| # | Chức năng | Kích hoạt | Input → Claude làm gì → Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | ops-admin | Tay một lần | `/SMB onboard`: hỏi vài câu, nối tool → file business context trong memory | Trả lời câu hỏi | Skill + memory | [00:02:24] |
| 2 | email | Lịch (09:00 mỗi ngày) | `/inbox manager`: kéo email → xây voice profile → phân loại → dashboard ưu tiên + bản nháp trả lời | Copy/paste trả lời | Skill + scheduled task | [00:03:23], [00:05:12] |
| 3 | research / ops | Lịch (tuần) | `report builder`: hỏi muốn gì, kiểm tra connector đã nối, đọc memory → báo cáo/dashboard tuần; tự tạo scheduled task; thêm bước gửi Slack hoặc chia sẻ live artifact | Chỉnh metric | Skill + scheduled task + live artifact | [00:06:54], [00:07:26] |
| 4 | finance | Tay/lịch | `month-end prep`: nối QuickBooks/Xero hoặc (trường hợp tác giả) kéo chi phí từ inbox + doanh thu từ Stripe → P&L Excel + PDF 1 trang | Kiểm tra số | Skill | [00:08:01] |
| 5 | sales | Tay | `proposal builder`: lấy cuộc họp gần nhất của sales rep với khách từ Fireflies → proposal theo transcript + business context; sau khi đưa template cũ thì xuất đúng style/cấu trúc | Duyệt | Skill + Fireflies | [00:08:44], [00:09:16] |
| 6 | finance | Tay/lịch | `invoice chase`: đọc Stripe/kế toán, soạn email nhắc hoá đơn quá hạn; "works out of the box"; demo không có hoá đơn quá hạn | Gửi | Skill + Stripe | [00:09:41] |
| 7 | lead-gen / sales | Lịch (24h, thậm chí 3h) | `speed to lead`: quét form/CRM/email trong 24h gần nhất → dashboard lead + bản nháp trả lời; có thể sửa để tự gửi | Duyệt/gửi | Skill + scheduled task | [00:10:13] |
| 8 | hiring | Tay | `hiring screener`: CSV 200+ ứng viên + tiêu chí → sub agents chấm theo batch → shortlist 23 phỏng vấn / 38 có thể / 134 loại, kèm tóm tắt | Phỏng vấn | Skill + sub agents | [00:11:09] |
| 9 | content / research | Lịch (tuần) | `marketing Monday`: dashboard tuần: khách nói gì, đối thủ làm gì, ưu tiên tuần | Quyết định | Skill + scheduled task | [00:11:53] |
| 10 | customer-support | Tay | `review reputation`: gom review (YouTube, email, Google, Facebook), gom vấn đề theo nhóm kèm ví dụ, soạn trả lời | Đăng trả lời | Skill | [00:12:27] |

## Marketing: làm cụ thể thế nào
Không có SEO/content/social. Phần marketing chỉ là hai skill:
- `marketing Monday`: bản brief tuần "khách nói gì, đối thủ làm gì, ưu tiên"; tác giả nói chạy tốt ngay không cần chỉnh; hẹn lịch hằng tuần [00:11:53].
- `review reputation`: nghe ngóng danh tiếng từ review đa nền tảng, nhóm vấn đề, soạn trả lời [00:12:27].
- Cách đo: không nói. Cách giữ giọng: voice profile từ email cũ [00:03:23]; brand colors trong business context [00:03:01].

## Prompt / file mẫu được nói rõ
- Tuỳ biến bằng lời: "I don't do any sponsorships right now, so for sponsorship emails, just mark them as red... please customize the skill with this rule" (mô tả sát) [00:04:24].
- "Record a skill": chia sẻ màn hình + giọng nói khi tự dọn inbox, mở đầu bằng "Please customize the inbox skill based on how I clean my email inbox"; Claude theo dõi click + transcript rồi cập nhật skill [00:04:24].
- Hẹn lịch: "Can you schedule this skill to run every day at 9:00 a.m." → Claude tạo scheduled task với prompt gọi skill [00:05:12].
- Tuỳ biến proposal: ném template cũ và bảo Claude cập nhật skill theo template [00:09:16].
- Skill inbox manager gồm 4 bước: kéo email, chia nhóm, rút ý từng email, soạn trả lời [00:01:23].

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| 44 skills, 35 connectors | Quy mô plugin | claimed (nhìn danh sách trên màn hình) | [00:00:37] |
| 200+ ứng viên → 23 / 38 / 134 | Kết quả hiring screener cho vai support của tác giả | shown (nói "you can see"/mô tả dashboard), không kiểm chứng chất lượng chấm | [00:11:09] |
| 24h hoặc 3h tần suất | Cài đặt speed to lead khuyến nghị | claimed | [00:10:13] |
| Không có số tiền/giờ tiết kiệm | — | — | — |

## Chỗ hỏng, giới hạn, cảnh báo
- Phải tuỳ biến mới hiệu quả; tác giả lặp lại ý này cho inbox, report, proposal [00:03:23], [00:07:26], [00:09:16].
- Không phải skill nào cũng hữu ích; phải tự lọc [00:02:00].
- Công ty Brazil không dùng được QuickBooks/Xero; phải đi đường vòng Stripe + email, nghĩa là kết quả P&L dựa vào dữ liệu không phải sổ kế toán [00:08:01].
- Demo invoice chase không có hoá đơn quá hạn nên chưa kiểm chứng đầu ra [00:09:41].
- Không nói về chi phí quota, rủi ro gửi email tự động, quyền truy cập Stripe/inbox, hay prompt injection. Tác giả có blur dữ liệu riêng [00:06:54].
- Tỷ lệ chấm hiring (23 trong 200+) không được kiểm bởi con người trong video.

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:** (1) `SMB onboard` tạo business context file vào memory, mọi skill tái sử dụng; (2) "record a skill" ghi màn hình để dạy Claude cách bạn làm; (3) speed-to-lead 24h hoặc 3h cho form/email inbound; (4) marketing Monday weekly brief; (5) review reputation cho app store/Trustpilot (cần kiểm tra connector có sẵn không); (6) invoice chase qua Stripe.
- **Bỏ qua / không hợp:** hiring screener, payroll, month-end (ít liên quan solo SaaS ở giai đoạn đầu); plugin hướng SMB truyền thống (nhà hàng, dịch vụ) có thể không khớp SaaS.
- **Rủi ro khi chép:** để Claude tự gửi mail cho lead/khách; nối Stripe/inbox với quyền rộng; tin "works out of the box" khi chưa thử trên dữ liệu thật; video là phễu bán khoá và agency nên bỏ qua các tuyên bố "99% người dùng".

## Trích nguyên văn
> "this updated plugin now includes a set of 44 skills and 35 connectors." [00:00:37]
> "it will ask you a couple of questions to learn about your business." [00:02:24]
> "Claude then updates the entire skill in seconds to make it even better for you." [00:04:24]
> "It will also automatically create a scheduled task." [00:07:26]
> "one of the most common automations we deliver to clients in our agency" [00:09:41]
