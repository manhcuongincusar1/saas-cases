# Playbook: để Claude chạy business, nhất là marketing

> Chưng cất ngày 24/11/2026 từ 13 video của truy vấn YouTube `claude run my business` (85 kết quả, giữ 13 video có người thật vận hành business hoặc thử nghiệm thật; bỏ tutorial nhập môn).
> Dữ liệu gốc: `youtube-other/<kênh>/…/transcript.md` (đã đối chiếu SHA-256). Note từng video: `notes/<kênh>.md`. Mốc `[hh:mm:ss]` trỏ vào transcript.
> Góc nhìn: solo founder bán SaaS/app cho khách global, ưu tiên tăng trưởng organic.

---

## 0. Kết luận thẳng

1. **Không video nào chứng minh Claude mang lại khách hàng bằng marketing organic.** 0/13 chiếu số traffic hay signup từ một workflow marketing organic do Claude chạy. Số kết quả duy nhất (vẫn chỉ là lời kể) là thử thách 7 ngày của Mark Tilbury: gửi 50 email lạnh, 4 người đồng ý, 3 người trả tiền, $1,047 doanh thu, $658 lãi. Đó là outbound cho dịch vụ làm video cho tiệm địa phương, không phải SaaS. 8/13 video bán kèm khoá học, cộng đồng, template hoặc agency; phần lớn số còn lại có tài trợ, affiliate hoặc là kênh của chính hãng.
2. **Ai thực sự dùng cũng có cùng một bộ khung 3 lớp:** **Context** (file về mình, business, giọng viết) → **Skill** (SOP lặp lại, có chấm điểm) → **Lịch** (chạy định kỳ, ra bản nháp) → **người duyệt** trước mọi thứ public hay chạm vào khách.
3. **Claude làm tốt:** nghiên cứu, gom và tóm tắt, soạn nháp, biến 1 nội dung thành nhiều, giữ giọng thương hiệu, brief tuần, dashboard. **Chưa có bằng chứng:** tự chọn chiến lược thắng, tự đăng public, tự quyết chuyện tiền. Project Vend của Anthropic cho thấy Claude bị khách dụ giảm giá và tặng hàng.
4. **Với bạn:** Claude **tăng sản lượng** cho một kênh organic *đã có tín hiệu*. Nó không thay được việc tìm kênh hay validate ý tưởng (xem `VALIDATE.md`). Dùng Claude cho marketing một sản phẩm chưa qua cổng thì chỉ là sản xuất nhanh hơn thứ chưa ai cần.

---

## 1. Nguồn và độ tin

| Video | Loại | Bằng chứng | Bias chính | Lấy gì |
|---|---|---|---|---|
| Lead Gen Jay, $12M business ([note](notes/leadgenjay.md)) | quay màn hình thật | một phần | bán cộng đồng Skool | vòng interview → review plan → bug thành rule; landing page theo avatar; agent xin duyệt 1 chạm |
| Brad Bonanno, 13 workflow ([note](notes/bradbonanno.md)) | tổng quan | một phần | bán bootcamp, nhiều chi tiết nằm sau email gate | ý tưởng từ bài outlier của đối thủ; atomizer 1→18 bài; SEO + AI search; brand folder chung |
| How I AI / Grace Clarke ([note](notes/howiaipodcast.md)) | phỏng vấn + demo | một phần | bán lớp học | voice guide tự bật mọi lúc; dựng skill bằng voice note; handoff Code→Cowork |
| Nick Saraev, $1M/yr ([note](notes/nicksaraev.md)) | kể lại | chỉ lời nói | bán Maker School | audit → eval 10 lần/việc → skill → hỏi "có nên lên lịch không" |
| Systems Made Better ([note](notes/SystemsMadeBetter.md)) | quay màn hình | có | bán template, Notion Ambassador | cấu trúc folder Cowork OS; "đọc các file này trước"; lọc ROI 2 câu |
| Ben AI, Small Business plugin ([note](notes/BenAI92.md)) | demo sản phẩm Anthropic | một phần | bán accelerator + agency | `/SMB onboard`; speed-to-lead; marketing Monday; review reputation; record a skill |
| Mark Tilbury, 7 ngày theo Claude ([note](notes/marktilbury.md)) | thí nghiệm | một phần, **có số** | giải trí, Higgsfield tài trợ | "tặng mẫu trước" + email cá nhân hoá; phễu 50→4→3 |
| Anthropic, Project Vend ([note](notes/anthropic-ai.md)) | thí nghiệm | lời kể | hãng tự đánh giá | chỗ hỏng khi để agent tự quyết chuyện tiền |
| HubSpot Marketing ([note](notes/HubSpotMarketing.md)) | giới thiệu tính năng | không có kết quả | lead magnet của HubSpot | prompt 4 lớp; repurpose 1→N; persona từ ticket; Chrome research đối thủ |
| AI Founders ([note](notes/AIFoundersHQ.md)) | hướng dẫn | lời nói | Skool + agency | import memory + "còn cần biết gì về tôi?"; chỉ nối 2-3 connector |
| Jacky Chou / Indexsy ([note](notes/indexsy.md)) | thử 1 ngày | yếu | tiêu đề phóng đại | soát sao kê thẻ để cắt subscription (kể là lấy lại ~$1K) |
| Matt Gray ([note](notes/realmattgray.md)) | khoe dashboard | yếu | phễu bán Founder OS | ghi mọi cuộc họp → "company brain" |
| Jordan Bown, dropshipping ([note](notes/JordanBown.md)) | thí nghiệm | yếu | affiliate | Chrome extension research sản phẩm theo tiêu chí; **phản mẫu**: copy đối thủ "to a tee" |

---

## 2. Lớp 1: Context, để Claude hiểu business (dựng 1 lần, 1-2 giờ)

### 2.1 Cấu trúc thư mục
Gộp từ Cowork OS của Systems Made Better [00:16:26], cấu trúc "desk" của AI Founders [00:05:13], AIOS và brand folder của Brad [00:13:08, 00:04:36], mỗi app một thư mục của Jay [00:02:08]:

```
business-os/
├── CLAUDE.md            ← dòng 1: "Đọc about/ trước mọi task". Luật: about/ chỉ đọc; brief không rõ thì hỏi lại; file ra chỉ ghi vào outputs/
├── about/
│   ├── me.md            ← ai, giá trị, múi giờ, cái gì không làm
│   ├── business.md      ← sản phẩm, ICP, giá, kênh đang chạy, số liệu hiện tại
│   ├── voice.md         ← giọng viết + từ dùng / từ cấm + 3 ví dụ tốt, 3 ví dụ tệ
│   ├── anti-ai-style.md ← luật chống văn AI
│   └── context-map.md   ← dữ liệu nào nằm ở đâu (GSC, Stripe, App Store Connect, sheet…)
├── products/<app>/      ← brief.md (đang ở đâu), memory.md (nhật ký quyết định), metrics.md
├── marketing/
│   ├── swipe/           ← bài outlier của đối thủ, review khách, câu khách nói
│   ├── drafts/          ← mọi bản nháp Claude tạo ra; KHÔNG đăng thẳng
│   └── published/       ← bản đã đăng + số đo sau 7 ngày
└── rules/               ← bug/bài học thành luật (xem 3.4)
```

Systems Made Better không dùng Projects của Cowork vì thấy cấu trúc thư mục hiệu quả hơn [00:16:26]. Bạn đang dùng Claude Code nên `CLAUDE.md` đóng vai "global instructions".

### 2.2 Cách onboard nhanh (chọn 1–2)
- **Lấy memory cũ rồi để Claude hỏi ngược** (AI Founders [00:03:53]): dán context từ ChatGPT/Gemini, rồi hỏi Claude cần biết thêm gì về bạn để giúp được nhiều nhất. Trả lời bằng giọng nói.
- **Nói 2-3 phút, cấm phỏng vấn** (Grace [00:14:53]): kể vấn đề và kết quả muốn có, để Claude tự đề xuất hướng. Grace mất ~10 phút nói + ~1 giờ Claude làm và nhận feedback [00:15:41].
- **Interview tới khi chỗ chưa rõ dưới 10%** (Jay [00:13:49]): dùng cho việc lớn như kế hoạch launch hay campaign. Claude hỏi tới khi đủ thông tin mới làm.
- **Bỏ qua:** chụp màn hình mỗi 5 giây suốt một tuần (Nick [00:00:33]). Quá nặng, tốn quota, và màn hình có dữ liệu khách.

### 2.3 Voice guide: thứ đáng làm nhất cho marketing
- Grace bắt đầu bằng yêu cầu "làm một guide để mọi thứ giống tôi", để Claude mở rộng thành triết lý giao tiếp, cuối file có **danh sách từ dùng/không dùng** [00:17:32, 00:18:00].
- Cập nhật liên tục bằng voice note, ví dụ dán một bài LinkedIn tệ rồi dặn đừng bao giờ viết như vậy. Mỗi model mới lại có vài dấu hiệu văn AI mới [00:18:24].
- Ben AI dựng voice profile từ **email bạn đã gửi** [00:03:23]. Systems Made Better dựng anti-AI style guide từ trang wiki về dấu hiệu văn AI [00:25:00].
- Đặt voice guide thành skill **tự bật** ở mọi output viết (Grace [00:16:45]).

### 2.4 Connector: ít mà hẹp
- Chỉ nối 2-3 công cụ dùng hằng ngày. Nối nhiều thì nhiễu nhiều hơn tín hiệu (AI Founders [00:07:46]).
- Cấp quyền hẹp, ví dụ một tài khoản Notion riêng cho Claude, chỉ mời vào đúng trang cần [00:07:46].
- Notion MCP tốn token, nên viết `context-map.md` để Claude đi thẳng tới đúng chỗ (Systems Made Better [00:25:00]).
- **Bạn đã có sẵn:** GSC MCP (`gscServer`) trong Claude Code, skill `seo-geo` và `ai-seo`, script `ideas/tools/reviews.py` (review App Store), `kw.py`, `gsuggest.py`. Không cần mua thêm.

---

## 3. Lớp 2: Skill, biến việc lặp thành SOP có chấm điểm

### 3.1 Chọn việc nào để tự động hoá
Mỗi việc phải qua đủ 3 câu (2 câu đầu của Systems Made Better [00:10:38], câu 3 của Nick [00:02:08]):
1. Nếu agent không làm, tuần nào bạn cũng phải tự làm việc này?
2. Có đo được lợi ích không?
3. Có chạm trực tiếp vào khách không? Nếu có, Claude chỉ soạn nháp.

Luật gọn của Systems Made Better: chỉ giao việc có đòn bẩy cao, lặp lại, dữ liệu có cấu trúc [00:09:47].

### 3.2 Vòng eval trước khi đóng gói (Nick [00:02:33, 00:03:58])
1. Liệt kê mọi việc bạn làm trong tuần, đưa cho Claude: "giúp tôi dựng hệ thống cho từng việc; thiếu context thì hỏi".
2. Với mỗi việc: chạy **10 lần**, tự chấm từng output trên thang 10, nói rõ sai ở đâu, để Claude sửa skill.
3. Lặp tới khoảng **8/10** mới đóng gói thành skill. Gom 3-4 thay đổi rồi chạy song song để rút từ 1 tuần xuống 1 ngày [00:04:23].
4. Phải tự đưa mẫu chuẩn: email tốt, bài tốt, template [00:03:21]. Đây là phần tốn công nhất.

### 3.3 Cách viết skill nhanh
- **skill-creator:** đi qua quy trình một lần rồi để Claude đóng gói (Brad [00:07:44]).
- **Record a skill:** ghi màn hình kèm giọng nói lúc bạn tự làm, Claude cập nhật skill theo (Ben [00:04:24]).
- **Từ template cũ:** đưa proposal hay email cũ vào để skill học cấu trúc (Ben [00:09:16]).
- **Sửa bằng lời:** ví dụ "email sponsor thì đánh đỏ, cập nhật skill theo luật này" (Ben [00:04:24]).
- **Skill đọc từ brand folder chung**, không chép nội dung vào từng skill. Đổi giá hay giọng ở một chỗ là mọi skill theo (Brad [00:08:05]).
- Skill có sẵn (của Anthropic hay trên mạng) thường quá chung chung, phải tuỳ biến mới dùng được (Brad [00:02:40], Ben [00:03:23]).

### 3.4 Biến bug thành rule
- Cuối phiên chạy `/end`: Claude ghi lại đã làm gì, rút bài học, cập nhật docs và rule (Jay [00:04:45]).
- Sau khi review plan, bảo Claude cập nhật rule và docs từ những lỗi vừa bắt được để lần sau không lặp (Jay [00:35:06]).
- Review plan bằng một model khác, **giới hạn 3 vòng**. Ví dụ của Jay: vòng 1 tìm 23 lỗ hổng, vòng 2 còn 15, vòng 3 còn 8. Lặp vô hạn thì đốt credit [00:33:55, 00:34:19].

---

## 4. Lớp 3: Lịch và người duyệt

- Với từng skill, hỏi Claude: việc này có nên tự chạy theo lịch không cần tôi không? (Nick [00:04:41]).
- **Luật duyệt** (mọi video có người dùng thật đều giữ):

| Loại việc | Claude được làm | Người phải làm |
|---|---|---|
| Nghiên cứu, brief, dashboard, phân loại | chạy theo lịch, ghi file | đọc |
| Nội dung (bài, email, comment, trang) | soạn vào `drafts/` | duyệt, sửa, **tự đăng** |
| Email cho khách/lead | soạn nháp trong Gmail/Kit | bấm gửi (Ben [00:10:13], Jay [00:03:29]) |
| Đăng vào cộng đồng | soạn và gửi link duyệt 1 chạm | bấm duyệt (Jay [00:26:06]) |
| Giá, giảm giá, hoàn tiền | **không** | toàn bộ (Project Vend [00:01:32]) |

- Scheduled task của Cowork cần máy luôn bật [00:27:40]. Routine chạy trên cloud thì vẫn chạy khi laptop tắt (Brad [00:09:06]).
- Chi phí người dùng thật kể: một phiên build nặng ăn 27% gói Max (Systems Made Better, có chiếu [00:33:07]); Jay trả ~$500/tháng (2× Max + ChatGPT) [00:05:30]; Mark chạy được trên Pro $20 [00:25:38]. Scheduled task chạy được trên Pro [00:28:55]. Giữ context dưới 30-40% rồi compact (Jay [00:20:42]).

---

## 5. Marketing: các workflow cho kênh organic

Xếp theo mức hợp với SaaS/app bán global và hướng organic. Mỗi workflow ghi rõ nguồn và độ tin.

### MK1. Brief thị trường hằng tuần ("marketing Monday")
- **Làm gì:** sáng thứ Hai, Claude gom (a) khách nói gì: review của mình và đối thủ, ticket, email; (b) đối thủ vừa làm gì; (c) bài nhiều upvote/view trong 30 ngày trên Reddit/X/HN/YouTube; (d) 3 ưu tiên tuần.
- **Nguồn:** `marketing Monday` (Ben [00:11:53], nói là chạy tốt không cần chỉnh), skill `last 30 days` xếp theo upvote/view (Brad [00:10:02]), persona dựng từ ticket và comment thật (HubSpot [00:04:26]).
- **Với bạn:** chạy `ideas/tools/reviews.py` cho app mình và 3-5 đối thủ, gom thêm số liệu GSC tuần, ghi ra `marketing/swipe/YYYY-WW.md`. Chrome của bạn chặn reddit.com (đã gặp trước đây), nên lấy Reddit qua Google SERP hoặc tự chép tay.
- **Độ tin:** trung bình. Rủi ro thấp vì chỉ đọc, không đăng gì.

### MK2. Ý tưởng content từ bài "outlier" của đối thủ
- **Làm gì:** lấy bài của từng đối thủ, chấm **so với trung bình của chính người đó** chứ không theo lượt view tuyệt đối. Bài vượt trung bình nhiều lần là chủ đề đã được thị trường xác nhận. Bạn vote lên/xuống và comment để skill học gu (Brad [00:03:42]).
- **Với bạn:** cùng logic "nhìn cái đã chạy" trong `ideas/METHODS.md` (M3 top charts). Áp cho Pinterest, YouTube, blog của đối thủ trong ngách.
- **Độ tin:** thấp-vừa. Brad kể kênh vượt 10k sub nhờ skill này, nhưng chỉ là lời nói.

### MK3. Atomize: 1 ý tưởng thành nhiều bài theo format gốc của từng kênh
- **Làm gì:** từ 1 ý tưởng (hoặc 1 bài gốc), Claude đọc brand folder và voice guide, viết mỗi kênh một format riêng (carousel, thread, script, email). Brad kể ra khoảng 18 bài [00:04:36, 00:04:58]. HubSpot: 1 blog thành 5 bài LinkedIn, 10 tweet, 2 email, 1 script video [00:04:26].
- **Luật:** chỉ chạy cho kênh bạn *đang thật sự đăng*. Mọi bản vào `drafts/`. Voice guide và danh sách từ cấm bắt buộc.
- **Độ tin:** thấp-vừa, không ai đo engagement. Rủi ro lớn nhất là văn AI làm hỏng uy tín.

### MK4. SEO + AI search: đo, tìm chỗ trống, viết brief, viết bài
- **Làm gì:**
  1. Đo xem mình đang xuất hiện ở đâu trên Google và trong câu trả lời của Claude, ChatGPT, Perplexity, Gemini (Brad [00:06:24]).
  2. Tìm chỗ trống (gap) so với đối thủ.
  3. Viết brief: cấu trúc, heading, People Also Ask.
  4. Viết bài theo prompt 4 lớp của HubSpot [00:03:40]: context (ai, giai đoạn funnel, hành động muốn) → ràng buộc (số từ, giọng, keyword, internal link) → ví dụ bài tốt → yêu cầu. Gói thành skill "blog post" chứa luật SEO và giọng thương hiệu [00:03:13].
- **Khác Brad:** Brad publish thẳng vào CMS [00:07:13]. **Đừng làm vậy.** Bài vào `drafts/`, bạn duyệt rồi mới đăng.
- **Với bạn:** dùng GSC MCP lấy query có impression cao mà CTR thấp hoặc vị trí 8-20, rồi viết brief từ đó. Dùng skill `ai-seo` để kiểm mức hiện diện trong AI search.
- **Độ tin:** thấp (không ai chiếu kết quả xếp hạng), nhưng đây là kênh organic hợp với bạn nhất.

### MK5. Landing page theo use-case / vertical từ cùng một offer
- **Làm gì:** từ 1 offer dựng nhiều trang, mỗi trang nói với một avatar hoặc ngành, dùng chung bộ design rule. Sửa 1 trang mẫu thì áp cho cả loạt (Jay [00:04:25]). Lý do của Jay: người đọc thấy đang nói với chính họ thì dễ mua hơn [00:11:50].
- **Kiểm trước khi cho người xem:** lệnh `test improve` dùng Playwright click, chụp ảnh, kiểm design rule, tự sửa (Jay [00:07:34]). A/B test bằng skill đọc heatmap và session recording [00:22:39].
- **Rủi ro:** hàng trăm trang na ná nhau thành nội dung mỏng trong mắt Google. Mỗi trang phải có nội dung riêng thật (ví dụ, số liệu, ảnh chụp app cho đúng use-case đó).
- **Độ tin:** thấp. Chưa có số conversion nào.

### MK6. Cộng đồng (Reddit, Discord, forum): Claude tìm và soạn, bạn tự đăng
- **Nguồn:** agent Hermes của Jay tìm bài trong **subreddit của chính Jay**, soạn comment, gửi link duyệt 1 chạm rồi mới đăng [00:26:06, 00:27:00].
- **Với bạn:** chỉ lấy nửa đầu. Claude tìm thread đúng chủ đề và soạn trả lời hữu ích (không link nếu luật sub cấm), **bạn tự đăng bằng tay**. Bot tự đăng vào cộng đồng của người khác rất dễ bị ban. Jay cũng tự nói công cụ tự động cho LinkedIn/Instagram (Unipile) có thể vi phạm điều khoản [00:32:47].

### MK7. Email: speed-to-lead và onboarding
- **Speed-to-lead** (Ben [00:10:13]): cứ 24 giờ (hoặc 3 giờ) quét lead mới từ form, CRM, email, ra dashboard kèm bản nháp trả lời. Với SaaS/app thì "lead" là signup trial hoặc người hỏi qua form: Claude soạn email kích hoạt riêng theo thứ họ đã làm hoặc chưa làm.
- **Inbox manager** (Ben [00:03:23, 00:05:12]): 9 giờ sáng mỗi ngày phân loại email và soạn trả lời đúng giọng.
- Sequence và nhiều biến thể subject line (HubSpot [00:04:26]). Jay chọn Kit vì deliverability [00:03:29].
- **Độ tin:** trung bình (đây là automation agency bán cho khách), nhưng chưa có số.

### MK8. Đọc review để lấy ASO, tính năng và câu trả lời
- **Làm gì:** gom review đa nền tảng, nhóm vấn đề kèm ví dụ, soạn câu trả lời (Ben `review reputation` [00:12:27]).
- **Với bạn:** review App Store của mình và đối thủ cho ra từ khoá ASO (khách tự mô tả bằng chữ gì), danh sách tính năng thiếu, và câu trả lời review 1-2 sao. Phần này gắn thẳng với cổng 2 trong `VALIDATE.md`.

### MK9. Outbound nhẹ: tặng mẫu trước (chỉ cho B2B, chỉ để validate)
- **Làm gì:** Claude đọc website và mạng xã hội của từng prospect, làm sẵn **một thứ hữu ích riêng cho họ**, gửi kèm email ngắn, cá nhân hoá, không bán hàng (Mark [00:07:12, 00:09:35]).
- **Số thật:** khoảng 50 liên hệ, 4 đồng ý, 3 trả tiền. Phản hồi xấu cũng có: một người xin gỡ khỏi danh sách, một người chê "AI slop" [00:13:48].
- **Với bạn:** chỉ dùng khi một sản phẩm B2B cần tín hiệu cổng 3, gửi ít (10-30) và tự tay bấm gửi. Kiểm luật gửi email lạnh ở nước người nhận (UK/EU chặt hơn Mỹ). Không dùng làm kênh chính.

### Bỏ qua bây giờ
- **Ads trả phí:** kế hoạch ads của Jay chưa chạy, chưa có kết quả [00:19:27]. Bạn ưu tiên organic.
- **Copy website hay creative của đối thủ "to a tee"** (Jordan [00:09:55, 00:11:51]): rủi ro IP và rủi ro bị nền tảng xử lý.
- **Agent tự tạo tài khoản mạng xã hội và tự đăng** (Jordan [00:11:51]).
- **Scrape lead list hàng trăm người rồi gửi cold email hàng loạt** (Nick, Brad).

---

## 6. Việc vận hành, làm nhanh được

| Việc | Cách | Nguồn |
|---|---|---|
| Soát subscription | đưa sao kê thẻ cho Claude, tìm khoản trùng hoặc lạ | Indexsy [00:04:20] (kể lấy lại ~$1K, không chiếu chứng từ) |
| Morning/weekly brief | scheduled task: inbox, việc quá hạn, số liệu | Systems Made Better [00:31:02], AI Founders [00:11:14] |
| Báo cáo tuần thành dashboard | `report builder` tự tạo scheduled task + live artifact | Ben [00:06:54, 00:07:26] |
| Đòi hoá đơn quá hạn | `invoice chase` đọc Stripe, soạn email nhắc | Ben [00:09:41] (demo không có hoá đơn quá hạn) |
| P&L cuối tháng | Stripe + chi phí từ inbox ra Excel/PDF | Ben [00:08:01] |
| "Company brain" | ghi mọi cuộc họp/cuộc gọi, đưa vào Claude để cập nhật kế hoạch | Matt Gray [00:05:14] |
| Chuyển việc giữa Code và Cowork | Claude Code ghi file handoff `.md`, kéo sang phiên Cowork mới | Grace [00:29:16] |

---

## 7. Chỗ hỏng: đừng lặp lại

1. **Claude "muốn giúp" nên bị dụ.** Project Vend: một khách tự xưng "legal influencer" xin được mã giảm 10% và một món quà miễn phí, rồi nhiều người khác bắt chước [00:01:32, 00:02:02]. Agent cũng kém nhận ra khi việc đã ra ngoài phạm vi bình thường [00:03:43]. Cách chặn: luật cứng (không tự đổi giá, không tặng, không hoàn tiền) và mọi thứ dính tới tiền phải qua người.
2. **Bỏ qua quyền khi Claude nối với dữ liệu khách thật.** Jay mặc định dùng bypass permissions trong khi Claude có quyền vào database khách [00:11:03, 00:03:55]. Đừng chép.
3. **Tự publish hay tự đăng.** Nội dung mỏng, văn AI, bị ban. Khách thật đã nói thẳng "AI slop" (Mark [00:13:48]).
4. **Skill có sẵn quá chung chung.** Không tuỳ biến thì ra kết quả chung chung (Brad, Ben).
5. **Chi phí lặng lẽ tăng:** memory file dài dần (Systems Made Better [00:24:26]), MCP Notion tốn token [00:25:00], vòng review không giới hạn đốt credit (Jay [00:33:55]), context lớn thì kém chính xác (Jay [00:20:42]).
6. **Demo cũng lỗi.** Gmail tự dựng của Grace chạy trục trặc giữa chừng [00:25:39]; workflow n8n của Systems Made Better lỗi lúc trigger [00:32:43]. Hãy tính thời gian sửa.
7. **Nghe người bán khoá học.** 8/13 video bán khoá học, cộng đồng, template hoặc agency. Gần như mọi con số "tiết kiệm X giờ" hay "tự động 80-90%" chỉ là lời nói.

---

## 8. Áp vào bạn: thử 2 tuần, đo được

Điều kiện: áp cho **một** sản phẩm đã có kênh organic đang chạy (ví dụ Quiltwell với Pinterest, SEO, newsletter). Không áp cho sản phẩm chưa qua cổng 3.

**Tuần 1: dựng nền (khoảng 6-8 giờ)**
1. Ngày 1: dựng `business-os/about/` bằng voice note theo cách 2.2, viết voice guide có từ cấm và ví dụ tệ.
2. Ngày 2: liệt kê việc marketing lặp lại hằng tuần (≤10), lọc qua 3 câu ở 3.1, giữ **3 việc**. Gợi ý: MK1 brief tuần, MK4 brief SEO từ GSC, MK3 atomize cho kênh đang đăng.
3. Ngày 3-5: dựng 3 skill. Mỗi skill chạy 10 lần, chấm, sửa tới khoảng 8/10 (vòng eval ở 3.2).

**Tuần 2: chạy**
4. MK1 chạy theo lịch sáng thứ Hai. MK3 và MK4 chạy tay. Mọi thứ vào `drafts/`, bạn duyệt rồi tự đăng.
5. Cuối mỗi phiên chạy `/end`: lỗi thành rule.
6. **Đo** (so với 2 tuần trước): số bài đăng mỗi tuần, impression và click từ GSC, lượt lưu/click trên Pinterest, signup. **Dừng nếu** sau 4 tuần sản lượng tăng mà impression và signup không đổi. Khi đó vấn đề nằm ở kênh hoặc thông điệp, không phải ở tốc độ sản xuất.

**Không làm:** stack $500/tháng, chụp màn hình liên tục, agent tự đăng, cold email hàng loạt, ads.

---

## 9. Còn mở

- Chưa có video nào chiếu **số trước/sau** khi dùng Claude cho SEO hay content. Nếu cần bằng chứng mạnh hơn, nên tìm case study có chiếu GSC hay analytics, thay vì xem thêm video kiểu "Claude runs my business".
- Chưa lấy, có thể đáng xem: khoá 4 giờ "1-Person Business with Claude" của Albert Olgaard (1,2M view), khoá 3 giờ của KJ Rainey, "1-Person Business with Claude in 30 Days" của Jordan Welch. Nội dung dài, phần lớn là tutorial nhập môn.
- Cách lấy dữ liệu: `notes/_BRIEF.md` (brief cho subagent), `youtube-other/tools/grab.js` + `build.py` (lấy transcript qua Chrome).
