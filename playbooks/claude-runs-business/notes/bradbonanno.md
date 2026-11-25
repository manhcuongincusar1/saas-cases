---
video_id: AkdFKnufNQo
channel: bradbonanno
speaker: "Brad Bonanno, kênh Practical AI, bán bootcamp/guide 'Claude for Founders'; tự nhận chạy toàn bộ business trong Claude Code"
title: "The 13 Claude Workflows That Run My Business"
date: 2026-06-22
url: https://www.youtube.com/watch?v=AkdFKnufNQo
transcript: youtube-other/bradbonanno/2026-06-22_the-13-claude-workflows-that-run-my-business/transcript.md
views: 6068
duration: "13:53"
kind: tutorial
business: "Business của Brad: nội dung YouTube (nói kênh đã vượt 10,000 subscriber, claimed) + dạy/bán bootcamp, hướng tới founder/dịch vụ. Quy mô doanh thu không nói. Ví dụ demo là tìm CEO công ty kế toán ở Sydney (không phải khách thật chứng minh)."
claude_surface: [claude-code, skills, connectors-mcp, scheduled-tasks, khác:Claude Cowork (caption ghi 'Claude Co')]
functions: [lead-gen-outbound, sales, content-marketing, seo, social, research, ops-admin, product]
evidence: partly_shown
bias: "Bán bootcamp và 'Claude for Founders Guide' (link Kit trong mô tả, có vẻ để thu email); nhiều điểm chốt 'chi tiết nằm trong guide' [00:00:53, 00:04:58, 00:06:24, 00:11:22]; SEO plug-in và atomizer là sản phẩm của Brad (một chưa phát hành công khai). Mô tả 'whole team's output' là claimed. Video là tổng quan 13 workflow trong 13 phút nên ít chiều sâu và không kèm số doanh thu/kết quả."
---

## Tóm tắt
13 workflow xếp theo chuỗi: tìm lead (1), nghiên cứu trước cuộc gọi (2), proposal/deck/lead magnet (3), tìm ý tưởng content (4), atomize 1 ý thành ~18 bài (5), tạo ảnh/thumbnail (6), hiện diện trong AI search + viết/publish bài (7), đóng gói SOP thành skill (8), lịch + event trigger (9), research (10), second brain (11), context farming (12), và AIOS gom mọi file trong VS Code (13). Brad nói rõ khi nào demo ("what you're seeing right now") nhưng không đưa kết quả kinh doanh nào, chỉ nói kênh >10,000 sub nhờ skill content ideas.

## Setup: cho Claude hiểu business thế nào
- AIOS: một folder duy nhất chứa sales, content, brand, second brain, mở trong VS Code với Claude Code bên cạnh; markdown/PDF/Word/ảnh hiển thị trực tiếp trong VS Code [00:13:08]. Brad đóng gói thành VS Code profile import 30 giây [00:13:37].
- Brand folder trong AIOS: skill đọc từ đó nên đổi giọng thương hiệu hay giá thì mọi skill cập nhật theo, không còn bản copy cũ [00:04:36, 00:08:05].
- Second brain: folder markdown liên kết, chia subfolder, "built for an LLM to read", quản lý phiên bản bằng GitHub, mở được trong Obsidian [00:11:30, 00:12:00].
- Connectors/MCP: Apify (scraper), Firecrawl, mailfinder (caption ghi "any mailfinder", có thể là Anymail Finder), DataForSEO MCP, calendar, Slack/transcript/inbox qua MCP [00:00:29, 00:01:27, 00:06:24, 00:12:35].
- Skills nền: PDF/PowerPoint skill do Anthropic ship và skill-creator (skill tạo skill) [00:02:40, 00:07:44]. Transcript ghi "Claude Co" cho nơi dùng (caption có thể là Cowork).
- Ảnh: Claude không có model ảnh gốc nên nối OpenAI image 2 hoặc Nano Banana (Google) qua API vào Claude Code [00:05:36].

## Workflow
| # | Chức năng | Kích hoạt | Input -> Claude làm gì -> Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | lead-gen-outbound | tay | Yêu cầu ("tìm 100 CEO công ty kế toán ở Sydney kèm email + LinkedIn") -> Claude dựng list từ Google search qua Apify, chạy từng contact qua mailfinder -> bảng ~150 lead | Chọn ICP, dùng list để liên hệ qua email/LinkedIn | Apify, mailfinder, spreadsheet | 00:00:29, 00:00:53 |
| 2 | sales | lịch (đọc calendar ngày) | Cuộc họp hôm nay -> Claude crawl website (news, funding, mở rộng, press) qua Firecrawl + Apify (post MXH, open roles) -> brief 1 trang với talking points/angle | Đọc brief trước call | Calendar, Firecrawl, Apify | 00:01:27 |
| 3 | sales/content | tay | Transcript call bán hàng -> skill proposal tuỳ biến từ PDF/PPT skill (tạo từ website của Brad) -> proposal/deck hoặc lead magnet có thương hiệu "in seconds" | Gửi/trình bày | PDF + PowerPoint skills | 00:02:40 |
| 4 | content-marketing | tay, `/content ideas` | Bài top của đối thủ, chấm so với trung bình của chính creator đó -> danh sách ý tưởng theo giọng Brad; học gu qua up/down vote + comment | Chấm, chọn ý tưởng | skill của Brad | 00:03:42 |
| 5 | social | tay | 1 ý tưởng -> skill "content atomizer" đọc brand folder, viết theo giọng Brad, mỗi nền tảng một format (carousel LinkedIn, thread X, script Instagram, bài Reddit) -> ~18 bài | Duyệt, đăng | atomizer (chưa phát hành) | 00:04:36, 00:04:58 |
| 6 | content (ảnh) | tay | Script video -> 4 thumbnail trong vài giây, lặp từng cái; cũng làm được ad creative, carousel | Chọn, chỉnh | Nano Banana / GPT image 2 qua API | 00:05:36 |
| 7 | seo | tay | Claude đọc cả site + đối thủ, chỉ ra vị trí trên Google và các AI engine (Claude, ChatGPT, Perplexity, Gemini), tìm gap, tạo brief "agency quality" (cấu trúc, heading, people also ask), viết bài và publish thẳng CMS | Cấu hình ban đầu | SEO plug-in của Brad + DataForSEO MCP | 00:06:24, 00:07:13 |
| 8 | ops-admin / delivery | tay một lần | Đi qua quy trình một lần -> skill-creator đóng gói thành skill (onboarding, báo cáo hàng tháng, cấu hình sản phẩm); skill trỏ tới brand folder/second brain/MCP | Đi qua quy trình, sửa dần | skill-creator | 00:07:44, 00:08:05 |
| 9 | ops-admin | lịch hoặc sự kiện | Skill chạy local (dùng browser đã đăng nhập, app đã kết nối, không cần API key) hoặc trên cloud khi laptop tắt; event trigger kiểu "khách điền form onboarding -> routine dựng account" | Nhận morning brief/client report | scheduled tasks/routines | 00:09:06 |
| 10 | research | tay | Skill "last 30 days" tìm Reddit/X/YouTube/Hacker News/Polymarket, xếp theo upvote/view/tiền thật -> brief; skill "watch" đọc caption + xem frame video | Dùng brief | skills mã nguồn mở | 00:10:02, 00:10:50 |
| 11 | ops-admin / strategy | tay | Second brain -> hỏi deal tiến triển ra sao, lấy lại ngữ cảnh cuộc họp, briefing "đêm qua có gì thay đổi" | Hỏi, quyết | markdown + GitHub + Obsidian | 00:11:30, 00:12:00 |
| 12 | ops-admin | lịch cloud (mỗi sáng) | Sub-agent "farmer" mỗi công cụ (Slack, transcript họp, inbox) qua MCP, kéo ngữ cảnh về second brain | Không rõ (giám sát) | MCP, scheduled | 00:12:35 |
| 13 | ops-admin | - | AIOS gom tất cả trong VS Code + Claude Code | Dùng hàng ngày | VS Code | 00:13:08 |

## Marketing: làm cụ thể thế nào
- Hai chiều go-to-market: outbound (W1-3) và inbound/content (W4-7) [00:03:27, 00:00:00].
- Content ideas: chọn bài "breakout" bằng cách chấm theo trung bình riêng của từng creator thay vì độ phổ biến chung; có vòng phản hồi up/down vote + comment để model học gu [00:03:42].
- Atomizer: 1 idea -> ~18 bài, mỗi nền tảng có format gốc chứ không copy-paste; đọc brand folder để giữ giọng [00:04:36, 00:04:58].
- SEO + AI search: đo vị trí trên Google và 4 AI engine, tìm gap, tạo brief chuẩn agency, viết và publish CMS "research to live post without you having to touch it much" (Brad nói, chưa chiếu kết quả xếp hạng) [00:06:24, 00:07:13].
- Thumbnail/ảnh: 4 phương án từ script; Brad nói gần như mọi thumbnail trên kênh làm theo cách này [00:05:36].
- Lead magnet: tạo từ cùng hệ thống document skills để đổi lấy email [00:02:40].
- Đo lường: ngoài việc "kênh lên 10,000 sub" (claimed), không có metric traffic/lead/conversion nào.

## Prompt / file mẫu được nói rõ
- Prompt lead: "find a hundred CEOs of accounting firms in Sydney with their emails and LinkedIn profiles" (nguyên văn gần) [00:00:29].
- Lệnh: `/content ideas` [00:03:42]. Prompt biến PDF skill thành proposal skill: Brad nhờ Claude lấy website của mình và chuyển skill PDF thành skill proposal; sau đó chỉ cần đưa transcript call vào [00:02:40].
- Một skill là file markdown chứa hướng dẫn; có thể nhúng ngữ cảnh hoặc trỏ tới nơi khác [00:08:05].
- Danh sách tool/actor chính xác, prompt, link cài đặt: nằm trong "Claude for Founders Guide" (không có trong transcript) [00:04:58].

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| 150 lead sau vài phút | kết quả W1 cho truy vấn 100 CEO (Brad nói đang nhìn bảng) | partly shown (mô tả màn hình) | 00:00:53 |
| >10,000 subscriber | kênh YouTube, nhờ skill content ideas | claimed | 00:03:42 |
| 18 bài từ 1 ý tưởng | atomizer | claimed (mô tả, "I can drop one idea and...") | 00:04:58 |
| 4 thumbnail trong vài giây | W6 | claimed/demo | 00:05:36 |
| 40,000 sao GitHub | skill last 30 days | claimed | 00:10:02 |
| "thousands per month" | giá brief SEO agency | claimed | 00:07:13 |
| Doanh thu, số khách, số giờ tiết kiệm | không có | không rõ | - |

## Chỗ hỏng, giới hạn, cảnh báo
- Video gần như không nêu lỗi, giới hạn hay chi phí. Brad chỉ nhắc: skill có sẵn của Anthropic quá chung chung, không hợp thương hiệu nên phải tuỳ biến [00:02:40]; thủ công nuôi second brain "never lasts" nên mới cần context farming [00:12:00]; `last 30 days` tránh kết quả Google cũ [00:10:02].
- Không nói chi phí Apify/Firecrawl/DataForSEO, chi phí token, hay giới hạn rate.
- Rủi ro không được nhắc: gửi cold email hàng loạt từ list scrape; publish bài thẳng CMS không duyệt (dễ ra nội dung mỏng/sai); đưa Slack/inbox/transcript vào repo GitHub (lộ thông tin); event-trigger tự chạy với dữ liệu khách. Đây là nhận xét của người ghi chú, video không nói.
- Brad nhắc W9 chạy local dùng browser đã đăng nhập và app đã kết nối không cần API key; cloud chạy khi laptop tắt [00:09:06]. Phạm vi quyền không được bàn.
- Các mốc "trong vài giây/vài phút" là lời Brad, không có thời gian đo hay đối chứng với cách làm cũ.

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:**
  - Brand folder dùng chung cho mọi skill: đổi giọng/giá một chỗ [00:04:36, 00:08:05].
  - Atomizer: 1 ý tưởng -> bài riêng cho từng nền tảng (organic) trong giọng của founder [00:04:36].
  - Content-ideas: lấy bài breakout của đối thủ, chấm theo trung bình của creator đó, kèm vòng feedback [00:03:42].
  - SEO/AI-search: đo xem mình xuất hiện trên Google và Claude/ChatGPT/Perplexity/Gemini, brief theo gap, rồi mới viết [00:06:24].
  - Brief trước cuộc gọi tự đọc calendar (hợp khi có demo/trial với khách B2B) [00:01:27].
  - Biến quy trình lặp thành skill + chạy theo lịch/sự kiện (onboarding khách mới, báo cáo) [00:07:44, 00:09:06].
  - Cơ chế `last 30 days` để lấy tiếng nói thật từ Reddit/X/HN trước khi chọn ngách/chủ đề [00:10:02].
- **Bỏ qua / không hợp:** build list lead bằng scraper cho agency dịch vụ; proposal/deck cho bán dịch vụ (SaaS bán self-serve ít cần); thumbnail YouTube nếu không làm video; context farming vào GitHub nếu lo lộ dữ liệu.
- **Rủi ro khi chép:** (1) không có kết quả đo; SEO "autopilot" publish thẳng CMS có thể bị Google/AI engine coi là nội dung kém nếu không duyệt; (2) các workflow dựa vào guide trả phí/email-gate nên không đủ chi tiết để chép từ video; (3) scraping LinkedIn/Instagram và cold email hàng loạt có rủi ro điều khoản/uy tín (video không bàn); (4) người nói là creator bán khoá học nên bức tranh "cả đội trong một người" là quảng bá.

## Trích nguyên văn
> "Instead, I'm just going to ask Claude here to find a hundred CEOs of accounting firms in Sydney with their emails and LinkedIn profiles." [00:00:29]
> "So, I want to know exactly where I'm ranking across all of these different tools and find the opportunities to get recommended more." [00:06:24]
> "Any process that you find yourself repeating again and again in the course of delivery can be built into a skill." [00:07:44]
> "it gets a little better and starts to feel more and more like the way you would do it yourself." [00:08:05]
> "The hard part with any second brain is actually keeping it fed and doing that by hand never lasts." [00:12:00]
