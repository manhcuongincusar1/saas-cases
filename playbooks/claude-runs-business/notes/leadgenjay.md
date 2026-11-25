---
video_id: wIp-DukYmaU
channel: leadgenjay
speaker: "Jay (Lead Gen Jay), chủ agency cold email + software + cộng đồng Skool; tự nhận chạy business $12M"
title: "How I ACTUALLY Run My $12 Million Business with Claude Code"
date: 2026-07-23
url: https://www.youtube.com/watch?v=wIp-DukYmaU
transcript: youtube-other/leadgenjay/2026-07-23_how-i-actually-run-my-12-million-business-with-claude-code/transcript.md
views: 4432
duration: "37:20"
kind: practitioner
business: "Nhiều sản phẩm của chính Jay: mailbox app (Inbox Insiders), web designer (leadgenjay.com + sales tracking + AB test), Consulty (software, có support widget/LinkedIn inbox), cộng đồng AI Automation Insiders, dịch vụ cold email $97 (nói tại 00:12:53). Khách là agency owner / B2B founder. Doanh thu $12M chỉ có trong tiêu đề, không chiếu số liệu."
claude_surface: [claude-code, skills, connectors-mcp, khác:Claude Design, khác:Codex CLI (GPT 5.6) gọi từ trong Claude Code, khác:Hermes agent trên Mac Mini]
functions: [email, ads, content-marketing, lead-gen-outbound, sales, customer-support, ops-admin, product, research]
evidence: partly_shown
bias: "Quay màn hình thật nên có giá trị, nhưng: (1) tiêu đề $12M không chứng minh; (2) bán cộng đồng Skool trả phí 'AI Automation Insiders' (mô tả: 3,500+ member) với 'AI systems' như Meta Ads Pro, Google Ads, Hermes agent pre-trained, và nhắc bán trực tiếp trong video [00:17:56, 00:27:51, 00:36:40]; (3) nhận strategy call 'chỉ agency owner/B2B founder'; (4) chưa có kết quả ads nào được chiếu."
---

## Tóm tắt
Jay quay màn hình các phiên Claude Code đang chạy song song: mỗi app một thư mục/terminal, mỗi terminal chia nhiều session làm feature cùng lúc. Claude Code làm email trong Kit, xử lý cancellation từ database, dựng hàng loạt landing page theo ngành, lập kế hoạch ads Meta/Google. Mô hình chính: Fable lập kế hoạch + phỏng vấn, GPT 5.6 (transcript ghi "Soul") thực thi, vòng test -> ship -> biến bug thành rule. Phần marketing mạnh ở ý tưởng, yếu ở bằng chứng: ads hyper-targeted mới ở giai đoạn plan, agent đăng Reddit mới qua 2 bài test.

## Setup: cho Claude hiểu business thế nào
- Mỗi app = một thư mục + một cửa sổ terminal riêng, "completely isolated"; mỗi terminal tách nhiều session, mỗi session làm một feature [00:02:08, 00:02:31].
- Claude Code dùng không phải app web; Jay khuyên người mới xem video nhập môn trước [00:00:49].
- Claude Code có quyền vào backend database: biết khách, domain, mailbox; dùng để kiểm mismatch/cancellation [00:03:55].
- Rules + docs nằm trong từng project: "design rules baked into my projects" nên Claude tự biết headline quá to, mobile render sai [00:07:34]; rule chạy Meta ads (khi nào tắt, khi nào tăng budget) gọi là "doctrine" [00:17:14].
- Orchestration layer "Oh My Cloud" (caption; có thể là Oh My Claude Code) cho command interview, HUD hiện sub-agent đang chạy, mức dùng 5 giờ/tuần, % context [00:13:42, 00:17:14].
- Connectors: Kit + GoHighLevel cho email [00:03:29]; tài khoản ads kết nối vào "social media tool" [00:11:03]; Composio (free) làm lớp tích hợp Reddit, Zoom, QuickBooks... cho agent [00:30:41]; Unipile cho LinkedIn/Instagram [00:31:59].
- Thói quen: bật session mới bằng hotkey `cdsp` = claude dangerously skip permissions (bypass permissions) [00:11:03].
- Quản context: ý định giữ dưới 30%, đôi khi 40%, hiếm khi 50% rồi compact/clear [00:09:41, 00:20:49].
- Chi phí stack: 2 gói Claude Max $200 + 1 gói ChatGPT $100/tháng (claimed) [00:05:30].

## Workflow
| # | Chức năng | Kích hoạt | Input -> Claude làm gì -> Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | email | tay, trong session | Contact -> Claude thêm contact vào Kit campaign và soạn email trong Kit -> email nháp | Review, chưa bấm gửi | Claude Code, Kit (GoHighLevel là nền thứ hai) | 00:03:29 |
| 2 | ops-admin / support | tay | Database khách -> Claude kiểm mismatch, cancellation và xử lý luôn | Khởi động, giám sát | Claude Code + backend DB | 00:03:55 |
| 3 | seo/content (landing) | tay | Một offer -> Claude dựng hàng trăm landing page theo ngành (agency, staffing, cyber security...); chỉnh 1 vertical thì áp cho các vertical còn lại | Tinh chỉnh design/copy | Claude Code (session web designer) | 00:03:55, 00:04:25 |
| 4 | ops (kỷ luật) | tay, lệnh `/end` tự viết | Cuối session -> Claude ghi lại đã làm gì vào docs, tìm lesson/rule để cập nhật docs, chuẩn bị đóng session | Gõ lệnh, đóng | custom command | 00:04:45 |
| 5 | product QA | tay, `test improve` | Tính năng/trang mới -> Claude mở Playwright, click, chụp ảnh, kiểm design rules, tự sửa, chỉ trình bản xong | Duyệt kết quả | Playwright, rules | 00:07:34 |
| 6 | product ship | tay, `/ship` | Claude push live, cập nhật feature docs, chạy Codex review kiểm rò rỉ, mở PR, đợi các bản khác ship rồi merge theo thứ tự | Gọi lệnh | Claude Code, Codex | 00:08:14, 00:15:42 |
| 7 | ads (kế hoạch) | tay, `/go` + `interview` | Mục tiêu + avatar (agency, cyber security, staffing, SaaS) cho offer cold email $97 -> Claude xem creative cũ, lên plan Meta + Google top-of-funnel, đề xuất creative remix bằng GPT image 2 edit; Codex review plan; hỏi lại tới khi unknowns <10% | Trả lời ~5 câu hỏi (chọn avatar wave 1, nguồn budget, A/B broad vs interest, Search vs PMax...) | Fable, GPT 5.6, Meta/Google | 00:12:53, 00:13:49, 00:16:52 |
| 8 | content/social (agent) | lịch/sự kiện, agent nhắn tin xin duyệt | Hermes agent trên Mac Mini tìm bài trong subreddit của Jay, soạn comment -> gửi link duyệt 1 chạm (85% confident) -> đăng qua Composio | Bấm approve | Hermes, Composio, Unipile | 00:09:41, 00:26:06, 00:27:00 |
| 9 | seo/CRO | tay | Skill AB test: xem test đang chạy, test cũ, đề xuất test tiếp, xem heatmap + session recording; skill phân tích chat cũ để tối ưu live chat | Quyết định test | skill tự viết, admin dashboard | 00:22:39 |
| 10 | design | tay | Thiết kế widget ở Claude Design, lấy project HTML đưa Claude Code ("use this design") | Đưa HTML sang | Claude Design -> Claude Code | 00:29:57 |
| 11 | ops (học) | tay | Review plan lấy 23 -> 15 -> 8 lỗi qua 3 vòng Codex review, rồi bảo Claude cập nhật rules/docs để lần sau không lặp | Bảo Claude ghi rule | Codex review | 00:34:19, 00:35:06 |

## Marketing: làm cụ thể thế nào
- Định hướng chính: thay vì một landing page cho mọi ngành, dựng nhiều trang cùng offer nhưng nhắm từng ngách; đi kèm audience/copy/graphic riêng cho từng avatar. Lý do Jay nêu: "When somebody thinks you're talking directly to them, they're more likely to buy." [00:11:50].
- Kế hoạch ads (chưa chạy trong video): top-of-funnel Meta + Google cho 3 avatar, quyết định rule "phải thắng control (nhắm tất cả mọi người)" [00:18:40]. Với Meta, Claude đề xuất dùng copy + creative làm targeting; Jay chọn A/B cả broad và interest-stack [00:19:27, 00:20:07]. Với Google chạy cả Search và PMax [00:20:49]. Ads trước khi có landing page thì chờ landing page [00:21:37].
- Jay thừa nhận chưa từng chạy ads hyper-targeted bằng Claude Code trước đó [00:19:27].
- Điều kiện Jay nhấn mạnh: không có conversion tracking đúng và nguồn đối chiếu (Hyros) thì Claude/người đều ra quyết định sai về budget [00:18:40].
- A/B test liên tục bằng skill; heatmap + recording là input [00:22:39].
- Email: Kit vì deliverability (IP riêng) tốt hơn [00:03:29].
- Reddit: agent đăng/trả lời trong subreddit của chính Jay (cộng đồng do Jay sở hữu), có bước người duyệt; test 2 "Reddit passed" [00:27:51]. Test 3 (LinkedIn comment + DM qua Unipile) được khởi động nhưng kết quả không được kể trong video.
- Không rõ: tỷ lệ chuyển đổi, CPA, doanh thu từ bất kỳ kênh nào.

## Prompt / file mẫu được nói rõ
- Prompt cho Fable về ads (đọc to) [00:12:53]: mục tiêu build ad campaign hyper-targeted theo client avatar (agency owner, cyber security, staffing, SaaS) cho offer cold email $97; landing page làm riêng; review top avatars; plan Meta + Google top-of-funnel; remix creative tốt bằng GPT image 2 edit; làm full plan và dùng Codex review; phỏng vấn để làm rõ unknown.
- Prompt sau khi review (Jay đọc to, mô tả sát): dựa trên findings, gotchas, bug bắt được lúc planning, hãy cập nhật rules và documentation để các task tương tự về sau tốt hơn [00:35:06]. Jay nói nên làm thành command.
- Lệnh tự viết được nhắc tên: `/end`, `test improve`, `/ship`, `/go` (dùng với Fable), `interview`, commit-and-open-PR [00:04:45, 00:07:34, 00:12:23].
- Gói skill miễn phí codex review / codex execute tại leadgenjay.com/skills (cài Codex CLI để Claude Code gọi GPT 5.6 làm worker) [00:06:34].
- Nội dung rule thực tế (doctrine ads, "fair chance gate", Meta Ads Pro) không được chiếu đầy đủ; bản đầy đủ nằm trong gói trả phí.

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| $12M | quy mô business (tiêu đề) | claimed | tiêu đề |
| 2 x $200 + $100 /tháng | chi phí Claude Max + ChatGPT | claimed | 00:05:30 |
| 3-4 lần | GPT 5.6 tiết kiệm token hơn Claude | claimed | 00:06:11 |
| "twice as good as Opus" ở medium effort | Fable | claimed | 00:11:03 |
| 23 / 15 / 8 lỗi | số lỗ hổng Codex review tìm ở vòng 1/2/3 của plan ads | shown (đang đọc từ màn hình) | 00:34:19 |
| 85% confident | độ tự tin Hermes gán cho comment Reddit | shown | 00:26:06 |
| ~10 phút | thời gian Fable plan trước khi hỏi | nói trước, claimed | 00:14:34 |
| 3,500+ member | cộng đồng (mô tả meta.json) | claimed | mô tả |
| Doanh thu/CPA/ROAS của ads hay email | không có | không rõ | - |

## Chỗ hỏng, giới hạn, cảnh báo
- Jay chạy `dangerously skip permissions` làm mặc định, trong khi Claude có quyền vào database khách [00:11:03, 00:03:55]. Khi quay, Jay lo trên màn hình có thông tin nhạy cảm và nhờ team video làm mờ [00:00:49].
- Ship hai feature cùng lúc trên main branch dễ chồng lên nhau; Jay ship từng cái một [00:08:14].
- Codex review phải đặt trần 3 vòng, vì lặp vô hạn đốt credit [00:33:55]. Vẫn tìm ra 23 lỗ hổng vòng đầu nên Jay coi planning là khâu quyết định.
- Context càng cao càng tốn token và kém chính xác; nên compact ở 30-40% [00:20:42].
- Unipile: Jay không hứa an toàn, nói có thể vi phạm điều khoản Instagram/LinkedIn; Composio không có Hyros [00:30:41, 00:32:47].
- Migrate khỏi ClickFunnels/GoHighLevel/WordPress sang site tự code kèm nhiều gotcha (Cloudflare, checkout render, mất sale) [00:22:39].
- Jay tự nhận chạy nhiều session song song đòi hỏi phải giữ tập trung và một kiểu đầu óc đặc biệt [00:26:30].
- Có một lỗi phụ Claude tìm ra: video cũ chưa được thay trên homepage cũ; Jay chọn bỏ qua [00:16:02].

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:**
  - Vòng `interview` (hỏi tới khi unknown <10%) + review plan bằng model khác trước khi code/chạy: rẻ hơn sửa sau [00:13:49, 00:34:19].
  - Lệnh `/end` + "biến bug thành rule": mỗi session để lại docs/rules, giữ ngữ cảnh business qua nhiều session [00:04:45, 00:35:06].
  - `test improve` bằng Playwright trước khi cho người xem landing page/UI [00:07:34].
  - Landing page theo ngành/avatar từ một offer, giữ bộ rule chung: hợp SEO/outbound cho SaaS có nhiều vertical [00:04:25].
  - Agent xin duyệt qua tin nhắn + link một chạm trước khi đăng nội dung public [00:26:06].
  - Dùng Claude Design cho UI rồi đưa HTML sang Claude Code [00:29:57].
- **Bỏ qua / không hợp:** stack hai Claude Max + ChatGPT $500/tháng và nhiều session song song (đầu tư lớn, chưa chứng minh); sales dashboard + commission cho đội sales (solo không có); Unipile (vi phạm ToS); các "AI systems" gói trả phí (không thấy nội dung).
- **Rủi ro khi chép:** (1) bypass permissions + DB khách thật = rủi ro bảo mật; (2) ads hyper-targeted chưa có kết quả, dễ đốt budget nếu thiếu tracking; (3) agent đăng Reddit bằng tài khoản thật dễ dính cấm/spam, và Jay đăng ở subreddit của chính mình, không giống đi vào cộng đồng người khác; (4) kiến thức đến từ người bán khoá học cộng đồng, ưu tiên khách agency.

## Trích nguyên văn
> "When somebody thinks you're talking directly to them, they're more likely to buy." [00:11:50]
> "It's really easy for me now with my cloud code to spin up hundreds of these landing pages" [00:04:25]
> "if there's more than 10% unknowns, it's actually going to come up with questions and keep asking me questions" [00:13:49]
> "So, I gave it three rounds and it found a lot of holes." [00:34:19]
> "I'm not saying go use this and you'll be safe cuz it's probably against the terms of service for Instagram and LinkedIn." [00:32:47]
