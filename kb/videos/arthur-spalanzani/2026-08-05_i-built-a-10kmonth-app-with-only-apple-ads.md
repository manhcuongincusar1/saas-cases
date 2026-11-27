---
schema: 2
video_id: dbt2Mt1VpLo
channel: arthur-spalanzani
title: "I Built a $10K/Month App With Only Apple Ads"
date: 2026-08-05
url: https://www.youtube.com/watch?v=dbt2Mt1VpLo
transcript: youtube/arthurspalanzani/2026-08-05_i-built-a-10kmonth-app-with-only-apple-ads/transcript.md
kind: founder_case
speakers:
  - {name: Arthur Spalanzani, role: host}
  - {name: Yehonatan, role: founder}
bias: "Podcast 'Tensor' của Arthur, người bán AppSprint (app Mac cho ASO + quản lý Apple Search Ads, đo ROAS theo từ khoá qua RevenueCat/Superwall), PostBack, Grewit, community và tư vấn 1-1; video dẫn link tới các sản phẩm này và chính Arthur nói công cụ của mình giải đúng bài toán 'Apple dashboard không cho thấy doanh thu'. Con số '$10.000 tháng vừa rồi' do Arthur đọc ở phần giới thiệu, không có dashboard hay ảnh chụp; app của Yehonatan không được nêu tên. Khách mời chỉ ra chỗ tìm mình ở newsletter/X."
analyzed: 2026-11-27
cases:
  - id: yehonatan-main-app
    depth: full
    product: "App chính của Yehonatan (không nêu tên; 'plant identification' chỉ là ví dụ minh hoạ trong video, không phải xác nhận đó là app của ông)"
    what: "App di động bán qua App Store, kênh mua khách chính là Apple Search Ads, không viral, không UGC, không TikTok ads"
    type: [mobile-app]
    customer: "Người tìm kiếm trên App Store theo từ khoá nêu đúng nhu cầu; video không nêu nhóm khách cụ thể"
    founder: {who: Yehonatan (khách mời), base: null, technical: null, team: null, background: "Chạy nhiều app; ông tự nói không dùng Meta/TikTok vì không phải người dùng các nền tảng đó"}
    revenue: {amount: 10000, unit: usd, basis: other, note: "Arthur nói ở phần giới thiệu là hơn 10.000 đô trong 'last month' (tháng vừa rồi), không rõ đã trừ phí Apple hay chưa; không có dashboard; 'more than' nên đây là mức tối thiểu", q: "one of his main app just [music] more than $10,000 in the last month", ts: "00:00:00", evidence: claimed}
    pricing: null
    idea_origin: []
    scale_channels: [paid_apple_search]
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
    build: null
  - id: appsprint
    depth: mention
    product: "AppSprint (của Arthur, host)"
    what: "App Mac cho app founder: tìm từ khoá, soi đối thủ, theo dõi thứ hạng theo nước, sửa metadata, quản lý Apple Search Ads, đối chiếu từ khoá với trial/doanh thu qua RevenueCat/Superwall; chính là sản phẩm được quảng cáo trong video"
steps:
  - stage: grow
    ts: "00:01:29"
    case: yehonatan-main-app
    what: "Chọn Apple Search Ads thay vì Meta/TikTok vì 'bắt' người đã có ý định tìm app (đặt giá thầu cho từ khoá), và vì ông không phải người dùng Meta/TikTok."
    tactic: g6-paid-ads
    tool: "Apple Search Ads"
    tactic_note: "chạy từ đầu bằng tìm kiếm trả tiền, không làm organic trước"
  - stage: grow
    ts: "00:03:02"
    case: yehonatan-main-app
    what: "Dựng cả phễu quanh một search intent đã chọn: icon, tên app và screenshot đều nói đúng cụm từ khoá đang đặt giá thầu (đặt chính từ khoá nhiều impression nhất vào screenshot) để chuyển đổi tốt hơn, CPI thấp hơn trước khi có kết quả."
    tactic: g2-aso-seo-organic
    tactic_note: "chỉnh trang sản phẩm theo từ khoá đang mua quảng cáo; ông nói chính điều này giúp có lãi nhờ CPI thấp"
  - stage: grow
    ts: "00:06:05"
    case: yehonatan-main-app
    what: "Không bắt đầu ở Mỹ (nước đắt nhất, ai cũng cạnh tranh); với ngân sách nhỏ thì thử các nước tier 2 và tier 3 trước, đọc danh sách ~91 nước Apple hỗ trợ (có thể nhờ GPT chọn), chọn vài nước rồi đi, và localize/duyệt bản dịch trước khi đăng."
    tactic: g6-paid-ads
    tactic_note: "thử nước rẻ hơn thị trường tier 1 trước; localize trước khi chạy"
  - stage: grow
    ts: "00:07:00"
    case: yehonatan-main-app
    what: "So chi tiêu với doanh thu theo từng từ khoá: không giữ từ khoá lỗ chờ 'sẽ có lãi'; ROAS khoảng 0,5 thì chỉnh bid, 0 đơn mà tiêu nhiều thì tắt hẳn; từ khoá thắng thì xem tap-through, conversion và impression share, tăng bid từ từ khi impression share thấp."
    tactic: g8-funnel-measurement
    tactic_note: "cắt/scale từ khoá theo ROAS"
    threshold: "conversion tap→install dưới 80% còn có thể cải thiện; impression share ~50% thì tăng bid dần"
  - stage: grow
    ts: "00:09:13"
    case: yehonatan-main-app
    what: "Theo dõi ROAS theo từ khoá bằng cách nối dữ liệu quảng cáo với trial/doanh thu từ RevenueCat hoặc Superwall, vì dashboard Apple Ads không thấy doanh thu (phần này do Arthur nói, cùng lời giới thiệu công cụ của chính Arthur)."
    tactic: g8-funnel-measurement
    tool: "RevenueCat / Superwall"
  - stage: grow
    ts: "00:10:56"
    case: yehonatan-main-app
    what: "Dựng danh sách từ khoá bằng AI (GPT/Claude), trộn từ khoá ngắn (rẻ hơn) và dài (thường rẻ nhất vì ít người nhắm), chỉ chạy Search Results, đặt exact match, mỗi campaign một nước, tên campaign theo 'app + nước', ngân sách ví dụ 20 đô/ngày."
    tactic: g6-paid-ads
    tool: "GPT / Claude để lên danh sách từ khoá"
    cost: "ví dụ 20 đô/ngày"
    tactic_note: "một nước một campaign để đọc được dữ liệu"
  - stage: grow
    ts: "00:12:47"
    case: yehonatan-main-app
    what: "Bid khởi đầu thấp hơn gợi ý của Apple khoảng 30% (gợi ý 1,4 đô thì đặt 1 đô), không bật Search Match, chỉ nhắm iPhone, new users, không chỉnh nhân khẩu/lịch/vị trí trừ khi đã có dữ liệu từ Meta/TikTok."
    tactic: g6-paid-ads
    threshold: "bid bắt đầu thấp hơn gợi ý khoảng 30%"
  - stage: grow
    ts: "00:17:07"
    case: yehonatan-main-app
    what: "Quản lý bid: mỗi lần tăng 50 cent kể cả từ khoá thắng, đợi 3–4 ngày xem biểu đồ impression; bid tối đa trên 3 đô thì bỏ sang từ khoá khác."
    tactic: g6-paid-ads
    threshold: "tăng 0,5 đô mỗi lần, trần khoảng 3 đô, đợi 3–4 ngày giữa các thay đổi"
quotes:
  - {ts: "00:01:49", who: Yehonatan, stage: grow, theme: [], text: "ASA it's like capturing [music] an existing intent. People already searching for your app.", vi: "Apple Search Ads là bắt lấy ý định có sẵn: người ta đã đang tìm app của bạn."}
  - {ts: "00:07:00", who: Yehonatan, stage: grow, theme: [], text: "Don't keep never keep keywords that losing money with the hope that someday they will just [music] turn profitable.", vi: "Đừng bao giờ giữ từ khoá đang lỗ với hy vọng một ngày nào đó nó sẽ có lãi."}
  - {ts: "00:07:31", who: Yehonatan, stage: grow, theme: [], text: "This is how I burned maybe more than 10 grand in ASA.", vi: "Chính vì giữ từ khoá lỗ mà ông đã đốt có lẽ hơn 10 nghìn đô vào Apple Search Ads."}
  - {ts: "00:08:34", who: Yehonatan, stage: grow, theme: [], text: "improving the conversion rate is like it's free money.", vi: "Cải thiện tỷ lệ chuyển đổi gần như là tiền miễn phí."}
  - {ts: "00:13:36", who: Yehonatan, stage: grow, theme: [], text: "Search match the oldest rule in the book. You never turn it turn it on.", vi: "Search Match: luật cũ nhất, không bao giờ bật."}
rules:
  - {ts: "00:09:13", who: Arthur Spalanzani, stage: grow, theme: [], text: "in the end the only reason why you're spending money on Apple ads is to get money back. So you need to track it.", vi: "Cuối cùng, lý do duy nhất để tiêu tiền vào Apple Ads là để thu tiền về, nên phải theo dõi doanh thu.", evidence: opinion}
numbers:
  - {ts: "00:00:00", metric: "doanh thu 'tháng vừa rồi' của một app chính (Arthur nói, mức tối thiểu)", value: 10000, unit: usd, evidence: claimed}
  - {ts: "00:02:08", metric: "ngân sách thử để tìm từ khoá thắng, ngách cạnh tranh (cận dưới)", value: 200, unit: usd, evidence: claimed}
  - {ts: "00:02:08", metric: "ngân sách thử để tìm từ khoá thắng, ngách cạnh tranh (cận trên)", value: 500, unit: usd, evidence: claimed}
  - {ts: "00:02:33", metric: "ngân sách thử, ngách ít cạnh tranh (cận dưới)", value: 100, unit: usd, evidence: claimed}
  - {ts: "00:02:33", metric: "ngân sách thử, ngách ít cạnh tranh (cận trên)", value: 300, unit: usd, evidence: claimed}
  - {ts: "00:07:31", metric: "số tiền ông nói đã đốt vào Apple Search Ads do giữ từ khoá lỗ ('maybe more than 10 grand')", value: 10000, unit: usd, evidence: claimed}
  - {ts: "00:08:34", metric: "ngưỡng conversion tap→install dưới mức này còn cải thiện được", value: 80, unit: percent, evidence: claimed}
  - {ts: "00:12:02", metric: "ngân sách/ngày ví dụ cho một campaign", value: 20, unit: usd_per_day, evidence: claimed}
  - {ts: "00:12:47", metric: "bid khởi đầu thấp hơn gợi ý của Apple", value: 30, unit: percent, evidence: claimed}
  - {ts: "00:17:07", metric: "mỗi lần tăng bid", value: 0.5, unit: usd, evidence: claimed}
  - {ts: "00:18:03", metric: "số ngày chờ tối đa giữa hai thay đổi", value: 4, unit: days, evidence: claimed}
frameworks: [funnel-message-consistency]
idea_patterns: []
---

## Một câu

Arthur Spalanzani phỏng vấn Yehonatan, người nói một app chính của ông đạt hơn 10.000 đô tháng vừa rồi chỉ bằng Apple Search Ads, rồi cùng cầu chỉ bước đi lập campaign đầu tiên với 100–500 đô: chọn nước tier 2/3, exact match, một nước một campaign, bid thấp hơn gợi ý 30%, cắt từ khoá lỗ theo ROAS.

## Bài học cho tôi

- Ông dựng icon, tên app và screenshot quanh đúng cụm từ khoá đang đặt giá thầu, vì ông nói cải thiện chuyển đổi làm CPI thấp và là cái làm ông có lãi (`00:03:02`).
- Quy tắc cắt lỗ cụ thể: từ khoá không có đơn mà tiêu nhiều thì tắt; ROAS khoảng 0,5 thì thử chỉnh bid; ông nói chính việc giữ từ khoá lỗ đã làm ông mất hơn 10 nghìn đô (`00:07:00`).

## Đừng tin vội

- Người dẫn bán AppSprint, PostBack, Grewit, community và tư vấn 1-1 (xem mô tả video); nửa video giải bài toán 'Apple dashboard thiếu doanh thu', đúng chỗ công cụ của Arthur lấp. Đây là nội dung kéo khách cho phễu công cụ/ASO.
- 'Hơn 10.000 đô tháng vừa rồi' do Arthur đọc ở phần giới thiệu, không dashboard, không ảnh chụp, không tên app, không nêu doanh thu hay lợi nhuận sau chi phí quảng cáo và phí Apple. Video không cho biết chi phí quảng cáo so với doanh thu của chính app đó.
- Không nêu app là app gì, bán cho ai, giá bao nhiêu, bao lâu mới có lãi, hay ROAS thực tế. 'Plant identification' trong video chỉ là ví dụ, không được ghi là app của ông.
- Survivor bias: người đã tiêu hơn 10 nghìn đô để học luật, và con số '100–500 đô là đủ tìm từ khoá thắng' là ý kiến, không có dữ liệu nhiều app. Ngưỡng 3 đô, 80%, 30% đều là kinh nghiệm cá nhân.
- Lời khuyên bắt đầu ở nước tier 2/3 vì CPI rẻ, nhưng nhóm khách trả giá cao (Mỹ, EU, UK, Úc...) nằm đúng ở tier 1: nên xem đây là cách thử rẻ, chưa chắc nhóm khách đó có tiền với sản phẩm của bạn. Video không nói số liệu doanh thu/khách ở các nước tier 3.
- Nếu phải tính theo mục tiêu thị trường trả cao, nhớ rằng chính ông gọi US/Canada/Úc/NZ/UK là nơi cài đặt đắt nhất, và khuyên người mới không bắt đầu ở đó.
