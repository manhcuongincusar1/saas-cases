---
schema: 2
video_id: KWOVRCFc0J0
channel: arthur-spalanzani
title: "This app makes $17K/mo"
date: 2026-05-14
url: https://www.youtube.com/watch?v=KWOVRCFc0J0
transcript: youtube/arthurspalanzani/2026-05-14_this-app-makes-17kmo/transcript.md
kind: founder_case
speakers:
  - {name: Aleksei, role: founder}
  - {name: Arthur Spalanzani, role: host}
bias: "Podcast Tap and Swipe do Arthur dẫn; mô tả video quảng bá AppSprint (công cụ ASO và theo dõi Apple Ads), postback.sh (xem cái gì kéo doanh thu app), cộng đồng app founder, gọi 1-1 và newsletter của ông. Khách nói nhiều về quảng cáo và đo lường, đúng ngách khách hàng của các sản phẩm đó. Doanh thu $17K là lời Aleksei nói kèm một biểu đồ (transcript không cho thấy ảnh), không nêu chi phí quảng cáo hay lợi nhuận. Phần giới thiệu hứa kể 'thuê 4 người làm marketing và vì sao thất bại', nhưng thân video không có đoạn này."
analyzed: 2026-11-27
cases:
  - id: evelize-teleprompter
    depth: full
    product: "Evelize (auto-caption ghi Everize): app teleprompter + quay video, build native hai lần cho iOS và Android"
    what: "Văn bản cuộn trên màn hình trong khi app quay video người đọc; chỉnh cỡ chữ, nền, tốc độ cuộn, chất lượng video đến 4K 60fps"
    type: [ios-app, android-app]
    customer: "Người cần đọc kịch bản khi quay video (video nhắc tới chủ doanh nghiệp làm content); video không nêu rõ nhóm khách"
    founder: {who: "Aleksei (Alex), kỹ sư phần mềm", base: null, technical: true, team: "hai người: Aleksei và co-founder Max; cả hai vẫn đi làm", background: "làm ở một công ty trading, hỗ trợ các đội và trader"}
    revenue: {amount: 17000, unit: usd, basis: last_30_days, note: "Aleksei nói miệng kèm biểu đồ (không thấy ảnh trong transcript); tổng iOS và Android, Android mới bắt đầu tăng", q: "I'd like to share the revenue over the last 30 days. So we reached $17,000 in the last month", ts: "00:02:52", evidence: claimed}
    pricing: "App có free trial (đã thử bật/tắt, không khác biệt); video không nêu giá"
    idea_origin: [others_pain]
    scale_channels: [paid_meta]
    community_at_discovery:
      {value: "Co-founder Max nghĩ ra ý tưởng khi chuẩn bị một bài nói ở hội nghị mobile developer; Aleksei không phải người nghĩ ra", insider: null, q: "He came to me with the idea and the reason he had it is he was giving a talk at the mobile developer conference", ts: "00:01:27"}
    demand_signal: null
    prior_failures:
      {count: 4, what: "thuê 4 người làm marketing đều thất bại (lời host ở phần giới thiệu; Aleksei không kể lại trong thân video)", q: "what he learned after trying to hire four different people to do his marketing and why it failed every single time.", ts: "00:00:14"}
    unfair_advantage:
      - {value: technical_skill, what: "kỹ sư phần mềm, build native hai nền tảng", q: "I'm a software engineer and I'm right now working in a trading firm", ts: "00:00:51"}
      - {value: cofounder, what: "co-founder Max, người nghĩ ra ý tưởng", q: "makes over $17,000 a month from an app he built on the side with his co-founder, Max.", ts: "00:00:00"}
    time_to_revenue:
      first_dollar: null
      to_1k_mrr: null
      to_10k_mrr: null
      to_current: null
    first_users: []
    build: null
steps:
  - stage: find-idea
    ts: "00:01:27"
    case: evelize-teleprompter
    what: "Ý tưởng đến từ co-founder Max, người cần nó khi chuẩn bị một bài nói ở hội nghị mobile developer; Aleksei nói rõ đây không phải ý tưởng của ông."
    tactic: s13-others-pain-or-inbound
    tactic_note: "ý tưởng do co-founder đưa tới; video không nói nỗi đau cụ thể của Max, chỉ nói bối cảnh bài nói"
  - stage: grow
    ts: "00:03:29"
    case: evelize-teleprompter
    what: "Suốt vài năm tin rằng người dùng Android không chịu trả tiền nên bỏ qua; sau khi thử cho đàng hoàng, Android bắt đầu lên và họ cam kết phát triển cả hai nền tảng."
    tactic: other
    tactic_note: "mở rộng sang Android sau khi kiểm tra lại giả định 'Android không trả tiền'; video nói doanh thu Android mới bắt đầu tăng, không nêu số"
  - stage: grow
    ts: "00:04:43"
    case: evelize-teleprompter
    what: "Việc chính hiện nay là tối ưu phễu và giá: chuyển đổi tốt hơn hoặc lấy được nhiều tiền hơn ngay từ đầu thì chi quảng cáo được nhiều hơn và tăng nhanh hơn."
    tactic: g4-pricing-paywall
    tactic_note: "tối ưu phễu và giá để mở đường cho chi quảng cáo; video không nêu kết quả"
  - stage: validate
    ts: "00:05:07"
    case: evelize-teleprompter
    what: "Từng đặt banner và push trong app mời đặt lịch gọi, tặng 3 tháng miễn phí; người dùng đặt lịch gọi thật, nên họ bỏ các lớp trung gian và nói chuyện trực tiếp. Sau đó nhận phản hồi qua email và popup trong app, ví dụ nhiều người phàn nàn micro Bluetooth không chạy nên họ sửa."
    tactic: s10-customer-interviews
    tactic_note: "sau launch; lúc đó chưa có nhiều traffic"
  - stage: grow
    ts: "00:08:00"
    case: evelize-teleprompter
    what: "Để học chạy Meta ads cho app iOS, họ đi hỏi tư vấn từ các chuyên gia; hỏi ba người thì nhận ba câu trả lời mâu thuẫn, nên kết luận là cứ thử rồi xem cách nào chạy."
    tactic: g6-paid-ads
    tool: "tư vấn chuyên gia Meta ads"
    tactic_note: "học cách chạy; video không nêu ngân sách hay kết quả"
  - stage: grow
    ts: "00:09:51"
    case: evelize-teleprompter
    what: "Thử bật/tắt free trial trên paywall: không khác biệt. Theo Aleksei, A/B test trong app cần ít nhất khoảng 100 giao dịch mỗi biến thể mới kết luận được; với traffic thấp thì nên thử thay đổi lớn như nhân đôi giá."
    tactic: g4-pricing-paywall
    threshold: "ít nhất khoảng 100 giao dịch mỗi biến thể"
    tactic_note: "bật/tắt free trial không đổi kết quả; chưa A/B test trang store"
quotes:
  - {ts: "00:11:23", who: Aleksei, stage: mindset, theme: [], text: "That's the game. Product is okay. Often product doesn't even matter that much.", vi: "Phân phối mới là cuộc chơi. Sản phẩm ổn là được, thường sản phẩm không quá quan trọng."}
  - {ts: "00:11:43", who: Aleksei, stage: grow, theme: [], text: "the closest one I found is paid acquisition cuz it's the strict formula.", vi: "Thứ gần với tư duy kỹ sư nhất mà tôi thấy là mua traffic trả tiền, vì nó là công thức chặt chẽ."}
  - {ts: "00:07:05", who: Aleksei, stage: mindset, theme: [risk-and-leap], text: "There's no reliable way of us going into it full-time.", vi: "Không có cách nào đáng tin để chúng tôi làm toàn thời gian (khi doanh thu chưa lên vài triệu đô mỗi năm)."}
  - {ts: "00:03:53", who: Aleksei, stage: grow, theme: [action-over-research], text: "But then we realized actually that's not true. Let's do a proper test.", vi: "Rồi chúng tôi nhận ra điều đó không đúng. Hãy thử cho đàng hoàng."}
  - {ts: "00:08:51", who: Aleksei, stage: grow, theme: [], text: "Nothing will make sense. Everyone will have their own opinions that contradict each other.", vi: "Chẳng điều gì sẽ hợp lý. Mỗi người có ý kiến riêng và mâu thuẫn nhau."}
  - {ts: "00:09:51", who: Aleksei, stage: monetize, theme: [], text: "You don't have enough traffic. You need like at least 100 purchases on each to drive meaningful conclusions.", vi: "Bạn không đủ traffic. Cần ít nhất khoảng 100 giao dịch mỗi bên mới kết luận được."}
  - {ts: "00:13:06", who: Aleksei, stage: grow, theme: [persistence], text: "Like if you're doing content, it needs to be a lot of content and very very consistently.", vi: "Làm content thì phải rất nhiều và rất đều đặn."}
rules:
  - {ts: "00:10:30", who: Arthur Spalanzani, stage: grow, theme: [], text: "just changing my app icon, trying to increase the contrast with the logo on it and the background color double my conversion literally.", vi: "Chỉ đổi icon app, tăng độ tương phản giữa logo và màu nền, là nhân đôi tỉ lệ chuyển đổi của tôi (Arthur nói về app của chính ông, kết quả tự nhận).", evidence: opinion}
  - {ts: "00:13:49", who: Arthur Spalanzani, stage: grow, theme: [], text: "doing organic content and when some piece of content outperforms everything on your page you start to put money on it.", vi: "Làm organic, khi một nội dung vượt trội mọi nội dung khác trên trang thì bắt đầu đổ tiền vào nó.", evidence: opinion}
numbers:
  - {ts: "00:02:52", metric: "doanh thu 30 ngày gần nhất của Evelize (iOS và Android)", value: 17000, unit: usd, evidence: claimed}
  - {ts: "00:09:51", metric: "số giao dịch tối thiểu mỗi biến thể để A/B test có ý nghĩa (ý kiến Aleksei)", value: 100, unit: count, evidence: opinion}
frameworks: [organic-find-format-then-paid-scale]
idea_patterns: []
---

## Một câu

Aleksei, kỹ sư phần mềm làm app teleprompter Evelize cùng co-founder Max và vẫn đi làm toàn thời gian, nói app đạt $17K trong 30 ngày qua; thân video chủ yếu là quan điểm về phân phối, quảng cáo, A/B test và đừng bỏ việc quá sớm.

## Bài học cho tôi

- Nhận phản hồi sớm bằng lời mời gọi trực tiếp trong app: banner và push "đặt lịch gọi, tặng 3 tháng miễn phí" khiến người dùng đặt lịch thật, kể cả khi chưa có nhiều traffic (`00:05:07`).
- Với traffic thấp, A/B test nhỏ không cho kết luận; Aleksei khuyên cần khoảng 100 giao dịch mỗi biến thể hoặc thử thay đổi lớn như nhân đôi giá (`00:09:51`).

## Đừng tin vội

- Cùng một chủ kênh bán AppSprint, postback.sh, cộng đồng và gọi 1-1; khách nói nhiều về quảng cáo trả tiền và đo lường, đúng ngách các sản phẩm đó. Tiêu đề "makes $17K/mo" là hook; $17K là doanh thu 30 ngày (có thể là tháng đỉnh) do Aleksei nói miệng, không có chi phí quảng cáo, lợi nhuận hay số người trả. Transcript không cho thấy biểu đồ.
- Video không nói 10 người dùng đầu đến từ đâu, cũng không nói kênh tăng trưởng nào thật sự tạo ra $17K. Bằng chứng duy nhất về kênh là Aleksei học chạy Meta ads bằng tư vấn chuyên gia (`00:08:00`) và nói Android mới bắt đầu tăng; không có số.
- Phần giới thiệu hứa kể việc thuê 4 người làm marketing và vì sao đều thất bại, nhưng thân video không có đoạn này; tôi chỉ ghi được số 4 từ lời host.
- Điều kiện riêng không sao chép được: hai kỹ sư, một người làm ở công ty trading (thu nhập ổn định), build native hai nền tảng trong thời kỳ trước AI, và đã đi nhiều năm (video nói họ bỏ qua Android khoảng hai năm). Tuy vậy video không nêu app mất bao lâu để lên $17K.
- Transcript không gán người nói; tôi gán lời Aleksei và Arthur theo ngữ cảnh hỏi đáp. Câu về icon doubled conversion là lời Arthur nói về app của ông, không phải của Aleksei.
- Survivor bias: chỉ kể một app thành công. Phần "organic vs paid" và "marketing là khoa học giả" là quan điểm, không có dữ liệu.
