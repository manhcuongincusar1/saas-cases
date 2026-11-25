---
video_id: ZzDRSxx3zgY
channel: marktilbury
speaker: "Mark Tilbury, YouTuber/doanh nhân Anh (Kent, UK), làm thử thách 7 ngày"
title: "I Built A Business From Scratch Only Following Claude's Advice"
date: 2026-11-16
url: https://www.youtube.com/watch?v=ZzDRSxx3zgY
transcript: youtube-other/marktilbury/2026-11-16_i-built-a-business-from-scratch-only-following-claudes-advice/transcript.md
views: 1551334
duration: "27:51"
kind: experiment
business: "Dịch vụ làm ảnh/video quảng cáo bằng AI (Higgsfield) cho doanh nghiệp nhỏ địa phương (tiệm bánh, phòng boxing, nhà nghỉ/khu nhà, tiệm mô hình, xe cổ...). Thử thách 7 ngày, doanh thu $1,047, lợi nhuận $658 (Mark kể có chiếu màn hình). Khách là SMB ở Kent (UK) và Dubai, không phải SaaS."
claude_surface: [claude-ai-chat, connectors-mcp]
functions: [lead-gen-outbound, content-marketing, sales, research]
evidence: partly_shown
bias: "Video giải trí cho 1.5M view, không phải case study sạch. Higgsfield nhắn lại đồng ý tài trợ video (Mark đọc email [00:15:18], không nói rõ có nhận tiền hay không) và mô tả có link giảm giá Higgsfield Black Friday; mô tả có cheat sheet miễn phí (lead magnet). Tiền thưởng $1,000 cho người bình luận để kéo tương tác [00:27:10]. Mark nói video không được Claude tài trợ [00:00:44]. Thời gian bị cắt dựng, nhiều bước 'speed run'."
---

## Tóm tắt
Mark ép mình làm theo Claude 7 ngày: Claude chọn mô hình (làm ảnh/video quảng cáo AI cho SMB), chỉ cách tìm khách, viết 50 email lạnh kèm ảnh mẫu miễn phí, rồi tạo video bằng Higgsfield (nối vào Claude như custom connector). Kết quả: ~50 doanh nghiệp, 4 đồng ý xem video, 3 trả tiền tổng $1,047, chi phí $389, lợi nhuận $658, chưa đạt mục tiêu $1,000. Giá trị chính là chuỗi hỏi Claude từng bước và con số thật, nhưng quy mô nhỏ, một bên tài trợ, khách là SMB offline.

## Setup: cho Claude hiểu business thế nào
- Đặt vai: "You are my boss..." rồi hỏi Claude chọn một AI side hustle; luật: không dùng tên/mặt mình, mọi quyết định lớn do Claude, quay màn hình [00:00:44, 00:01:10].
- Không có CLAUDE.md, skill hay file context dài hạn. Context của mỗi khách = Claude tự đọc website + Instagram khi Mark đưa link [00:07:12].
- Connector: Higgsfield thêm vào Claude qua Customize -> Connectors -> Add custom connector, đặt tên HF, dán link [00:06:50].
- Spreadsheet theo dõi khách do Claude tạo khi Mark yêu cầu "build me a spreadsheet" (định dạng, công cụ cụ thể: không rõ) [00:04:09].
- Danh tính bán hàng: email lập bằng ảnh đại diện AI influencer "Sienna" từ video trước để Mark không lộ danh tính (chỉ phục vụ luật thử thách) [00:10:31].
- Prompt dài (character sheet, style Apple ad) Mark nói sẽ để trong cheat sheet, không đọc nguyên văn trong video [00:17:48, 00:20:41].

## Workflow
| # | Chức năng | Kích hoạt | Input -> Claude làm gì -> Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | strategy | tay (chat) | Hỏi nên chọn side hustle nào -> Claude đề xuất làm ảnh/video quảng cáo cho SMB -> hỏi tiếp lấy kế hoạch 7 ngày | Mark hoài nghi chất lượng, vẫn làm theo | Claude chat | 00:01:10, 00:02:25 |
| 2 | research / lead-gen | tay | Hỏi loại SMB nào dễ trả tiền -> list ngành; hỏi cách tìm -> Google Maps, Instagram, Facebook, bắt đầu từ nơi quen/vừa ghé | Mark tự tìm từng doanh nghiệp rồi thêm vào bảng | Claude chat, Google Maps/IG | 00:03:02, 00:03:27 |
| 3 | ops | tay | "Build me a spreadsheet" -> bảng theo dõi khách | Mark điền khách | Claude -> spreadsheet | 00:04:09 |
| 4 | content (mẫu) | tay | Link website + Instagram từng khách -> Claude nghiên cứu sản phẩm/branding/slogan -> xin phép -> tạo ảnh mẫu qua Higgsfield (7 ảnh, mỗi ảnh một style); làm cho cả 50 doanh nghiệp | Chọn ảnh, đưa link | Claude + Higgsfield connector | 00:07:12, 00:08:21, 00:08:48 |
| 5 | lead-gen outbound | tay | Hỏi cách liên hệ -> Claude: cá nhân hoá, đưa ảnh mẫu tặng không điều kiện, đề nghị làm video và "trả bao nhiêu tuỳ giá trị" -> Claude viết email cho từng khách, cho cả danh sách | Mark gửi (đính ảnh), kiểm tra | Claude chat, email | 00:09:12, 00:09:35, 00:10:52, 00:11:42 |
| 6 | sales | tay | Tiếp nhận 4 reply tích cực trong ~3 ngày | Mark đọc reply, đồng ý | email | 00:13:25, 00:14:12 |
| 7 | content (video) | tay | Mỗi khách: Claude đưa 5 ý tưởng quảng cáo 30-60s -> chọn 1 -> Claude viết script từng cảnh có timestamp -> character sheet -> tạo cảnh và tự ghép video; yêu cầu "cải thiện camera, film look" lần hai | Chọn ý tưởng, chọn nhân vật, nhờ chỉnh | Claude + Higgsfield | 00:16:33, 00:17:01, 00:17:28, 00:18:48 |
| 8 | content (video, style) | tay | Prompt "Apple product commercial" 30-60s cho phòng boxing; Claude lập kế hoạch rồi tạo bản cuối | Gửi bản cuối | Claude + Higgsfield | 00:20:14, 00:20:41 |
| 9 | content (walkthrough) | tay | Mặt bằng + ảnh từng phòng -> video đi thăm căn nhà cho khu nhà | Gửi | Claude + Higgsfield | 00:21:53 |
| 10 | sales (upsell) | sự kiện | Tiệm bánh muốn trả thêm lần nữa: Claude gợi ý chủ đề mới; Mark làm thêm video + vài short | Gửi, nhận tiền | Claude + Higgsfield | 00:24:12, 00:24:33 |

## Marketing: làm cụ thể thế nào
- Chiến thuật chính: "free sample first". Làm trước ảnh quảng cáo AI theo thương hiệu từng khách rồi gửi tặng, kèm email ngắn, cá nhân hoá, không "salesy" (Claude khuyên) [00:09:35].
- Bước 6 của Claude: đề nghị làm cả video, khách xem rồi mới trả bao nhiêu tuỳ ý. Mark không đồng ý (nghĩ nên thu trước) nhưng tuân thủ luật [00:09:35, 00:09:58]. Giá thực nhận: £250 (~$336) cho bakery, $200 cho phòng boxing, $175 cho "Keap Farm" (caption có thể sai; không rõ có phải khu nhà home park hay không) [00:23:50, 00:24:56, 00:25:18].
- Phễu quan sát được: ~50 liên hệ -> phần lớn không trả lời -> 4 đồng ý xem video -> 3 trả tiền (1 không trả lời tới hết hạn) [00:13:27, 00:14:12, 00:25:18].
- Phản hồi tiêu cực có thật: nha sĩ đã có agency; một người yêu cầu xoá khỏi danh sách; một người ghi "We don't want your AI slop" [00:13:48].
- Tín hiệu lặp: Mark nói có thêm 3 doanh nghiệp liên hệ sau khi thử thách kết thúc và phòng boxing giới thiệu thêm một người; Mark mô tả mô hình này "bắt đầu chậm, cộng dồn theo thời gian" (claimed) [00:23:50, 00:26:47].
- Đo lường: chỉ đếm số phản hồi và tiền nhận; không dùng analytics, không thử email A/B.
- Giữ giọng thương hiệu: Claude đọc website/IG khách để dựng ảnh (bao bì, slogan, hình cửa hàng) [00:07:12, 00:07:32]. Mark nói ảnh tái tạo được bao bì và cửa hàng giống thật nhưng là mô tả của Mark, không có kiểm chứng độc lập.

## Prompt / file mẫu được nói rõ
- Prompt mở đầu (đọc nguyên văn một phần): "You are my boss and for the next 7 days, I'm going to do exactly what you tell me", rồi "If you had to pick one AI side hustle for me to start today, what would it be?" [00:01:10].
- Prompt kế hoạch: "give me a full step-by-step plan to get this business up and running and making money within seven days" [00:02:25].
- Prompt ảnh: "generate seven great photos of all products, each in a different style" [00:08:21].
- Prompt video: "Give me 5 ideas for a super cinematic, emotional, 30 to 60 second ad" rồi "write a detailed, time-stamped script for it, shot by shot" [00:16:33, 00:17:01]. Prompt cải thiện: cải thiện camera work, thêm film look cho cảnh cũ, không đổi câu chuyện [00:18:48]. Prompt kiểu Apple: product commercial 30-60s theo phong cách quảng cáo Apple [00:20:41].
- Cheat sheet có prompt đầy đủ ở link trong mô tả (không đọc được trong transcript).

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| ~50 doanh nghiệp | số khách liên hệ (đã tạo ảnh mẫu cho 50) | shown (list trên màn hình, theo lời Mark) | 00:08:48, 00:13:27 |
| 4 đồng ý, 3 trả | tỷ lệ chuyển đổi khoảng 8% sang đồng ý, ~6% trả tiền | shown (Mark mở reply) | 00:14:12, 00:25:18 |
| £250 ~ $336 x2 = $672 | bakery, 2 video | claimed (kể, chưa chiếu chứng từ) | 00:23:50, 00:24:56 |
| $200 + $175 | boxing + farm | claimed | 00:24:56, 00:25:18 |
| $1,047 | tổng doanh thu 7 ngày | claimed | 00:25:38 |
| $20 + $59 + $310 = $389 | Claude Pro + Higgsfield Plus + Ultra | claimed | 00:25:38, 00:26:01 |
| $658 | lợi nhuận | claimed (tính từ trên) | 00:26:26 |
| $500,000/năm, $20-40k/video | thanh niên 22 tuổi (nguồn không rõ) | claimed, nghe nói (Mark dùng "reportedly") | 00:02:25 |
| 1,551,334 view | video | meta.json | - |

## Chỗ hỏng, giới hạn, cảnh báo
- Mục tiêu $1,000 không đạt; sau chi phí chỉ $658 và Mark tự thừa nhận số này không ấn tượng [00:26:26].
- Cold email 50 người: đa số im lặng, vài phản ứng xấu, một yêu cầu gỡ khỏi danh sách [00:13:27, 00:13:48].
- Chất lượng: lần tạo video đầu "hơi phẳng", phải nhờ Claude sửa camera [00:18:48]; hai video cuối mất nhiều thời gian hơn dự kiến, "a fair bit of back and forth" và Mark nghĩ hai video đầu là may mắn [00:21:32].
- Rào cản nhận thức: biết là do AI làm đã đủ khiến một số khách từ chối [00:13:48].
- Chi phí nhảy khi khách đòi video dài: nâng Higgsfield lên gói Ultra $310 [00:26:01].
- Mô hình giá "trả tuỳ tâm" do Claude đề xuất; Mark không đồng tình, khách trả thấp ($175-$336 mỗi video) so với mức $20-40k mà video nhắc [00:02:25, 00:09:35, 00:24:56].
- Danh tính giả (Sienna) chỉ phục vụ luật thử thách, Mark nói bình thường không khuyến nghị dùng ID giả cho kinh doanh [00:10:52].
- Mark không dùng mã giảm giá Higgsfield vì sợ lợi thế mặt/tên và vì "most people" sẽ không có [00:15:38]; nhưng video vẫn gắn Higgsfield (nhắc tài trợ + link mô tả), nên không thuần trung lập.

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:**
  - Cách dùng Claude chat như người dẫn dắt: hỏi từng bước, từng bước ra output cụ thể (list khách, email, script) [00:01:10, 00:03:27, 00:09:12].
  - "Free sample first" + email cá nhân hoá ngắn: với SaaS tương đương là tặng một thứ hữu ích đã làm sẵn cho từng prospect (audit, mockup, bản demo) [00:09:35].
  - Claude đọc website + mạng xã hội của khách để cá nhân hoá, rồi viết cho cả danh sách [00:07:12, 00:11:42].
  - Số liệu phễu thật ở quy mô nhỏ (50 -> 4 -> 3) làm mốc để đặt kỳ vọng với cold outreach.
- **Bỏ qua / không hợp:** dịch vụ làm video cho SMB địa phương, bản chất là agency thu một lần, giá thấp, không phải sản phẩm; mô hình "trả tuỳ tâm"; thiết kế thử thách giải trí.
- **Rủi ro khi chép:** (1) kết quả đến từ video giải trí có tài trợ, mẫu quá nhỏ (3 khách); (2) cold email hàng loạt dễ dính khiếu nại/chặn, video không bàn đến luật gửi mail; (3) lệ thuộc công cụ tạo ảnh/video, chi phí leo thang theo độ dài; (4) quan sát "AI slop" ở khách cho thấy rủi ro uy tín nếu chất lượng không đủ.

## Trích nguyên văn
> "Every single major decision has to come from Claude and I can't override it even if I think it's wrong." [00:00:44]
> "We don't want your AI slop." [00:13:48]
> "it definitely takes a fair bit of back and forth to get everything looking right." [00:21:32]
> "So that's $1,047 USD in seven days." [00:25:38]
> "So our total cost for this challenge were $389 USD, which leaves us with a profit of $658 USD." [00:26:26]
