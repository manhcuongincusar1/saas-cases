---
schema: 2
video_id: VIjWSaddAAg
channel: arthur-spalanzani
title: "Building the tool that makes YOUR app RANK"
date: 2026-03-30
url: https://www.youtube.com/watch?v=VIjWSaddAAg
transcript: youtube/arthurspalanzani/2026-03-30_building-the-tool-that-makes-your-app-rank/transcript.md
kind: founder_case
speakers:
  - {name: Arthur Spalanzani, role: founder}
bias: "Đây là nhật ký build 2 ngày của chính sản phẩm Arthur bán (AppSprint, ASO tool cho Mac): link trong mô tả là trang bán/dùng thử, kèm cộng đồng app founder, gọi 1-1 và newsletter của ông. Con số 'trial' (120, 122, 156) là lượt dùng thử miễn phí chứ không phải tiền; doanh thu của AppSprint không được nêu, chỉ có một khách Pro chuyển từ trial. Số €50/ngày của thành viên cộng đồng là lời kể lại, chưa có ảnh chụp (Arthur nói 'I will put a screenshot somewhere')."
analyzed: 2026-11-27
cases:
  - id: appsprint-aso-mac
    depth: full
    product: "AppSprint ASO: app Mac giúp dev tìm từ khoá App Store, xem đối thủ (lượt tải, doanh thu ước tính, screenshot, từ khoá đang xếp hạng), bản đồ xếp hạng theo quốc gia"
    what: "Công cụ ASO cho app founder: tìm từ khoá (độ phổ biến/độ khó), phân tích đối thủ và ngách, xếp hạng từ khoá, sửa trang App Store từng ngôn ngữ, bản địa hoá giá theo sức mua, tạo/quản lý Apple Ads; video này build tab Competitors (thông tin đối thủ, bản đồ xếp hạng theo nước, app tương tự)"
    type: [mac-app]
    customer: "Dev/founder app iOS cần ASO; có gói Solo và Pro, có dùng thử miễn phí"
    founder: {who: "Arthur Spalanzani, indie dev app", base: null, technical: true, team: "một mình (Claude Code hỗ trợ)", background: "chạy doanh nghiệp tên Tap and Swipe; công cụ mang tên AppSprint"}
    revenue: null
    pricing: "Có gói Solo và Pro, bản dùng thử; video không nêu giá"
    idea_origin: []
    scale_channels: [youtube_founder, seo]
    community_at_discovery: null
    demand_signal: null
    prior_failures: null
    unfair_advantage:
      - {value: existing_audience, what: "có cộng đồng app founder (kênh riêng để gửi bản cập nhật và nhận phản hồi) từ trước video này", q: "I'm very lucky to have the community with people willing to give me feedbacks", ts: "00:17:07"}
      - {value: technical_skill, what: "tự build và triển khai app Mac, API, hạ tầng", q: "I'm deep in the building phase", ts: "00:06:23"}
    time_to_revenue:
      first_dollar: null
      to_1k_mrr: null
      to_10k_mrr: null
      to_current: null
    first_users:
      - {channel: youtube_founder, what: "video YouTube trước đó (đăng 19/3) về ASO kèm giới thiệu công cụ; sau 4 ngày có 122 trial; Arthur nói không rõ traffic đến từ đâu", q: "I got more than 120 trials on the tool, which is really good traction", ts: "00:00:00"}
      - {channel: x_organic, what: "tài khoản Expo đăng lại video trên X", q: "even Expo reposted my video on X, which was insane", ts: "00:00:00"}
    build:
      {time: "2 ngày dành riêng để cải tiến app và thêm tính năng (đây là đợt cập nhật, không phải thời gian build ban đầu)", cut: [], q: "I want to dedicate the next two days to improve the app also ship new features", ts: "00:00:00"}
  - id: community-member-ai-credits-app
    depth: mention
    product: "App AI bán theo credit của một thành viên cộng đồng AppSprint (không nêu tên)"
    what: "Thành viên cộng đồng làm ASO trong các group call và lặp lại onboarding và paywall, theo Arthur mất gần hai tháng để lên €50/ngày"
    revenue: {amount: 50, unit: eur, basis: other, note: "50 EUR mỗi NGÀY (không phải tháng); Arthur kể lại, chưa kèm ảnh chụp", q: "he reached €50 per day on his app", ts: "00:09:51", evidence: claimed}
    scale_channels: [app_store_search]
steps:
  - stage: grow
    ts: "00:00:00"
    case: appsprint-aso-mac
    what: "Video YouTube trước (về ASO, có giới thiệu công cụ) kéo hơn 120 lượt dùng thử trong vài ngày; Arthur nói không biết traffic đến từ đâu."
    tactic: g3-organic-content-formats
    tactic_note: "founder-led content trên YouTube về chủ đề ASO, công cụ là sản phẩm phụ trong video"
  - stage: build
    ts: "00:02:02"
    case: appsprint-aso-mac
    what: "Vì Vercel giới hạn 1 triệu edge request mỗi tháng, chuyển frontend và backend sang Coolify tự host trên server Oracle Cloud; mua tên miền riêng appsprint.app cho landing page."
    tool: "Coolify, Oracle Cloud, Claude Code"
  - stage: grow
    ts: "00:05:08"
    case: appsprint-aso-mac
    what: "Thêm blog vào website, viết 3 bài trả lời các câu hỏi liên quan ngách, kèm ảnh làm trên Canva, cài Google Search Console; Arthur gọi đây là thí nghiệm đầu tiên về SEO và chưa có số liệu."
    tactic: g2-aso-seo-organic
    tool: "Google Search Console, Canva"
    tactic_note: "3 bài blog là thí nghiệm, chưa có kết quả"
  - stage: grow
    ts: "00:06:23"
    case: appsprint-aso-mac
    what: "Nhờ Claude Code dựng dashboard đo số request và tình trạng API trong 24 giờ qua (gần 15.000 request); trước đó chỉ có Sentry cho crash, không biết người dùng dùng thế nào."
    tactic: g8-funnel-measurement
    tool: "Claude Code, Sentry"
    tactic_note: "đo mức dùng API, chưa đo phễu trial sang trả tiền"
  - stage: retain
    ts: "00:07:32"
    case: appsprint-aso-mac
    what: "Một khách nâng từ Solo lên Pro nhưng app không cập nhật vì lỗi backend, và email gửi đi không trả lời được vì chưa nối hộp thư; Arthur sửa lỗi và trả lời ngay. Đây là khách Pro đầu tiên chuyển từ trial."
    tactic: g5-retention
    tactic_note: "hỗ trợ khách trả tiền nhanh để khỏi mất khách"
  - stage: build
    ts: "00:10:37"
    case: appsprint-aso-mac
    what: "Làm tab Competitors cho bất kỳ app nào (lượt tải và doanh thu ước tính, screenshot, tiêu đề, subtitle, bản đồ xếp hạng theo nước, app tương tự theo từ khoá chung); lý do là tính năng tương tự của Astro cho từ khoá quá chung chung."
  - stage: validate
    ts: "00:15:42"
    case: appsprint-aso-mac
    what: "Gửi từng bản cập nhật nhỏ vào kênh riêng của app trong cộng đồng để nhận ý kiến thích/ghét, thay vì build thật nhiều tính năng trước; một phản hồi khiến ông thêm hộp thoại kéo app vào thư mục Applications để cập nhật chạy được."
    tactic: s10-customer-interviews
    tactic_note: "sau launch, qua kênh chat trong cộng đồng"
quotes:
  - {ts: "00:15:42", who: Arthur Spalanzani, stage: build, theme: [builder-trap], text: "I don't like to build too much without feedbacks.", vi: "Tôi không thích build quá nhiều khi chưa có phản hồi."}
  - {ts: "00:16:19", who: Arthur Spalanzani, stage: validate, theme: [learn-from-others], text: "you're not your users you're not paying for your product so you need to have some feedbacks", vi: "Bạn không phải người dùng của mình và bạn không trả tiền cho sản phẩm, nên cần có phản hồi."}
  - {ts: "00:08:19", who: Arthur Spalanzani, stage: retain, theme: [], text: "I think it's really important to have very good customer support.", vi: "Tôi nghĩ hỗ trợ khách thật tốt là rất quan trọng."}
  - {ts: "00:09:51", who: Arthur Spalanzani, stage: grow, theme: [persistence], text: "You just need to work and iterate a lot. It's a very long process.", vi: "Chỉ cần làm và lặp lại thật nhiều. Đây là quá trình rất dài."}
rules: []
numbers:
  - {ts: "00:00:00", metric: "lượt dùng thử (trial) công cụ sau video ASO trước", value: 120, unit: count, evidence: claimed}
  - {ts: "00:01:11", metric: "số trial vào thời điểm quay phần đầu (4 ngày sau khi đăng video)", value: 122, unit: count, evidence: claimed}
  - {ts: "00:06:23", metric: "số request tới API trong 24 giờ", value: 15000, unit: count, evidence: claimed}
  - {ts: "00:09:51", metric: "doanh thu mỗi NGÀY của app thành viên cộng đồng (EUR)", value: 50, unit: other, evidence: claimed}
  - {ts: "00:09:51", metric: "thời gian thành viên đó đạt mức trên ('nearly two months')", value: 2, unit: months, evidence: claimed}
  - {ts: "00:18:27", metric: "số trial vào cuối video", value: 156, unit: count, evidence: claimed}
frameworks: []
idea_patterns: []
---

## Một câu

Arthur build trong hai ngày tab Competitors cho AppSprint, công cụ ASO trên Mac của chính ông, sau khi một video YouTube về ASO kéo hơn 120 lượt dùng thử; video chỉ có số trial, chưa có doanh thu.

## Bài học cho tôi

- Nhận phản hồi bằng cách gửi từng bản cập nhật nhỏ vào kênh cộng đồng riêng cho app, thay vì build 10 tính năng rồi mới hỏi (`00:15:42`).
- Video nội dung về một chủ đề liên quan (ASO) có thể là kênh kéo trial cho công cụ, nhưng Arthur nói không biết traffic đến từ đâu (`00:01:47`).

## Đừng tin vội

- Video là phễu bán chính AppSprint (link trong mô tả), cộng đồng, gọi 1-1 và newsletter. "120 trials" là lượt thử miễn phí; doanh thu không được nêu, chỉ có một khách Pro chuyển từ trial (`00:07:32`). Tiêu đề "makes your app rank" chưa được chứng minh bằng kết quả nào của chính app người dùng.
- Kênh Arthur có audience và cộng đồng sẵn: lượt trial đến từ video của một người đã có người xem, khó lặp lại từ số 0. Ông còn nói không biết traffic đến từ đâu.
- Số liệu doanh thu và lượt tải đối thủ trong tool là số ước tính; video không giải thích nguồn. Dữ liệu lấy qua "some proxies to make some requests to Apple servers" (`00:03:49`): đây là ghi chú của tôi, chưa kiểm điều khoản của Apple và độ chính xác.
- Thành viên cộng đồng đạt €50/ngày là lời kể lại, chưa có ảnh chụp trong transcript; chỉ một thành viên được kể, không biết bao nhiêu người khác trong cộng đồng không đạt.
- Thí nghiệm SEO (3 bài blog) vừa mới cài Search Console, chưa có dữ liệu nên không là bằng chứng kênh SEO chạy.
