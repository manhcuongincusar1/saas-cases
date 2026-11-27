---
schema: 2
video_id: f14ZhFcrfnA
channel: arthur-spalanzani
title: "My second app made $2,443 last month (my ASO playbook)"
date: 2026-03-19
url: https://www.youtube.com/watch?v=f14ZhFcrfnA
transcript: youtube/arthurspalanzani/2026-03-19_my-second-app-made-2443-last-month-my-aso-playbook/transcript.md
kind: founder_case
speakers:
  - {name: Arthur Spalanzani, role: founder}
bias: "Video là hướng dẫn ASO dẫn thẳng tới sản phẩm của chính chủ kênh: công cụ AppSprint ASO (link trong mô tả, được demo gần suốt video), cộng đồng builder (nói 'we are 50 right now'), gọi 1-1, newsletter. Doanh thu $2.400 là lời Arthur, nêu theo cửa sổ 28 ngày, không nói là doanh thu gộp hay đã trừ Apple, và không thấy lợi nhuận. Tiêu đề ghi $2,443, lời nói ghi $2,400."
analyzed: 2026-11-27
cases:
  - id: vers-bible-app
    depth: full
    product: "Vers: app Bible/cầu nguyện, app thứ hai của Arthur (là app được kể ở video 72 giờ)"
    what: "App Bible iOS; video này dùng nó làm ví dụ cho quy trình ASO: chọn từ khoá theo quốc gia, bản địa hoá, screenshot, Apple Ads"
    type: [mobile-app]
    customer: "Người dùng App Store tìm Bible/prayer; trial đến nhiều từ Brazil, có cả Hàn Quốc"
    founder: {who: "Arthur Spalanzani, indie dev app iOS", base: "Pháp (video 1 nêu)", technical: true, team: "một mình, có cộng đồng builder", background: "đang xây portfolio năm app, tất cả đều có doanh thu theo lời ông"}
    revenue: {amount: 2400, unit: usd, basis: last_28_days, note: "doanh thu 28 ngày theo RevenueCat; tiêu đề ghi $2,443; Arthur nói miệng, MRR 'đang nhích lên', hơn 40 trial đang chạy", q: "in the last 28 days we've made $2,400", ts: "00:00:00", evidence: claimed}
    pricing: null
    idea_origin: []
    scale_channels: [app_store_search, paid_apple_search]
    community_at_discovery: null
    demand_signal: null
    prior_failures: null
    unfair_advantage: []
    time_to_revenue:
      first_dollar: null
      to_1k_mrr: null
      to_10k_mrr: null
      to_current: null
    first_users: []
    build:
      {time: "3 ngày", cut: [], q: "It was a 3-day building process which was really fast.", ts: "00:00:00"}
  - id: instagram-views-app
    depth: mention
    product: "Một app khác trong portfolio (không nêu tên)"
    what: "Arthur nói đang tạo hàng trăm nghìn view mỗi ngày trên Instagram cho app này, hẹn nói ở video sau"
    revenue: null
    scale_channels: [instagram_reels]
steps:
  - stage: grow
    ts: "00:03:22"
    case: vers-bible-app
    what: "Thêm các locale trên App Store (Tây Ban Nha, Bồ Đào Nha, Romania, Ba Lan...): dịch title, subtitle và cả screenshot cho từng locale, vì Apple lấy từ khoá từ chữ trong screenshot."
    tactic: g2-aso-seo-organic
    tactic_note: "bản địa hoá toàn bộ trang store, gồm chữ trong screenshot"
  - stage: grow
    ts: "00:05:40"
    case: vers-bible-app
    what: "Chọn quốc gia: ở Mỹ popularity và difficulty đều rất cao; Arthur tra online thị trường lớn của app Bible, ra Brazil, rồi thấy difficulty thấp hơn nhiều với popularity vẫn tốt."
    tactic: g2-aso-seo-organic
    tool: "AppSprint ASO (hoặc Astro, AppFigures)"
    threshold: "difficulty < 50, nếu không 'it's dead' nếu không có ads hay traffic ngoài"
    tactic_note: "chọn thị trường bằng popularity/difficulty và ước tính doanh thu của top app trên từ khoá"
  - stage: grow
    ts: "00:06:37"
    case: vers-bible-app
    what: "Bản địa hoá từ khoá sang tiếng Bồ Đào Nha cho Brazil (dạng số ít, không dạng số nhiều vì App Store tự ghép), dùng công cụ gợi ý từ khoá để mở rộng."
    tactic: g2-aso-seo-organic
    tactic_note: "từ khoá theo ngôn ngữ từng nước"
  - stage: grow
    ts: "00:07:44"
    case: vers-bible-app
    what: "Điền metadata theo thứ tự: từ khoá tốt nhất ở đầu title, từ khoá tốt thứ hai ở subtitle, phần còn lại ở keyword field; chỉ giữ từ khoá thật cụ thể (từ khoá rộng thì dễ bị review xấu); không lặp một từ ở hai trường."
    tactic: g2-aso-seo-organic
  - stage: grow
    ts: "00:09:40"
    case: vers-bible-app
    what: "Mẹo 'US matrix': ngoài locale US còn có chín locale khác; điền từ khoá tiếng Anh vào các locale đó (ví dụ locale Nga) để kéo thứ hạng ở Mỹ."
    tactic: g2-aso-seo-organic
    tactic_note: "dùng các locale phụ làm chỗ chứa thêm từ khoá tiếng Anh cho thị trường Mỹ"
  - stage: grow
    ts: "00:10:49"
    case: vers-bible-app
    what: "Ra mắt chỉ với hai ba locale, rồi thêm locale theo dữ liệu: bản đầu bằng tiếng Anh, thấy vài trial từ Hàn Quốc nên thêm tiếng Hàn. Sau đó đổi một từ khoá subtitle và xem tác động để A/B test."
    tactic: g2-aso-seo-organic
    tactic_note: "mở locale theo nơi trial thật đến"
  - stage: grow
    ts: "00:12:22"
    case: vers-bible-app
    what: "Đo tỷ lệ chuyển đổi screenshot trong tab Analytics (dưới 10% thì phải sửa) và A/B test icon, screenshot bằng Product Page Optimization; riêng Arthur đã thử các icon khác nhau."
    tactic: g8-funnel-measurement
    tool: "Product Page Optimization (App Store Connect)"
    threshold: "tỷ lệ chuyển đổi < 10% thì sửa"
  - stage: grow
    ts: "00:13:44"
    case: vers-bible-app
    what: "Apple Search Ads: nhận $100 credit; chạy campaign discovery nhắm từ khoá rộng (chính các từ khoá đã chọn cho trang store), sau một tuần chọn từ khoá tốt nhất lập campaign exact. Nếu ads không tiêu tiền thì chờ 24-48 giờ rồi nâng CPA mục tiêu 10-20% mỗi ngày."
    tactic: g6-paid-ads
    tool: "Apple Search Ads"
    cost: "$100 credit miễn phí khi đăng ký"
    tactic_note: "dùng ads để thử từ khoá và screenshot, sau khi ASO cơ bản xong"
  - stage: grow
    ts: "00:14:54"
    case: vers-bible-app
    what: "Đọc tỷ lệ chuyển đổi của campaign (của ông 70%); dưới 50% thì hoặc từ khoá sai hoặc, thường gặp hơn, screenshot kém."
    tactic: g8-funnel-measurement
    threshold: "conversion rate < 50% là có vấn đề"
quotes:
  - {ts: "00:05:40", who: Arthur Spalanzani, stage: find-idea, theme: [revenue-first], text: "we want to make revenue, not to have vanity metrics like 20,000 downloads, but no revenue.", vi: "Ta muốn có doanh thu, không phải chỉ số hão như 20.000 lượt tải mà không có doanh thu."}
  - {ts: "00:10:49", who: Arthur Spalanzani, stage: launch, theme: [ship-ugly, action-over-research], text: "I highly recommend you to launch your app first and then try to iterate based based on what you've built and feedback you got.", vi: "Tôi khuyên ra mắt app trước rồi lặp theo thứ đã build và phản hồi nhận được."}
  - {ts: "00:10:49", who: Arthur Spalanzani, stage: grow, theme: [persistence], text: "ASO is just a marathon.", vi: "ASO chỉ là một cuộc chạy marathon."}
  - {ts: "00:12:22", who: Arthur Spalanzani, stage: grow, theme: [], text: "always test try to always get data get feedback because only your users will tell you if that works or not", vi: "Luôn test, luôn lấy dữ liệu và phản hồi, vì chỉ người dùng mới nói được cái gì có tác dụng."}
  - {ts: "00:13:10", who: Arthur Spalanzani, stage: grow, theme: [], text: "Apple Search Ads is just a way to cheat your rankings.", vi: "Apple Search Ads chỉ là cách 'lách' thứ hạng."}
  - {ts: "00:17:06", who: Arthur Spalanzani, stage: grow, theme: [persistence], text: "That's just a super long game. You need to wait to iterate to try different things.", vi: "Đây chỉ là một cuộc chơi rất dài. Phải chờ, lặp, thử nhiều thứ."}
rules: []
numbers:
  - {ts: "00:00:00", metric: "doanh thu 28 ngày của app Bible theo RevenueCat (tiêu đề ghi 2.443)", value: 2400, unit: usd, evidence: claimed}
  - {ts: "00:00:48", metric: "số trial đang chạy của app Bible", value: 40, unit: count, evidence: claimed}
  - {ts: "00:01:03", metric: "số app trong portfolio, tất cả có doanh thu theo lời Arthur", value: 5, unit: count, evidence: claimed}
  - {ts: "00:12:22", metric: "ngưỡng tỷ lệ chuyển đổi screenshot cần sửa", value: 10, unit: percent, evidence: opinion}
  - {ts: "00:14:54", metric: "tỷ lệ chuyển đổi của Apple Search Ads campaign", value: 70, unit: percent, evidence: claimed}
  - {ts: "00:15:53", metric: "lượt tải khi nhận được App Store boost 3 ngày (nói là mức điển hình)", value: 300, unit: downloads, evidence: claimed}
  - {ts: "00:17:06", metric: "số thành viên cộng đồng của Arthur", value: 50, unit: users, evidence: claimed}
frameworks: [aso-keyword-gap-before-build]
idea_patterns: []
---

## Một câu

Arthur Spalanzani dùng app Bible của mình (nói miệng $2.400 doanh thu trong 28 ngày) làm ví dụ cho quy trình ASO: chọn quốc gia theo difficulty thấp, bản địa hoá title, subtitle, screenshot, thêm locale theo dữ liệu trial thật, rồi dùng Apple Search Ads để thử từ khoá.

## Bài học cho tôi

- Chọn thị trường chứ không chỉ chọn từ khoá: ở Mỹ difficulty trên 50 thì 'dead' nếu không có ads; Arthur chuyển sang Brazil (difficulty thấp hơn, popularity vẫn tốt) và viết từ khoá bằng tiếng Bồ Đào Nha, rồi thêm locale mới khi thấy trial từ nước đó, như Hàn Quốc (`00:05:40`, `00:10:49`).
- Thứ tự ông khuyên: ASO cơ bản và screenshot xong trước, rồi mới dùng $100 credit Apple Ads để thử từ khoá và screenshot; conversion dưới 50% thì nghi screenshot trước (`00:14:54`).

## Đừng tin vội

- Phễu bán công cụ: nhiều phút là demo AppSprint ASO (do chủ kênh làm cùng cộng đồng), kèm link cộng đồng, gọi 1-1, newsletter. Ông bảo cứ giữ công cụ ASO cũ nếu đã quen, nhưng liền sau đó mời tải công cụ của mình.
- $2.400 là lời nói miệng, theo cửa sổ 28 ngày; transcript không cho biết ông có mở dashboard RevenueCat trên màn hình hay không, nên ghi là claimed. Không rõ doanh thu gộp hay sau phí Apple, không có chi phí (Apple Ads, thời gian), nên không biết lợi nhuận. 40 trial 'đang chạy' chưa phải khách trả tiền.
- Video không chỉ ra phần nào của $2.400 đến từ ASO organic, từ Apple Ads hay từ nguồn khác (ví dụ nội dung YouTube của chính ông). Ông có kênh và cộng đồng, nên không thể tách. Trial 'nhiều ở Brazil' chưa kèm số tiền: thị trường sức mua thấp.
- Survivor bias: đây là app thứ hai trong chuỗi của một người đã làm ASO nhiều lần; app tương tự của người mới thường không có boost. Chính ông nói boost 3 ngày (khoảng 300 tải, 15-30 trial) 'harder and harder' và có thể trượt dù làm hoàn hảo.
- Thông tin ngưỡng (difficulty dưới 50, tỷ lệ chuyển đổi screenshot dưới 10%, conversion ads dưới 50%) là kinh nghiệm cá nhân của Arthur, không kèm dữ liệu đối chứng. 'US matrix' là mẹo nêu miệng, không có số cho thấy nó hiệu quả.
- Ngách Bible/cầu nguyện có nhiều app lớn và tiền thật (ông nói từ khoá 'Bible' rất khó vì 'lots of money there'), nên khó cho người mới bám từ khoá chính.
