---
schema: 2
video_id: oEiuULJUSHU
channel: arthur-spalanzani
title: "I built a PROFITABLE app in 72 hours"
date: 2026-02-03
url: https://www.youtube.com/watch?v=oEiuULJUSHU
transcript: youtube/arthurspalanzani/2026-02-03_i-built-a-profitable-app-in-72-hours/transcript.md
kind: founder_case
speakers:
  - {name: Arthur Spalanzani, role: founder}
bias: "Arthur bán cộng đồng app founder (appsprint.app/community, gọi 1-1), công cụ ASO AppSprint, newsletter; phần outro mời vào cộng đồng. Tiêu đề nói 'PROFITABLE' nhưng video kết thúc khi app mới nộp duyệt: không có doanh thu hay lượt tải nào của app mới. Con số duy nhất về tiền của chính ông là app Glow cũ ($2.000 lợi nhuận/tháng, $800 organic), nói miệng, không có dashboard trong transcript."
analyzed: 2026-11-27
cases:
  - id: glow-affirmations
    depth: mention
    product: "Glow: app daily affirmations/mindset do Arthur làm trước đó"
    what: "App affirmations hằng ngày; code, onboarding và Figma screenshot của nó được tái dùng cho app cầu nguyện"
    revenue: {amount: 2000, unit: usd, basis: other, note: "đây là LỢI NHUẬN hằng tháng (profit), không phải doanh thu; mốc 2 tháng trước thời điểm quay; Arthur nói miệng", q: "two months ago I built an app that make $2,000 of monthly profits", ts: "00:00:00", evidence: claimed}
    scale_channels: [app_store_search]
  - id: prayer-app-72h
    depth: full
    product: "App nhắc cầu nguyện hằng ngày (video gọi là 'Bible app'/'Glow nhưng cho cầu nguyện'; video 2 sau đó gọi tên là Vers)"
    what: "Nhắc giờ cầu nguyện, kinh/lời cầu nguyện mỗi ngày, widget, streak, nhật ký cầu nguyện; build 72 giờ, nộp duyệt cuối video"
    type: [mobile-app]
    customer: "Người dùng iOS muốn có thói quen cầu nguyện; nhắm UK trước, bản địa hoá Anh/Tây Ban Nha (Mexico)/Bồ Đào Nha (Brazil)"
    founder: {who: "Arthur Spalanzani, indie dev app iOS", base: "Pháp", technical: true, team: "một mình (đây là doanh nghiệp đầu tiên chỉ một mình, thứ ba tổng cộng)", background: "sinh viên khi làm Glow; lập công ty ở Pháp trong lúc chờ"}
    revenue: null
    pricing: "Video chưa nêu giá; chạy A/B weekly vs yearly, monthly vs yearly bằng RevenueCat"
    idea_origin: [revenue_scouting, adjacent_expansion]
    scale_channels: [app_store_search]
    community_at_discovery:
      {value: "Hai kênh YouTube về app mobile (Superwall, Starter Story): nơi founder chia sẻ cái gì đang chạy; không phải cộng đồng của khách cầu nguyện", insider: false, q: "I simply go where successful app founders share what's working.", ts: "00:00:45"}
    demand_signal:
      {kind: similar_product_revenue, level: 3, what: "Prayer Lock, app cùng concept, có doanh thu hàng tháng (Arthur nói miệng)", q: "Prayer Lock, which is the exact same app concept, and it makes 20K revenue per month for 20K downloads", ts: "00:00:45"}
    prior_failures: null
    unfair_advantage:
      - {value: technical_skill, what: "Arthur tự nhận mình là dân kỹ thuật, tự build app", q: "I'm still a tech guy and I really love the from zero to one", ts: "00:22:34"}
      - {value: prior_success, what: "Đã có app Glow chạy ra tiền; tái dùng code, onboarding, Figma của Glow nên build nhanh", q: "two months ago I built an app that make $2,000 of monthly profits", ts: "00:00:00"}
    time_to_revenue:
      first_dollar: null
      to_1k_mrr: null
      to_10k_mrr: null
      to_current: null
    first_users: []
    build:
      {time: "72 giờ (3 ngày)", cut: ["chỉ 4 tính năng: nhắc giờ, widget, streak, nhật ký cầu nguyện", "tái dùng code, onboarding và Figma của Glow"], q: "The new app in a new niche and 72 hours to build it.", ts: "00:00:29"}
steps:
  - stage: find-idea
    ts: "00:00:45"
    case: prayer-app-72h
    what: "Xem hai kênh YouTube Superwall và Starter Story, thấy app Preycreen khoá điện thoại để cầu nguyện đang ra tiền; tìm đối thủ của nó thì gặp Prayer Lock (20K revenue/tháng cho 20K lượt tải, lời Arthur)."
    tactic: s1-revenue-spy
    tactic_note: "nguồn là video của founder khác, rồi lần theo đối thủ"
  - stage: find-idea
    ts: "00:01:30"
    case: prayer-app-72h
    what: "Lấy app Glow của mình (affirmations) rồi đổi thành 'Glow nhưng cho lời cầu nguyện'."
    tactic: s11-copy-or-localize-proven
    tactic_note: "remix app đang chạy của chính mình sang ngách kề"
  - stage: find-idea
    ts: "00:02:03"
    case: prayer-app-72h
    what: "Trước khi viết code, hỏi AI ra danh sách từ khoá, dán vào Astro cho UK, chỉ giữ từ khoá có difficulty dưới 55 và popularity trên 20; chỉ còn đúng một từ khoá qua ngưỡng là 'daily prayer'. Xem thêm từ khoá của các app đang xếp hạng để bổ sung."
    tactic: s2-aso-keyword-gap
    tool: "Astro"
    threshold: "difficulty < 55, popularity > 20"
  - stage: monetize
    ts: "00:03:37"
    case: prayer-app-72h
    what: "Dựng onboarding theo lược đồ chung của hai app top: hỏi nỗi đau, làm người dùng thấy được hiểu, cho thấy sẽ giải quyết ra sao, tạo 'wow moment' ngay trước paywall."
    tactic: g4-pricing-paywall
    tactic_note: "bắt chước onboarding của hai app đang ra tiền; Arthur nói 80% doanh thu đến từ onboarding"
  - stage: monetize
    ts: "00:06:07"
    case: prayer-app-72h
    what: "Làm hai luồng onboarding khác nhau để A/B test ngay khi app ra mắt; onboarding dài, hỏi tên, tuổi, thời gian dùng điện thoại mỗi ngày để cá nhân hoá."
    tactic: g4-pricing-paywall
    tactic_note: "A/B test hai onboarding từ ngày đầu"
  - stage: build
    ts: "00:08:51"
    case: prayer-app-72h
    what: "Chốt đúng 4 tính năng (nhắc giờ, widget, streak, nhật ký) rồi build bằng Claude Code trong khoảng hai tiếng rưỡi."
    tactic: g5-retention
    tactic_note: "thông báo, widget, streak là cơ chế giữ chân"
  - stage: grow
    ts: "00:10:29"
    case: prayer-app-72h
    what: "Dịch nội dung app (một file JSON dịch bằng script gọi Claude API) và tạo bản App Store riêng cho từng ngôn ngữ: title, mô tả, screenshot, để app xếp hạng cả từ khoá tiếng Tây Ban Nha, Pháp, Đức. Chỉ dịch cho các thị trường chính."
    tactic: g2-aso-seo-organic
    tactic_note: "bản địa hoá metadata và screenshot để mở thêm từ khoá"
  - stage: launch
    ts: "00:13:33"
    case: prayer-app-72h
    what: "Làm screenshot App Store từ file Figma cũ của Glow, thêm hình nghệ thuật do Gemini tạo ở màn đầu; làm 3 bộ ngôn ngữ (Anh, Tây Ban Nha cho Mexico, Bồ Đào Nha cho Brazil)."
    tactic: g2-aso-seo-organic
    tool: "Figma, Gemini"
    tactic_note: "icon và screenshot quyết định chuyển đổi từ lượt hiển thị sang tải"
  - stage: monetize
    ts: "00:14:20"
    case: prayer-app-72h
    what: "Dùng RevenueCat để thử paywall, sản phẩm, giá từ xa không cần cập nhật app (weekly vs yearly, monthly vs yearly, chỉ yearly)."
    tactic: g4-pricing-paywall
    tool: "RevenueCat"
  - stage: monetize
    ts: "00:16:12"
    case: prayer-app-72h
    what: "Đặt giá theo sức mua từng nước bằng Price Localize (mẫu Netflix parity index) thay vì để Apple tự quy đổi; Arthur nói đã thử với Glow và bắt đầu có trial từ nước chưa từng có."
    tactic: g4-pricing-paywall
    tool: "Price Localize"
    tactic_note: "giá địa phương theo sức mua"
  - stage: grow
    ts: "00:17:35"
    case: prayer-app-72h
    what: "Gắn PostHog để A/B test và theo dõi từng màn onboarding, chỗ người dùng rời đi."
    tactic: g8-funnel-measurement
    tool: "PostHog"
  - stage: validate
    ts: "00:20:12"
    case: prayer-app-72h
    what: "Khung validate 3 bước sau khi ra mắt: (1) chỉ organic, không chạy ads, để App Store boost 3 ngày làm việc; nếu không ai tải thì sửa keyword, screenshot, icon; (2) có tải mà không ai bắt đầu trial thì onboarding hỏng; (3) có trial mà không trả tiền thì paywall hoặc giá sai. Chỉ sau khi sửa phễu mới chi tiền ads."
    tactic: other
    tactic_note: "validate sau khi ra mắt bằng ASO organic và phễu tải→trial→trả tiền; không phải nhận tiền trước"
  - stage: grow
    ts: "00:21:04"
    case: prayer-app-72h
    what: "Mẹo Arthur khuyên (chưa thấy làm trong video): mở tài khoản Apple Ads để nhận $100 credit miễn phí, chạy một campaign đúng từ khoá cần nhắm để có dữ liệu nhanh hơn chờ organic."
    tactic: g6-paid-ads
    tool: "Apple Ads"
    cost: "$100 credit miễn phí"
    tactic_note: "lời khuyên, chưa kèm kết quả"
  - stage: grow
    ts: "00:23:13"
    case: prayer-app-72h
    what: "Hoãn đăng video này khoảng một tháng sau ngày ra mắt app để có dữ liệu người dùng thật, tránh lượng truy cập từ YouTube làm sai dữ liệu onboarding."
    tactic: g8-funnel-measurement
    tactic_note: "tách traffic YouTube khỏi dữ liệu phễu"
quotes:
  - {ts: "00:00:00", who: Arthur Spalanzani, stage: scale, theme: [], text: "if you don't have the right business structure, taxes will just crush you, at least in France.", vi: "Không có cấu trúc kinh doanh đúng thì thuế sẽ nghiền bạn, ít nhất là ở Pháp."}
  - {ts: "00:01:30", who: Arthur Spalanzani, stage: find-idea, theme: [action-over-research], text: "But having an idea means nothing. You need to find good keywords before writing the first line of code.", vi: "Có ý tưởng chưa là gì. Phải tìm từ khoá tốt trước khi viết dòng code đầu tiên."}
  - {ts: "00:03:01", who: Arthur Spalanzani, stage: monetize, theme: [], text: "80% of the revenue is coming from the onboarding.", vi: "80% doanh thu đến từ onboarding."}
  - {ts: "00:04:10", who: Arthur Spalanzani, stage: monetize, theme: [], text: "The goal is to make your users emotionally invested in your app before they ever see a price.", vi: "Mục tiêu là khiến người dùng gắn bó cảm xúc với app trước khi thấy giá."}
  - {ts: "00:17:59", who: Arthur Spalanzani, stage: grow, theme: [], text: "if you don't have analytics you're just blind.", vi: "Không có analytics thì bạn mù."}
  - {ts: "00:19:24", who: Arthur Spalanzani, stage: grow, theme: [right-audience], text: "this is not how most of the app works. You only see the top 0.001%.", vi: "Đây không phải cách phần lớn app chạy; bạn chỉ thấy top 0,001%."}
  - {ts: "00:20:12", who: Arthur Spalanzani, stage: validate, theme: [], text: "The first one is organic only. Please do not start with ads.", vi: "Bước một là chỉ organic. Đừng bắt đầu bằng ads."}
  - {ts: "00:22:34", who: Arthur Spalanzani, stage: scale, theme: [many-bets], text: "I rather want multiple apps that generate small income streams than one big one", vi: "Tôi muốn nhiều app mỗi app một dòng thu nhập nhỏ hơn là một app lớn."}
rules: []
numbers:
  - {ts: "00:00:00", metric: "lợi nhuận hằng tháng của app Glow (hai tháng trước)", value: 2000, unit: usd_per_month, evidence: claimed}
  - {ts: "00:00:29", metric: "doanh thu organic của Glow trong lúc chờ lập công ty", value: 800, unit: usd, evidence: claimed}
  - {ts: "00:00:45", metric: "doanh thu hằng tháng của Prayer Lock (đối thủ)", value: 20000, unit: usd_per_month, evidence: claimed}
  - {ts: "00:00:45", metric: "lượt tải của Prayer Lock", value: 20000, unit: downloads, evidence: claimed}
  - {ts: "00:03:01", metric: "tỷ trọng doanh thu đến từ onboarding", value: 80, unit: percent, evidence: opinion}
  - {ts: "00:09:40", metric: "giờ build toàn bộ tính năng bằng Claude Code", value: 2.5, unit: other, evidence: claimed}
  - {ts: "00:21:04", metric: "credit miễn phí khi mở tài khoản Apple Ads", value: 100, unit: usd, evidence: claimed}
frameworks: [aso-keyword-gap-before-build, onboarding-wow-before-paywall]
idea_patterns: [remix-own-proven-app-into-adjacent-niche]
---

## Một câu

Arthur Spalanzani kể 72 giờ build app nhắc cầu nguyện bằng cách lấy lại code và onboarding của app Glow cũ, chọn từ khoá App Store bằng Astro trước khi code, rồi nộp duyệt, nhưng video dừng trước khi có bất kỳ con số lượt tải hay doanh thu nào của app mới.

## Bài học cho tôi

- Chọn ý tưởng bằng cách soi app ra tiền của người khác rồi kiểm từ khoá trước khi code: ngưỡng Arthur dùng là difficulty dưới 55 và popularity trên 20, và với từ khoá UK chỉ một từ ('daily prayer') qua ngưỡng (`00:02:03`).
- Khung validate của ông không cần nhận tiền trước: cho App Store boost 3 ngày chạy organic, rồi đọc phễu tải → bắt đầu trial → trả tiền để biết chỗ hỏng; chưa sửa phễu thì không chi ads (`00:20:12`).

## Đừng tin vội

- Video bán cộng đồng và công cụ của chính chủ kênh (link cộng đồng, 1-1, AppSprint ASO, newsletter trong mô tả; outro kêu gọi vào cộng đồng). Phần tư vấn onboarding và ASO là phễu dẫn tới đó.
- Tiêu đề 'PROFITABLE' không được chứng minh: app mới chưa duyệt xong khi quay, không có doanh thu, lượt tải hay số trial. Con số 'profit' duy nhất ($2.000/tháng) là của Glow, nói miệng, và 'monthly profits' là lợi nhuận, không so được với doanh thu của các case khác.
- Nhu cầu ở đây là lời Arthur kể: Prayer Lock '20K revenue/month' không nêu nguồn đo (Sensor Tower hay tự nghĩ?). Mức bằng chứng chỉ là 'sản phẩm tương tự có doanh thu', chưa có người trả tiền cho app này.
- Build 72 giờ nhanh nhờ điều kiện riêng: đã có Glow để tái dùng code, onboarding, Figma. Founder mới không có sẵn kho này; con số 72 giờ không phải đo từ số 0.
- Survivor bias: ông kể app thứ hai trong chuỗi app thành công, đã có kinh nghiệm ASO, kênh YouTube và cộng đồng. Ông còn tự nói dữ liệu YouTube sẽ làm nhiễu số liệu onboarding, nghĩa là ông có audience sẵn mà người mới không có.
- Rào cản thực khi sao chép: thị trường App Store cạnh tranh, ASO ngày càng khó (video 2 của ông nói boost 3 ngày bây giờ khó đạt hơn). Thanh toán, thuế, pháp nhân cũng là vấn đề thật: Arthur phải chờ 4 tuần lập công ty ở Pháp vì thuế cá nhân.
