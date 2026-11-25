---
video_id: OK2E3rpaun0
channel: HubSpotMarketing
speaker: "Người dẫn của kênh HubSpot Marketing (tên không nêu trong transcript); kênh của công ty phần mềm marketing"
title: "Claude AI for Business: The Complete Marketing Tutorial"
date: 2026-04-20
url: https://www.youtube.com/watch?v=OK2E3rpaun0
transcript: youtube-other/HubSpotMarketing/2026-04-20_claude-ai-for-business-the-complete-marketing-tutorial/transcript.md
views: 24220
duration: "11:27"
kind: tutorial
business: "Không có business thật; hướng dẫn chung cho marketer/SMB; ví dụ B2B SaaS content calendar (tạo trên app mobile)"
claude_surface: [claude-ai-chat, projects, artifacts, skills, cowork, claude-in-chrome, claude-code, scheduled-tasks, connectors-mcp]
functions: [content-marketing, seo, email, social, research, ads]
evidence: partly_shown
bias: "Kênh của HubSpot (bán CRM/marketing suite); video dẫn về 'free guide' lead magnet (page 6, 10, 23 là ví dụ ready-to-steal) và các khoá HubSpot Academy; không phải trải nghiệm vận hành thật. Tuyên bố '70% Fortune 500' không nguồn."
---

## Tóm tắt (≤4 dòng)
Khung "4 cấp" dùng Claude cho marketing: Chat (Projects, Custom Styles, Skills, Artifacts) → Cowork (file thật, connectors, scheduled task, Dispatch) → Claude in Chrome (nghiên cứu đối thủ, trích analytics, ghi workflow) → Claude Code (nhiều agent song song, skill packs). Phần thực dụng nhất là prompt theo lớp cho content và workflow repurposing; còn lại là giới thiệu tính năng, không có kết quả đo được hay case thật.

## Setup: cho Claude hiểu business thế nào
- Projects: upload brand guide, style guide, content top, đặt custom instructions; mọi chat trong project mở với context đã nạp [00:02:27].
- Context window 1 triệu token (~750.000 chữ) để nạp brand guide, nghiên cứu đối thủ, content hiệu quả cùng lúc [00:01:38].
- Custom styles: dán vài mẫu bài tốt nhất để Claude học giọng, cấu trúc, từ vựng [00:02:27].
- Skills: ví dụ "blog post skill" gồm định dạng heading, luật SEO, brand voice [00:03:13].
- Cowork: tải app desktop; kết nối Drive, Gmail, Calendar, Slack, Excel, PowerPoint [00:06:37].
- Skill packs miễn phí cài trong app (settings, phần customize), hơn 20 skill cho CRO, copywriting, SEO audit, email sequences; thêm trên GitHub cài bằng một lệnh [00:09:48]. (Nguồn gốc/độ an toàn của pack không nói.)

## Workflow
| # | Chức năng | Kích hoạt | Input → Claude làm gì → Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | content-marketing | Tay | Prompt theo lớp: context (ai, funnel stage, hành động) → constraints (số từ, giọng, keyword, internal link) → ví dụ bài tốt → yêu cầu | Chọn/chỉnh | Chat + Project | [00:03:40] |
| 2 | social, email | Tay | 1 bài blog → bài social, newsletter, outline YouTube, ý podcast; guide có prompt: 5 bài LinkedIn, 10 tweet, 2 bản email, 1 script video | Duyệt từng kênh | Chat | [00:04:26] |
| 3 | email | Tay | Sequence đầy đủ, nhiều biến thể subject line, bản cá nhân hoá theo segment | Gửi | Chat | [00:04:26] |
| 4 | research | Tay | Transcript phỏng vấn/khảo sát/ticket/comment → persona dựa dữ liệu thật; deep research + web search → ma trận so sánh đối thủ | Kiểm chứng | Chat | [00:04:26] |
| 5 | strategy | Tay | Yêu cầu Claude làm "devil's advocate" cho chiến lược trước khi chạy | Quyết định | Chat | [00:05:15] |
| 6 | research | Tay | "Research our top five competitors and create a comparison spreadsheet" → file Excel hoàn chỉnh | Duyệt | Cowork | [00:05:51] |
| 7 | ops-admin | Tay | Sắp xếp folder tài sản marketing theo campaign và quý: Cowork đề xuất cấu trúc, tổ chức sau khi duyệt | Duyệt | Cowork | [00:05:51] |
| 8 | research / analytics | Lịch | Competitor check, analytics pull, báo cáo chạy daily/weekly | Đọc | Cowork scheduled task | [00:06:37] |
| 9 | research | Tay | Chrome ghé ~10 site đối thủ, lấy giá/tính năng → bản tóm tắt | Duyệt | Claude in Chrome | [00:07:52] |
| 10 | seo / ads (đề cập) | Nền | Nhiều agent song song: audit SEO, viết ad copy, kéo analytics; dùng cho Google Ads creative, programmatic SEO, competitive monitoring | Giám sát | Claude Code | [00:09:03], [00:09:48] |

## Marketing: làm cụ thể thế nào
- Công thức prompt 4 lớp (context, constraints, examples, ask) là phần cụ thể duy nhất [00:03:40].
- Repurposing: 1 nội dung gốc mạnh thành nhiều định dạng trong cùng một cuộc trò chuyện [00:04:26].
- Giữ giọng: Project (brand guide + style guide + content tốt) + Custom Style + skill có brand voice [00:02:27], [00:03:13].
- Chrome và Cowork bổ trợ: Chrome thu thập web, Cowork tạo deliverable [00:07:52].
- Đo lường: chỉ nhắc việc kéo số liệu analytics ra tóm tắt, không nói KPI hay cách so sánh trước/sau.

## Prompt / file mẫu được nói rõ
- "Build me an interactive Q2 content calendar for a B2B SaaS company. Blog post, social, email and video, filterable by channel." (mô tả sát; chạy trong app mobile) [00:01:38].
- "Research our top five competitors and create a comparison spreadsheet." [00:05:51]
- "Create a pitch deck from this campaign brief." [00:05:51]
- "Organize my marketing assets folder by campaign and quarter." [00:05:51]
- "Archive all newsletters from last week, and star anything mentioning our campaign launch." (mô tả sát) [00:07:52]
- Prompt đầy đủ nằm trong free guide (trang 6, 10, 23) sau form đăng ký; không đọc ra trong video.

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| 1 triệu token ≈ 750.000 từ | Context window | claimed (thông số sản phẩm) | [00:01:38] |
| 70% Fortune 500 dùng Claude | Độ phổ biến (caption ghi "Fortune00") | claimed, không nguồn | [00:00:00] |
| Hơn 20 skill trong skill pack | Số skill marketing miễn phí | claimed | [00:09:48] |
| Content calendar B2B SaaS | Demo trên app mobile | shown (người nói "let me show you here") | [00:01:38] |

## Chỗ hỏng, giới hạn, cảnh báo
- Không nói Claude sai chỗ nào, chi phí gói, hay quota. Không có kết quả thật (traffic, lead).
- Chrome extension: có thể chọn xin duyệt từng hành động hoặc để tự chạy trong khi bạn qua tab khác [00:07:31]; rủi ro hành động sai (vd archive email) không được nhắc.
- Nói rõ không cần cả 4 cấp ngày đầu: "Start with level one and master it." [00:09:48]
- Skill packs bên thứ ba không được cảnh báo về bảo mật hay chất lượng.

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:** prompt 4 lớp; Project + Custom Style + skill "blog post" cho bài SEO; repurposing 1 bài thành LinkedIn/X/email; Chrome + Cowork cho nghiên cứu đối thủ (giá, tính năng) thành spreadsheet.
- **Bỏ qua / không hợp:** phần Claude Code "AI marketing team" (chỉ nhắc, không dạy); free guide HubSpot (phễu lead).
- **Rủi ro khi chép:** nội dung tạo hàng loạt giọng giống nhau, không có SEO/chất lượng đo được; ví dụ thuộc về marketer có đội, không phải solo; skill pack lạ chưa audit.

## Trích nguyên văn
> "Think of your prompt in layers." [00:03:40]
> "ask Claude to be your devil's advocate." [00:04:26]
> "Chrome gathers information from the web. Co-work produces the deliverables." [00:07:52]
> "There are free marketing skill packs you can install right inside the Claw desktop app." [00:09:48]
> "Start with level one and master it." [00:09:48]
