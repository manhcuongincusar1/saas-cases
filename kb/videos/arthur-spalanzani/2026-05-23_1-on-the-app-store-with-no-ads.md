---
schema: 2
video_id: jQzJ-Xl4FT4
channel: arthur-spalanzani
title: "#1 on the App Store with no ads"
date: 2026-05-23
url: https://www.youtube.com/watch?v=jQzJ-Xl4FT4
transcript: youtube/arthurspalanzani/2026-05-23_1-on-the-app-store-with-no-ads/transcript.md
kind: founder_case
speakers:
  - {name: Bryl, role: founder}
  - {name: Arthur Spalanzani, role: host}
bias: "Podcast Tap and Swipe do Arthur dẫn, và Arthur tự giới thiệu là founder của AppSprint, công cụ đo xem chiến dịch quảng cáo trả tiền nào mang người trả tiền về; mô tả còn mời vào cộng đồng app founder, gọi 1-1 và newsletter. Một tập về app 'không chạy ads' vẫn dẫn người xem tới công cụ cho người chạy ads. Doanh thu do chính Bryl đọc miệng (transcript bỏ mất đơn vị: '14.9 USD', 'around 19 or 20'); con số $20,000 là lời Arthur ở phần mở đầu. Phần mở đầu nói 'no servers' nhưng sau đó Bryl nói ông có server chạy các tính năng thuê bao."
analyzed: 2026-11-27
cases:
  - id: tarsy-budget-app
    depth: full
    product: "Tarsy (auto-caption ghi Tarsi, Tari, Starc): app theo dõi ngân sách offline-first, dùng AI trên thiết bị (Apple Intelligence), bán trả tiền trước, mascot là con khỉ tarsier"
    what: "Theo dõi chi tiêu từ thẻ ghi nợ/tín dụng, offline trước; có mua trong app tuỳ chọn gồm đồng bộ cloud, chia hoá đơn và tính năng AI; có chia sẻ chi tiêu lên Instagram story kèm watermark tên app"
    type: [ios-app, android-app]
    customer: "Người cần theo dõi chi tiêu, thích app không thuê bao; video không nêu kỹ nhóm khách"
    founder: {who: "Bryl (Brill), dev độc lập ở Philippines", base: "Philippines", technical: true, team: "một mình ở app này; app thứ hai giao một phần phát triển cho bạn bè đổi lấy cổ phần", background: "có sẵn template React Native; được mời nói chuyện ở một trường đại học về vibe coding"}
    revenue: {amount: 20000, unit: usd, basis: other, note: "Lời host ở phần mở đầu: tháng đầu iOS và Android; app lên App Store 17/3. Chính Bryl đọc 'iOS 14.9 USD' và 'around 19 or 20' (transcript mất đơn vị, không suy diễn); không thấy dashboard", q: "First month [music] $20,000 on iOS and Android.", ts: "00:00:00", evidence: claimed}
    pricing: "Trả tiền trước, không free trial, không có paywall ban đầu; thuê bao tuỳ chọn trong app cho tính năng cloud, chia hoá đơn, AI; bản Android rẻ hơn $2 do ít tính năng hơn; video không nêu giá"
    idea_origin: [serendipity]
    scale_channels: [facebook_groups]
    community_at_discovery: null
    demand_signal: null
    prior_failures: null
    unfair_advantage:
      - {value: technical_skill, what: "có sẵn template React Native và dùng AI để lặp nhanh", q: "I have some templates for um my React Native applications", ts: "00:02:38"}
    time_to_revenue:
      first_dollar: null
      to_1k_mrr: null
      to_10k_mrr: null
      to_current: {months: 1, value: "tháng đầu", q: "First month [music] $20,000 on iOS and Android.", ts: "00:00:00"}
    first_users: []
    build:
      {time: "một cuối tuần", cut: ["tích hợp thanh toán (RevenueCat); App Store thu tiền trực tiếp, trả trước khi tải", "server/database (bản đầu hoàn toàn offline)", "prototype Figma cho UI (lặp trực tiếp bằng prompt)"], q: "built an app in a single weekend for University Talk", ts: "00:00:00"}
  - id: trip-planner-paid-app
    depth: mention
    product: "App lên kế hoạch du lịch (trip planner) thứ hai của Bryl, cũng bán trả tiền trước"
    what: "Làm theo cùng playbook: app trả tiền trước, dựng cộng đồng; Bryl nói nó đứng số 1 mục Travel của hạng mục trả tiền; giao một phần phát triển và quản lý cộng đồng cho bạn bè đổi cổ phần"
    revenue: null
    scale_channels: []
steps:
  - stage: find-idea
    ts: "00:01:31"
    case: tarsy-budget-app
    what: "Được mời nói về vibe coding ở một trường đại học; thay vì làm slide, ông build và trình diễn một app, rồi đăng lên store."
    tactic: s13-others-pain-or-inbound
    tactic_note: "ý tưởng đến từ lời mời nói chuyện, không từ nỗi đau hay trend; sản phẩm đầu tiên là demo cho buổi nói"
  - stage: build
    ts: "00:02:18"
    case: tarsy-budget-app
    what: "Làm mascot bằng Nano Banana từ ảnh tham chiếu (Bulbasaur) cho giống con tarsier, thêm mũ lưỡi trai và áo thun; code bằng Codex trên template React Native của ông."
    tool: "Nano Banana (Gemini), Codex, React Native"
  - stage: launch
    ts: "00:02:55"
    case: tarsy-budget-app
    what: "Làm screenshot App Store bằng mockup Figma (plugin miễn phí), nhờ ChatGPT viết tiêu đề và mô tả phụ, dùng đủ 10 screenshot, ba cái đầu là quan trọng nhất và chỉ quảng cáo tính năng có trong bản trả tiền."
    tactic: g2-aso-seo-organic
    tool: "Figma (plugin miễn phí), ChatGPT"
    tactic_note: "ASO trang store: screenshots, không phải từ khoá"
  - stage: monetize
    ts: "00:03:32"
    case: tarsy-budget-app
    what: "Bán trả tiền trước, không free trial, vì dễ làm (không cần thiết lập paywall hay RevenueCat) và vì thấy người ta sẵn sàng trả khi không có free trial; ông cho rằng người dùng đang mệt vì app nào cũng thuê bao."
    tactic: g4-pricing-paywall
    tactic_note: "trả tiền trước, không free trial; lý do chính là tốc độ làm"
  - stage: monetize
    ts: "00:05:07"
    case: tarsy-budget-app
    what: "Thêm mua trong app tuỳ chọn dạng thuê bao cho tính năng tốn tiền vận hành (cloud, chia hoá đơn, AI); không quảng cáo các tính năng này trên screenshot hay mô tả để khỏi gây hiểu lầm."
    tactic: g4-pricing-paywall
    tactic_note: "premium tuỳ chọn trên app đã trả tiền trước"
  - stage: grow
    ts: "00:05:57"
    case: tarsy-budget-app
    what: "Đặt link trong phần Settings tới một Facebook group công khai của app để người dùng hỏi và góp ý (không có form phản hồi, khuyến khích để review trên store); ông nói khi người dùng tương tác trong group thì nó hiện trên feed bạn bè của họ, và không chạy quảng cáo trả tiền."
    tactic: g1-first-10-users
    tactic_note: "group công khai gắn trong app; video không cho số thành viên hay lượt cài từ group"
  - stage: validate
    ts: "00:07:52"
    case: tarsy-budget-app
    what: "Đăng đùa vào group một tính năng chưa có (chia sẻ chi tiêu trong ngày lên Instagram story kiểu Strava); được nhiều tương tác và lượt chia sẻ nên ông làm thật trong bản cập nhật."
    tactic: s8-content-demand-test
    tactic_note: "thử một tính năng bằng bài đăng trong group trước khi build, không phải thử cả sản phẩm"
  - stage: grow
    ts: "00:08:43"
    case: tarsy-budget-app
    what: "Ảnh chia sẻ chi tiêu/tiết kiệm (chỉ có phần trăm, không có số tiền thật) mang watermark tên app khi đăng lên Instagram story; ông 'feel' nó giúp thêm chuyển đổi."
    tactic: g10-referral-viral-loop
    tactic_note: "watermark trên ảnh chia sẻ; hiệu quả là cảm nhận của founder, không có số"
  - stage: validate
    ts: "00:09:09"
    case: tarsy-budget-app
    what: "Vì Google Play đòi tối thiểu 12 người dùng app liên tục 14 ngày trước khi phát hành, ông đăng danh sách chờ bằng một Google Form; nhận 900 phản hồi muốn thử beta, và những người thử beta vẫn mua app dù chưa lên store."
    tactic: other
    tactic_note: "waitlist miễn phí cho bản Android (cũng là cách tìm tester), không phải kiểm tra nhu cầu trước khi build; sau khi iOS đã có doanh thu"
  - stage: monetize
    ts: "00:09:58"
    case: tarsy-budget-app
    what: "Bản Android bán rẻ hơn $2 vì thiếu tính năng quét hoá đơn và Apple Intelligence."
    tactic: g4-pricing-paywall
    tactic_note: "giảm giá theo mức tính năng, không phải theo sức mua"
  - stage: scale
    ts: "00:10:33"
    case: trip-planner-paid-app
    what: "Làm app thứ hai (trip planner) theo cùng playbook: trả tiền trước, dựng cộng đồng, nhắm hạng mục trả tiền ít cạnh tranh; giao một phần phát triển cho bạn bè đổi lấy cổ phần để họ quản lý cộng đồng và thêm tính năng."
quotes:
  - {ts: "00:12:45", who: Bryl, stage: mindset, theme: [ship-ugly], text: "you think that your your app looks good, then you've probably shipped too late.", vi: "Nếu bạn thấy app của mình đã đẹp thì có lẽ bạn đã ra mắt quá muộn."}
  - {ts: "00:12:45", who: Bryl, stage: mindset, theme: [ship-ugly], text: "I get a lot of flak from other developers for um publishing my app too early without proper testing", vi: "Tôi bị các dev khác chê nhiều vì đăng app quá sớm khi chưa test kỹ."}
  - {ts: "00:12:45", who: Bryl, stage: validate, theme: [], text: "AI is really an amplifier.", vi: "AI thực sự là chất khuếch đại."}
  - {ts: "00:13:34", who: Bryl, stage: mindset, theme: [ship-ugly], text: "it's never going to be perfect. It's always going to be a work in progress.", vi: "Nó sẽ không bao giờ hoàn hảo; luôn là một công việc đang làm dở."}
  - {ts: "00:03:32", who: Bryl, stage: monetize, theme: [], text: "The truth is it was easier that way.", vi: "Sự thật là làm cách đó dễ hơn (trả tiền trước, không thiết lập paywall)."}
  - {ts: "00:03:32", who: Bryl, stage: monetize, theme: [], text: "people were willing to um to pay for something when there's no free trial.", vi: "Người ta sẵn sàng trả tiền khi không có free trial."}
rules: []
numbers:
  - {ts: "00:00:00", metric: "doanh thu tháng đầu iOS và Android (lời host)", value: 20000, unit: usd, evidence: claimed}
  - {ts: "00:11:20", metric: "doanh thu iOS Bryl đọc là '14.9 USD' cho 'a month or more' (caption không có đơn vị nghìn; chưa xác định)", value: 14.9, unit: other, evidence: claimed}
  - {ts: "00:09:09", metric: "phản hồi danh sách chờ beta Android (Google Form)", value: 900, unit: count, evidence: claimed}
  - {ts: "00:09:09", metric: "số người dùng tối thiểu liên tục 14 ngày mà Google Play đòi trước khi phát hành", value: 12, unit: users, evidence: claimed}
  - {ts: "00:09:58", metric: "giá bản Android rẻ hơn bản iOS", value: 2, unit: usd, evidence: claimed}
frameworks: []
idea_patterns: []
---

## Một câu

Bryl, dev ở Philippines, build trong một cuối tuần app ngân sách offline cho một buổi nói ở đại học, bán trả tiền trước không free trial, nói tháng đầu đạt khoảng $20K trên iOS và Android và dùng Facebook group công khai thay quảng cáo.

## Bài học cho tôi

- Ông chọn trả tiền trước vì dễ làm (không cần paywall hay RevenueCat) và vì thấy người ta chịu trả khi không có free trial; thuê bao chỉ gắn vào tính năng tốn tiền vận hành và không quảng cáo trên screenshot (`00:03:32`, `00:05:07`).
- Thử một tính năng bằng bài đăng đùa trong group trước khi build: tương tác nhiều rồi mới làm thật (`00:07:52`).

## Đừng tin vội

- Arthur dẫn tập này nhưng bán AppSprint (đo hiệu quả quảng cáo trả tiền) và cộng đồng; tập "no ads" vẫn dẫn tới công cụ cho người chạy ads. Tiêu đề "#1 on the App Store" không nêu hạng mục, quốc gia, thời gian đứng hạng; bên trong chỉ có 'eventually became number one on the app store' (`00:01:31`) và app thứ hai đứng số 1 mục Travel "paid category" (`00:10:33`).
- Số doanh thu: $20,000 là lời host; Bryl nói miệng 'iOS 14.9 USD' và 'around 19 or 20' mà transcript không có đơn vị, nên tôi không khẳng định là nghìn đô. Không có dashboard trong transcript, không có giá của app, số lượt tải hay doanh thu những tháng sau; 'first month' tính từ khi lên App Store 17/3 và chưa biết có duy trì không.
- Phần mở đầu nói 'no servers', nhưng Bryl nói ông có server chạy tính năng thuê bao (`00:06:52`); và 'pet apps with no competition can top the charts easily' được hứa ở mở đầu nhưng thân video không giải thích.
- Video không nói 10 người dùng đầu đến từ đâu (chỉ nói 'after sharing it' sau buổi nói), và không có số cho Facebook group (số thành viên, lượt cài); chuyện group tự hiện lên feed bạn bè và watermark 'giúp chuyển đổi' là cảm nhận của founder. Ông cũng không nói đã có sẵn bao nhiêu người theo dõi trên Facebook/Threads khi bắt đầu.
- Survivor bias và điều kiện riêng: chỉ nghe người thắng; thành công gắn với việc app trả tiền trước ít đối thủ hơn và một cú ra mắt demo ở buổi nói; tính năng quét hoá đơn và AI dùng Apple Intelligence, và Bryl dựa trên template React Native cùng AI để lặp nhanh. Android đã có 900 người đăng ký beta nhưng đó là sau khi iOS đã có doanh thu.
