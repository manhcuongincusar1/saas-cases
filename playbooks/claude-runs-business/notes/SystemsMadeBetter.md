---
video_id: k06CtnONgWE
channel: SystemsMadeBetter
speaker: "Simon (Systems Made Better / Better Creating), Notion Ambassador, bán template và khoá về hệ thống agentic"
title: "The Claude + Notion System That Runs My Business"
date: 2026-05-03
url: https://www.youtube.com/watch?v=k06CtnONgWE
transcript: youtube-other/SystemsMadeBetter/2026-05-03_the-claude-notion-system-that-runs-my-business/transcript.md
views: 120912
duration: "37:04"
kind: product_walkthrough
business: "Creator/tư vấn một người + vài cộng sự (YouTube, template Notion, 'Agentic Business Accelerator'); người nói chiếu màn hình hệ thống của chính mình; khách là chủ doanh nghiệp nhỏ/solopreneur không rành kỹ thuật"
claude_surface: [cowork, skills, connectors-mcp, scheduled-tasks, artifacts, projects, claude-code, khác:Claude Design, khác:Notion AI]
functions: [ops-admin, content-marketing, research, customer-support, strategy, product]
evidence: shown
bias: "Bán 'Claude CoWork OS' và 'Notion Agent OS' (template trả phí, link ngay trong mô tả và nhắc giữa video [00:01:12]); là Notion Ambassador; link affiliate (WisprFlow, Notion, Amazon). Kể con số lợi nhuận kênh $200K+ trong mô tả, không kiểm chứng được."
---

## Tóm tắt (≤4 dòng)
Hệ thống 2 công cụ cùng kiến trúc (specialist agents + knowledge base + skills): Notion cho việc nhóm/cấu trúc database, Claude Cowork cho file local, suy nghĩ, build, chiến lược. Phần đáng học nhất là "About me" files (voice profile, context map, who am I), cấu trúc folder kiểu PARA cho Cowork, và quy tắc kinh tế khi chọn scheduled task (Claude, rẻ) so với Notion custom agent (tính credit). Gần như không có marketing hướng khách hàng; chủ yếu là ops cá nhân/nội dung.

## Setup: cho Claude hiểu business thế nào
- Cowork trỏ vào một folder duy nhất "Cowork OS": `about me/`, `areas/` (mỗi area có file MD hướng dẫn Claude hiểu area/project là gì và xếp việc vào đâu), `resources/`, `archive/`, `outputs/` [00:16:26], [00:17:13]. Tác giả không dùng tính năng Projects của Cowork, vì cho rằng cấu trúc folder hiệu quả hơn [00:16:26].
- Mỗi project có `memory.md` (ghi lại quá trình) và `project brief` (Claude đang ở đâu trong công việc); chỉ tạo file vào folder output; quay lại việc chỉ cần bảo Claude "go to the project" [00:17:13].
- "About me": voice profile (core identity, tự viết câu hỏi rồi tự trả lời), trang about me (ai, giá trị, background, brand voice), context map (nơi thông tin nằm, gồm các database Notion chính), memory file [00:22:07], [00:23:37], [00:25:00].
- Anti-AI writing style guide: bảo Claude lấy toàn bộ trang wiki về văn phong AI rồi tự viết luật "đừng làm bất cứ điều nào" [00:25:00].
- Global instructions: câu đầu tiên là "đọc các file này trước mọi task"; thêm quy tắc read-only, ngoại lệ khi được cập nhật, naming convention, "brief không rõ thì hỏi lại" [00:27:08].
- Đồng bộ about-me giữa Notion và Claude: viết ở Notion, dùng connector Notion để Claude tự tạo lại bản trong Claude [00:26:37].
- Plugin riêng "personal assistant" với slash command (`end of day summary`, `/log`) và skills bên trong [00:20:08].
- Hướng dẫn "specialist sub agent builder": dựng chuyên gia + seed knowledge base + đóng gói thành plugin đọc từ knowledge base [00:20:44], [00:21:33].
- Notion MCP từ Claude tốn token nên viết context map để Claude đi thẳng tới đúng database [00:25:00], [00:04:46].

## Workflow
| # | Chức năng | Kích hoạt | Input → Claude làm gì → Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | strategy / product | Tay (nói qua Whisper Flow) | Prompt "lập kế hoạch launch" → Notion personal agent tự chọn mode "online business strategist", đọc ghi chú/dự án/template → tổng quan hiện trạng + bước tiếp, lưu thành report | Duyệt, hỏi thêm | Notion personal agent (chọn model Claude/GPT/Gemini), knowledge base | [00:07:04], [00:07:49] |
| 2 | customer-support | Lịch (custom agent) | Quét inbox support → viết SOP/câu trả lời mẫu đã chứng minh hiệu quả; hướng tới việc agent phân loại email đầu tiên | Duyệt SOP | Notion custom agent | [00:09:47] |
| 3 | research / support | Lịch hằng tuần | "Customer service analyzer" đọc email → báo cáo xu hướng, vấn đề, thành công, trích dẫn khách vào database | Đọc báo cáo | Notion custom agent + database | [00:12:13] |
| 4 | ops-admin | Lịch (scheduled task Cowork) | Weekly inbox triage (lọc theo Gmail tag) → bản brief + lưu file vào folder | Xử lý các mục được nêu | Cowork scheduled task | [00:31:02] |
| 5 | ops-admin | Tay | Live artifact: dashboard ngày (task quá hạn, email chưa đọc, Slack) từ connectors; không tương tác, chỉ click mở lịch | Xem, refresh | Live Artifacts | [00:29:55] |
| 6 | research / content | Tay + n8n | Yêu cầu "YouTube content pipeline" → Claude hỏi lại, bật MCP, tự dựng workflow n8n lấy YouTube analytics của 2 kênh → live artifact (net subs, views) | Báo lỗi khi trigger, Claude tự sửa | Claude + n8n MCP + live artifact | [00:31:32], [00:32:43] |
| 7 | content-marketing | Tay | Claude Design: dựng design system (UI kit, màu, spacing) rồi slide deck/prototype, deck HTML động cho chính video | Prompt, trả lời câu hỏi | Claude Design | [00:34:39], [00:35:42] |
| 8 | finance | Tay | File MD mẫu hướng dẫn cách xuất hóa đơn; agent quản lý invoicing làm theo | Không rõ | Cowork + file mẫu trong resources | [00:19:25] |

## Marketing: làm cụ thể thế nào
Video không dạy quy trình marketing hướng khách. Ý liên quan:
- Có "social media repurposing specialist" như một chế độ/plugin, nhưng không mô tả cách chạy [00:19:25].
- Knowledge base "online business marketing" gồm nhiều chiến lược đã seed; agent chỉ được trả lời dựa trên đó để tránh bịa [00:06:18].
- Giữ giọng: voice profile + anti-AI style guide, nạp trước khi viết; có thể chỉ nạp hai file này khi thật sự cần viết để tiết kiệm [00:22:07].
- Đo: chỉ có báo cáo YouTube analytics (views, net subs) qua n8n, không có số kết quả marketing [00:32:43].

## Prompt / file mẫu được nói rõ
- Prompt hỏi ngược để chọn artifact: "explain what live artifacts are, then look at my connectors and ask me a few questions to figure out what kind of live artifact would be most useful" (mô tả sát) [00:30:41].
- Prompt n8n: "you should have an N8N flow which can gather YouTube data and share it as a report for both of my channels" (mô tả sát) [00:31:02].
- Hai câu hỏi lọc trước khi bật custom agent: "would you do this every week if the agent didn't?" và "does it have a clear, measurable return on investment?" [00:10:38].
- Cấu trúc file mẫu (không đọc nội dung): about me, voice profile, context map, memory.md, project brief [00:17:13].

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| 27% của gói Max cho một phiên | Mức dùng sau khi build live artifact + n8n + nhiều việc code | shown (mở settings/usage) | [00:33:07] |
| ~1.000 credit = ~$10; "$250 một lần chạy" | Chi phí custom agent Notion (caption có thể sai, có thể $2,50) | claimed | [00:27:40] |
| Gói Max £90; scheduled task chạy được trên Pro $20/tháng | So chi phí | claimed | [00:28:55] |
| 0,3% người dùng AI bespoke | Lập luận "bạn còn sớm" | claimed, không nguồn | [00:02:08] |
| $200K+ lợi nhuận một năm | Trong mô tả video, bằng Notion | claimed | meta |

## Chỗ hỏng, giới hạn, cảnh báo
- Notion custom agent tính credit và đắt; nên dùng cho việc lặp lại, có ROI đo được, dữ liệu có cấu trúc; việc báo cáo thì giảm model xuống rẻ hơn (Opus là "overkill") [00:09:47], [00:11:52].
- Gọi Notion qua MCP từ Claude đắt token và Claude kém quen Notion hơn Notion agent khi ghi database/trang lớn [00:04:46].
- Memory file dài dần, tốn tiền; cần quy định global memory khác project memory [00:24:26].
- Scheduled task Cowork cần máy luôn bật [00:27:40].
- Khi chạy live demo gặp lỗi lúc trigger workflow; Claude tự hiểu và sửa, tác giả nói mình không hiểu lỗi [00:32:43].
- Hệ thống ưu tiên làm việc cá nhân/nhóm, ít chứng cứ về kết quả kinh doanh (doanh thu, khách).

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:** (1) folder `about-me` + voice profile + context map + dòng "đọc các file này trước" ở global instructions [00:27:08]; (2) memory.md + project brief cho từng dự án để resume dễ; (3) quy tắc ROI hai câu trước khi tự động hoá; (4) scheduled task weekly inbox triage/brief chạy rẻ trên Pro; (5) anti-AI writing style guide cho bài SEO/email.
- **Bỏ qua / không hợp:** phần Notion custom agent (đắt, hợp đội nhóm; solo không cần); bán template/OS của tác giả; Claude Design cho brand pack chỉ đáng khi cần deck/landing nhanh.
- **Rủi ro khi chép:** tin vào demo của người bán template; chi phí token khi nạp quá nhiều file context mỗi phiên; để Claude đọc inbox/Slack/Notion cần phân quyền hẹp.

## Trích nguyên văn
> "Make sure that the first thing that's said in global instructions before every task is read these files" [00:27:08]
> "So the rule is high leverage repetitive structured data jobs only." [00:09:47]
> "I don't switch tools to switch context." [00:08:34]
> "It can be quite expensive to use claude to connect into notion using the MCP." [00:25:00]
> "I've used 27% of a max plan for that session." [00:33:07]
