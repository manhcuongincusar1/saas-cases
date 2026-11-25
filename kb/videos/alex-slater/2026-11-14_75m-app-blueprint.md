---
schema: 2
video_id: FvY8RZHTwTU
channel: alex-slater
title: no one teaches this, so I’m leaking my $7.5M app blueprint (6+ hours)
date: 2026-11-14
url: https://www.youtube.com/watch?v=FvY8RZHTwTU
transcript: youtube-other/alexsllater/2026-11-14_no-one-teaches-this-so-im-leaking-my-75m-app-blueprint-6-hours/transcript.md
kind: founder_case
speakers:
- name: Alex Slater
  role: founder
bias: 'Video là phễu bán mentorship: cuối video Alex mời ''apply with the link in my description'', nói chỉ nhận người ''killer'', không nêu giá;
  giữa video nhiều lần dẫn về mentorship và Discord của anh. Chương Superwall Setup là hướng dẫn dùng Superwall, video không nói có tài trợ. Gần
  như mọi con số là nói miệng, nhiều số là ví dụ ''let''s say'' hoặc tự đoán, vài số mâu thuẫn nhau. Số của app khác là ước tính Sensor Tower
  hoặc kể lại. Auto-caption hay ghi Quitter thành ''Twitter'' và Superwall thành ''Super Bowl''.'
analyzed: 2026-11-20
cases:
- id: quitter
  depth: full
  product: 'Quitter: app iOS giúp bỏ xem porn (streak, nút panic, AI coach, cộng đồng)'
  what: Onboarding dài 16–25 trang dẫn tới hard paywall; thu tiền bằng gói tháng/năm và paywall giảm giá khi khách huỷ thanh toán
  type:
  - mobile-app
  customer: Nam giới trẻ muốn bỏ xem porn; cộng đồng lớn nhất là r/nofap
  founder:
    who: Alex Slater, đồng sáng lập với anh trai Chris (mỗi người 33%)
    base: Worcester Park, Surrey, Anh
    technical: true
    team: 2 đồng sáng lập, về sau có team
    background: Bỏ học college, tự học code bằng tutorial 16 giờ dựng lại Twitter bằng SwiftUI; app đầu tiên Rich AI thất bại; tháng 8/2024 gần
      như hết tiền
  revenue:
    amount: 4200000
    unit: other
    basis: annual
    note: Năm 2025. Video không nêu tiền tệ (tiêu đề dùng $). Câu kế tiếp gọi Rift là app thứ hai, nên con số được gán cho Quitter.
    q: we did 4.2 million revenue in 2025
    ts: 00:01:03
    evidence: claimed
  pricing: Paywall 14.99 USD/tháng hoặc 29.99 USD/năm (gói năm lúc launch 44.99); paywall giảm giá khi thoát 20 USD/năm
  idea_origin:
  - own_pain
  - revenue_scouting
  scale_channels:
  - reddit
  - influencer_paid
  - paid_meta
  - app_store_search
  community_at_discovery:
    value: Đang trong 'self-improvement journey', xem nhiều Hamza; thấy porn là vấn đề của thế hệ mình
    insider: true
    q: I was on my self-improvement journey.
    ts: 00:12:27
  demand_signal:
    kind: similar_product_revenue
    level: 3
    what: Khi mới bắt đầu, tra từ khoá 'quit porn' trên Sensor Tower thấy Brain Buddy khoảng 100K/tháng
    q: So Brain Buddy here, it was making around 100K a month.
    ts: 00:28:36
  prior_failures:
    count: null
    what: App đầu tiên Rich AI (AI tư vấn kiếm tiền) thất bại; Alex nói có 'nhiều năm thất bại'
    q: but you know that failed and I had you know many years of failure honestly.
    ts: 00:12:09
  unfair_advantage:
  - value: cofounder
    what: Đồng sáng lập với anh trai Chris; co-founder bỏ tiền cho đợt influencer đầu tiên sau khi Reddit ra tiền
    q: it gave the confidence for my co-founder to invest money into an influencer promo
    ts: 03:21:27
  - value: technical_skill
    what: Tự code, học bằng tutorial dựng lại Twitter
    q: And that was how I first learned to code and how I built my first real app.
    ts: 00:10:20
  time_to_revenue:
    first_dollar: null
    to_1k_mrr: null
    to_10k_mrr:
      months: 1
      value: 'Phần mở đầu: tháng đầu kiếm $30.000 (mâu thuẫn với câu ''khoảng 10K/tháng khi funnel yếu'' ở 00:05:45)'
      q: In my first month, I made $30,000.
      ts: 00:00:30
    to_current: null
  first_users:
  - channel: reddit
    what: Đăng bài trên r/nofap kể mình tự làm app cho bản thân, rồi comment dưới các bài viral; một bài mang khoảng 2.5K USD
    q: We started on Reddit and we got results almost instantly
    ts: 03:17:31
  build:
    time: khoảng 10 ngày
    cut:
    - chỉ tính năng tối thiểu (ví dụ content blocker), chưa polish
    q: I built this in about 10 days.
    ts: 00:00:30
- id: rift
  depth: full
  product: 'Rift: app du lịch/đặt vé máy bay của Alex, tự quảng cáo trên App Store là rẻ hơn Skyscanner 70%'
  what: Grow chủ yếu bằng chương trình UGC trả creator theo view (đăng tuyển trên Sideshift), đo bằng PostHog theo cohort
  type:
  - mobile-app
  customer: Người mua vé máy bay; app chỉ có tiếng Anh, nhắm Mỹ trước, sau mở chiến dịch tiếng Tây Ban Nha
  founder:
    who: Alex Slater
    base: Anh
    technical: true
    team: Nathan (UGC), Mario (chiến dịch tiếng Tây Ban Nha), 2 dev, Henry (gần như COO)
    background: Làm Rift sau Quitter
  revenue:
    amount: 50000
    unit: other
    basis: monthly
    note: Video không nêu tiền tệ; 250K booking volume trong 30 ngày đầu
    q: is now doing 50K a month in revenue.
    ts: 00:01:03
    evidence: claimed
  pricing: null
  idea_origin: []
  scale_channels:
  - ugc_creators
  community_at_discovery: null
  demand_signal: null
  prior_failures: null
  unfair_advantage:
  - value: prior_success
    what: Đã làm Quitter trước, dùng lại 'same playbook'
    q: These are two different apps and yet with the same playbook, I was able to repeat my success.
    ts: 00:01:03
  time_to_revenue:
    first_dollar: null
    to_1k_mrr: null
    to_10k_mrr: null
    to_current: null
  first_users: []
  build: null
- id: menu-iq
  depth: mention
  product: 'Menu IQ: app chụp thực đơn nhà hàng rồi chấm và gợi ý món lành mạnh'
  what: Alex build trực tiếp trong video bằng AI để minh hoạ quy trình (onboarding, paywall, ASO, meme); chưa có kết quả, video dừng ở bước nộp
    duyệt
- id: reset
  depth: mention
  product: 'Reset: một app khác của Alex'
  what: 'Dùng để kể A/B test paywall: đẩy thanh toán qua Stripe thay Apple, và có hay không free trial'
- id: swingmax
  depth: mention
  product: 'Swingmax: app golf của học trò Alex (Lucas), giúp chơi giỏi hơn ngoài đời'
  what: Học trò tự quay video ngắn chép format golf đang viral
  revenue:
    amount: 10000
    unit: usd
    basis: other
    note: Tổng từ lúc mới bắt đầu tới dưới 2 tháng, lời Alex
    q: he made over $10,000 from being a from being like a complete beginner to $10,000 in under two months.
    ts: 00:34:41
    evidence: claimed
  scale_channels:
  - founder_led_content
- id: school-friend-app
  depth: mention
  product: App của một bạn học Alex (không nêu tên), dựng trong một cuối tuần
  what: Có hàng chục nghìn view nhưng chỉ vài chục đô; viết lại onboarding dài hơn giữa tháng 6 thì MRR lên khoảng 2K vào tháng 9
  revenue:
    amount: 2000
    unit: usd
    basis: mrr
    q: his MR climbed to around $2,000 in September
    ts: 02:31:54
    evidence: claimed
- id: brain-buddy
  depth: mention
  product: 'Brain Buddy: app bỏ porn có sẵn khi Alex làm Quitter'
  what: Ví dụ ngách đã có tiền; Alex chép onboarding của nó và đổi sang tệp khách trẻ hơn
  revenue:
    amount: 100000
    unit: usd
    basis: monthly
    note: Ước tính Sensor Tower Alex đọc trên màn hình
    q: So Brain Buddy here, it was making around 100K a month.
    ts: 00:28:36
    evidence: claimed
- id: opal
  depth: mention
  product: 'Opal: app chặn màn hình'
  what: Ví dụ app quá lớn để cạnh tranh trực diện
  revenue:
    amount: 500000
    unit: usd
    basis: monthly
    note: Sensor Tower, Alex nói nửa triệu đến 1 triệu/tháng; ghi cận dưới
    q: Wow, they're doing half a million to a million a month.
    ts: 00:31:31
    evidence: claimed
- id: flighty
  depth: mention
  product: 'Flighty: app theo dõi chuyến bay (auto-caption ghi ''Flight Ty'')'
  what: App lớn hút hết người có intent cao; các app theo dõi chuyến bay khác dưới 5K
  revenue:
    amount: 1000000
    unit: usd
    basis: monthly
    note: Sensor Tower, theo lời Alex
    q: Flight Ty is doing a million a month, but look at these other flight trackers.
    ts: 00:33:08
    evidence: claimed
- id: hushtap
  depth: mention
  product: 'Hushtap: app ''lock in'' chép Opal và Brick'
  what: Launch đúng lúc Opal đang lên, thất bại rồi pivot sang app khác
- id: cali
  depth: mention
  product: '''Cali'' (auto-caption): công ty của Zach, bạn cùng phòng của Alex; có thể là Cal AI, chưa xác minh'
  what: Ví dụ scale bằng hàng chục tới hàng trăm micro creator fitness; Alex kể 20 triệu lượt tải, về sau khoảng $5 triệu/tháng
  revenue:
    amount: 1000000
    unit: usd
    basis: monthly
    note: 0 lên 1 triệu/tháng trong dưới 8 tháng, Alex kể lại; ở 06:04:28 Alex nói đã lên khoảng $5 triệu/tháng
    q: they went from zero to, you know, a million a month in under eight months
    ts: 03:35:45
    evidence: claimed
  scale_channels:
  - influencer_paid
steps:
- stage: monetize
  ts: 00:06:07
  case: quitter
  tactic: g4-pricing-paywall
  threshold: tỉ lệ trả tiền từ 9% lên 25% (100 người tải ban đầu)
  what: 'Sửa onboarding và giá trước khi đẩy thêm lượt tải: tỉ lệ trả tiền từ 9% lên 25% (theo lời Alex).'
- stage: build
  ts: 00:17:31
  case: quitter
  threshold: 2–3 ngày build MVP
  what: 'Build MVP trong khoảng 2–3 ngày: chỉ tính năng tối thiểu (ví dụ content blocker), chưa polish, rồi launch.'
- stage: launch
  ts: 00:18:41
  case: quitter
  tactic: g1-first-10-users
  tactic_note: Alex nói Reddit hoặc làm video TikTok để kéo lượt tải đầu; TikTok thuộc g3 nhưng câu này gom chung
  what: Sau khi launch, vào Reddit hoặc làm video TikTok để kéo lượt tải đầu tiên.
- stage: find-idea
  ts: 00:24:54
  case: quitter
  what: 'Tìm ý tưởng taboo từ nỗi đau riêng: tự hỏi điều mình đang vật lộn nhưng ngại kể với bạn bè.'
  tactic: s5-insider
  tactic_note: Alex chọn nỗi đau mình hiểu từ bên trong, không phải nghề hay đam mê
- stage: find-idea
  ts: 00:25:06
  case: quitter
  what: 'Tự kiểm sức trả tiền: hỏi mình có trả 30 USD/năm để nỗi đau biến mất không; có thì ý tưởng có thể đúng.'
  tactic: other
  tactic_note: Câu hỏi nội tâm, không phải khảo sát hay tiền thật nên không khớp s7 hay s10
  threshold: 30 USD/năm
- stage: find-idea
  ts: 00:27:04
  tactic: s1-revenue-spy
  tool: Sensor Tower
  what: Gõ đúng từ khoá người ta tìm (ví dụ 'quit porn', 'bipolar') rồi xem danh sách app có từ khoá trong tiêu đề (Alex nói khoảng một tá app).
- stage: find-idea
  ts: 00:27:21
  tactic: s1-revenue-spy
  tool: Sensor Tower
  threshold: 'đa số app dưới 5K tải và dưới 5K doanh thu: Alex khuyên không vào ngách không có tiền chảy'
  what: Đọc cột doanh thu trước tiên; nếu đa số app trong danh sách còn rất nhỏ thì bỏ ngách đó.
- stage: find-idea
  ts: 00:29:10
  case: brain-buddy
  tactic: s1-revenue-spy
  tool: Sensor Tower
  threshold: có ít nhất 1 app đang ra tiền (ví dụ Brain Buddy khoảng 100K/tháng)
  what: 'Coi app đang ra tiền trong ngách là tín hiệu tốt: có sẵn onboarding và paywall để học, và có người đang tìm kiếm.'
- stage: find-idea
  ts: 00:29:43
  case: quitter
  tactic: s11-copy-or-localize-proven
  tactic_note: Alex nói 'brain bodies' (ASR, có thể là Brain Buddy). Ngữ cảnh gần Quitter nhưng video không gọi tên app ở câu này
  what: Chép onboarding của app đã ra tiền, thêm góc tệp khách trẻ hơn và đưa qua short form; Alex nói làm vậy ra nhiều tiền.
- stage: find-idea
  ts: 00:31:47
  tactic: s1-revenue-spy
  tool: Sensor Tower
  threshold: 'app cùng ngách khoảng 0,5–1 triệu USD/tháng: tránh cạnh tranh trực diện'
  what: Né app quá lớn (Opal, Flighty) vì người có nhu cầu cao đã có app; chỉ vào khi tìm được góc hẹp.
- stage: find-idea
  ts: 00:34:41
  case: swingmax
  tactic: s9-niche-narrowing
  what: Học trò tìm ngách golf có app bán tốt nhưng thiếu app giúp chơi giỏi hơn ngoài đời, rồi làm app đó.
- stage: find-idea
  ts: 00:35:48
  case: hushtap
  tactic: s11-copy-or-localize-proven
  tactic_note: 'Chép app đang lên (Opal) đúng lúc nó đang tăng mạnh: Alex nói không có chỗ thắng'
  what: Chép kiểu stay-focused app đúng lúc Opal đang tăng mạnh; app thất bại rồi pivot. Alex khuyên nghiên cứu nền tảng trước khi launch.
- stage: find-idea
  ts: 00:36:26
  tactic: s15-idea-filter-criteria
  what: 'Lọc ý tưởng: loại ý tưởng mà người dùng quen với app miễn phí khổng lồ, vì paywall khó giữ kể cả khi ý tưởng tốt.'
- stage: grow
  ts: 00:38:33
  case: quitter
  tactic: g11-positioning-messaging
  what: 'Định vị lại: đổi app cai porn từ kiểu trị liệu cringe sang app ''mission'' hiện đại cho thế hệ của mình.'
- stage: find-idea
  ts: 00:49:55
  case: menu-iq
  what: 'Chốt ý tưởng ngay trong lúc soạn prompt: thử vài ''pain point'' (có cả động lực) rồi chọn ''diet'', tức món lành mạnh trên menu nhà hàng;
    đoạn này không thấy bước kiểm chứng nhu cầu nào trước khi build.'
  tactic: other
  tactic_note: Chốt nhanh theo cảm giác, không có s1, s3 hay s10 trong đoạn này.
- stage: monetize
  ts: 00:53:39
  case: menu-iq
  what: 'Đặt paywall chặn cổng vào app: sau onboarding và xin đánh giá App Store, người dùng phải thanh toán thành công thì mới vào được app.'
  tactic: g4-pricing-paywall
- stage: find-idea
  ts: 01:11:02
  case: menu-iq
  what: Dùng video YouTube của Brian Johnson về McDonald's (5,5 triệu lượt xem) làm tín hiệu quan tâm đến ăn lành mạnh; Alex tự nói ngách này
    'chưa phải thị trường đang tăng'.
  tactic: s4-tiktok-comment-mining
  tactic_note: Chỉ đọc lượt xem video của người khác, không đọc comment; không phải đo nhu cầu của chính app.
- stage: find-idea
  ts: 01:12:16
  case: menu-iq
  what: 'Ý tưởng gắn với nỗi đau của chính founder: Alex hay ăn ngoài, mỗi lần vào nhà hàng muốn chụp menu ngay rồi hỏi AI món nào hợp mục tiêu.'
  tactic: s5-insider
  tactic_note: Founder thuộc nhóm khách (ăn ngoài nhiều), tự kể trong video; không có số liệu kiểm chứng với người khác.
- stage: launch
  ts: 01:33:25
  case: menu-iq
  what: Đổi tên từ 'menu AI' sang 'menu IQ' trước khi nộp, vì chữ 'AI' bị nhiều người ghét.
  tactic: g2-aso-seo-organic
- stage: launch
  ts: 01:45:08
  case: menu-iq
  what: Chọn 3 màn theo luồng 'Scan your menu' → 'Find best option' → 'See your macros'; nhóm từng màn rồi export free layers, Alex nói làm xong
    dưới 2 phút.
  tactic: g2-aso-seo-organic
- stage: launch
  ts: 01:53:00
  case: menu-iq
  what: Chọn subtitle 'Eat the best option' sau khi thử 'Eat clean', 'Stay healthy', 'Always pick the best option'; Alex nói làm lặp lại, chấp
    nhận chưa hoàn hảo lần đầu.
  tactic: g2-aso-seo-organic
- stage: launch
  ts: 01:55:29
  case: menu-iq
  what: Điền từ khoá App Store viết liền bằng dấu phẩy, không dấu cách, gồm cả tên đối thủ Menu Fit; copy danh sách rồi nhờ AI viết tiếp phần
    còn trống; thêm 'Oasis' (app ăn lành mạnh khác) vì còn chỗ.
  tactic: g2-aso-seo-organic
- stage: monetize
  ts: 02:04:31
  what: 'Gotcha: nhóm đăng ký mới phải được gửi kèm ít nhất một gói tự gia hạn nằm trong nhóm đó, nếu không Apple không cho nộp (Alex gặp lỗi
    này).'
  tactic: g4-pricing-paywall
  tool: App Store Connect
- stage: monetize
  ts: 02:09:26
  case: quitter
  what: Mở onboarding bằng thẻ chào mừng (khách cảm thấy vừa nhận được gì) rồi chuỗi câu hỏi cá nhân dài khoảng 16 đến 25 trang.
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 02:10:33
  case: quitter
  what: Thêm câu hỏi 'nghe về app từ đâu' có đáp án 'therapist' để app trông nghiêm túc hơn (Alex nói đây là cách tạo uy tín).
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 02:10:48
  case: quitter
  what: Thêm đáp án mồi 'Television' không có thật trong câu hỏi để bắt người bấm bừa; Alex nói đáp án bị chọn ít nhất thì dữ liệu còn lại đáng
    tin hơn.
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 02:11:28
  case: quitter
  what: Thêm màn 'phân tích' kết quả, thực chất là dữ liệu tĩnh (Alex nói gần như không tính toán), để tạo cảm giác uy tín; Alex nói giờ nên làm
    tốt hơn bằng AI.
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 02:13:18
  case: quitter
  what: Chuỗi slide giáo dục về tác hại của porn (phá não bộ, phá hỏng quan hệ, giảm ham muốn) để khách thấy cái xấu trước, rồi chuyển sang 'có
    đường hồi phục'.
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 02:15:21
  case: quitter
  what: Đặt cạnh nhau phần tốt và phần xấu trước paywall; Alex nói cách này giúp conversion tăng rất nhiều.
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 02:17:26
  case: quitter
  what: Xin đánh giá App Store ngay trong onboarding, trước khi người dùng dùng app; Alex nói nhờ vậy có khoảng 60.000 đánh giá 5 sao (claimed).
  tactic: other
  tactic_note: Xin rating ngay trong onboarding. Không ghi g4 vì mục tiêu là đánh giá store, không phải giá/paywall; không ghi g2 vì không phải
    tối ưu từ khoá/tiêu đề.
- stage: monetize
  ts: 02:20:34
  case: quitter
  what: Trang 'kế hoạch cá nhân' hẹn bỏ porn sau 90 ngày (không đặt mục tiêu 'tuần sau' để khỏi phi thực tế), đồng thời để neo giá.
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 02:21:22
  case: quitter
  what: 'Paywall có hai gói: 14.99 USD/tháng và 29.99 USD/năm. Alex so: 3 tháng × 14.99 ≈ 45 USD, nên gói năm được ''neo'' là lựa chọn rẻ hơn
    về cảm nhận.'
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 02:24:18
  case: quitter
  what: Thêm trang cuộn cuối gom mọi câu trả lời ngay trước paywall, vì khi tới trang này khách không quay lại onboarding được.
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 02:31:33
  case: school-friend-app
  what: Viết lại onboarding dài và chi tiết hơn (khoảng giữa tháng 6); sau đó doanh thu tăng, MRR lên khoảng 2K vào tháng 9.
  tactic: g4-pricing-paywall
  threshold: MRR khoảng 2K vào tháng 9
- stage: monetize
  ts: 02:38:34
  case: menu-iq
  what: Chụp màn hình onboarding Quitter (bản dài) và màn hình app hiện tại, đưa cho AI (ChatGPT Codex hoặc Claude) dựng lại onboarding theo cấu
    trúc và UI đó.
  tactic: g4-pricing-paywall
  tool: ChatGPT Codex / Claude
- stage: monetize
  ts: 02:45:59
  what: Chạy nhiều gói (tuần, tháng, năm) và nhiều mức giá (ví dụ 20, 30, 49, 100 USD/năm), tối ưu theo ARPU (doanh thu trên mỗi lượt tải) chứ
    không theo conversion.
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 02:47:17
  what: Chia traffic đều (33% mỗi bản), chạy đủ tuần hoặc tháng mới chọn; không chuyển 100% sau một ngày, vì một video viral có thể làm một mức
    giá trông thắng ảo.
  tactic: g4-pricing-paywall
  threshold: 33% mỗi bản
- stage: monetize
  ts: 02:51:40
  case: quitter
  what: 'Paywall giảm giá khi khách huỷ lúc sắp trả (quy trình Apple): gói ''special one-time gift'' 20 USD/năm, gốc 45 USD/năm, gần một nửa giá.
    Alex nói bản này mang phần lớn doanh thu của Quitter.'
  tactic: g4-pricing-paywall
  threshold: 20 USD/năm (gốc 45 USD/năm)
- stage: monetize
  ts: 03:00:45
  case: menu-iq
  what: Nhân bản paywall rồi chỉ đổi giá (39.99, rồi 69.99 USD/năm), giữ mọi thứ khác giống nhau để biết chắc giá là biến duy nhất.
  tactic: g4-pricing-paywall
  tool: Superwall
- stage: monetize
  ts: 03:04:13
  case: reset
  what: 'Test paywall giảm giá có và không free trial trên Reset: Alex đọc conversion 8.7% (không trial) và 37% (có trial), rồi kết luận theo
    doanh thu, không theo conversion.'
  tactic: g4-pricing-paywall
- stage: monetize
  ts: 03:05:14
  what: 'Đọc kết quả A/B bằng ARPU: bản nào có ARPU cao hơn là bản thắng, vì mỗi lượt tải kiếm được nhiều tiền hơn.'
  tactic: g8-funnel-measurement
- stage: monetize
  ts: 03:06:21
  what: Trong Superwall, tạo campaign 'transaction abandoned' (kích hoạt khi khách huỷ giao dịch), chọn template 'One time offer' và gắn gói rẻ
    nhất; Alex gợi ý thử gói khoảng 20 USD/năm.
  tactic: g4-pricing-paywall
  tool: Superwall
- stage: retain
  ts: 03:10:34
  case: quitter
  what: Thêm streak, nút panic, AI coach, cộng đồng để người dùng thấy mình gắn bó với app, từ đó giảm huỷ
  tactic: g5-retention
- stage: retain
  ts: 03:13:25
  case: quitter
  what: Cộng đồng trong app là thứ giữ chân lớn nhất; Alex ước đã cứu hàng chục đến hàng trăm nghìn gói bị huỷ (lời nói, không đo)
  tactic: g5-retention
- stage: grow
  ts: 03:18:14
  case: quitter
  what: Đăng bài trên r/nofap kể mình tự làm app cho chính mình, không chào bán; người tải và ủng hộ
  tactic: g1-first-10-users
- stage: grow
  ts: 03:19:32
  case: quitter
  what: Vì Reddit cấm tự quảng bá, comment dưới bài viral (ví dụ người vừa tái nghiện) theo kiểu đồng cảm rồi nhắc app như giải pháp cá nhân
  tactic: g1-first-10-users
- stage: grow
  ts: 03:21:11
  case: quitter
  what: 'Xen kẽ comment thường: nhắc app, rồi 7 comment thường, rồi 10 comment thường mới nhắc tiếp, để giảm nguy cơ mod ban'
  tactic: g1-first-10-users
  threshold: 7–10 comment thường giữa các lần nhắc
- stage: grow
  ts: 03:21:41
  case: menu-iq
  what: Tìm cộng đồng Reddit trong ngách kề (ví dụ healthy eating, hàng nghìn lượt xem), comment nhắc Menu IQ và lặp lại để có tải và bán đầu
    tiên
  tactic: g1-first-10-users
- stage: grow
  ts: 03:23:50
  case: rift
  what: 'Đặt từ khoá App Store gồm tên đối thủ và từ intent: flights, Sky Scanner, Google Flights, travel, cheap, hotels, AI, holiday'
  tactic: g2-aso-seo-organic
- stage: grow
  ts: 03:25:29
  what: Tự quay video ngắn của chính founder, không tốn tiền; nếu viral thì không nợ ai
  tactic: g3-organic-content-formats
  cost: 0 (tự quay)
- stage: grow
  ts: 03:26:14
  case: swingmax
  what: Học viên Lucas đăng 8 video, mỗi video khoảng 5–10 phút, cộng dồn khoảng 100 USD; Alex khuyên copy format golf đang viral rồi chèn app
  tactic: g3-organic-content-formats
  cost: 5–10 phút/video
- stage: grow
  ts: 03:28:50
  what: 'Đăng dày và lặp: đổi caption, font, khung hình; video nào đổi thì view tăng; ít tiền thì spam có kiểm soát để thử ý tưởng'
  tactic: g3-organic-content-formats
- stage: grow
  ts: 03:31:51
  case: cali
  what: Thay vì trả một mega creator, ký hàng chục đến hàng trăm micro creator (30k–200k follower) cùng ngách fitness
  tactic: g7-creator-ops
- stage: grow
  ts: 03:33:40
  case: quitter
  what: 'So sánh conversion: ads khoảng 10% tải thành trả trong ngày; influencer khoảng 1 trên 5; dùng số này chọn kênh'
  tactic: g8-funnel-measurement
- stage: grow
  ts: 03:34:10
  case: quitter
  what: 'Tính ROI trước khi ký: trả 1.000 USD cho 4 video (khoảng 250/video) ước 1 triệu view, ~10k tải, ~15k–30k doanh thu; ký tiếp nếu return
    lớn hơn chi phí'
  tactic: g7-creator-ops
  cost: 1.000 USD/4 video
  threshold: return > số tiền trả
- stage: grow
  ts: 03:38:08
  what: Ước view trung bình của creator qua khoảng 12 video gần nhất (ví dụ ~100k/video)
  tactic: g7-creator-ops
- stage: grow
  ts: 03:38:41
  what: 'Định giá theo CPM chuẩn 2 USD/1.000 view: 100k view = 200 USD/video, 4 video/tháng = 800 USD; dùng làm mức đề nghị ban đầu'
  tactic: g7-creator-ops
  threshold: CPM chuẩn 2 USD
- stage: grow
  ts: 03:40:13
  what: Khi creator xin cao hơn (ví dụ 1.5K/4 video), Alex chấp nhận thử để đo lãi/lỗ; sau nhiều deal mới biết CPM hoà vốn thật
  tactic: g7-creator-ops
- stage: grow
  ts: 03:41:02
  what: Thêm điều kiện tối thiểu 1,5 triệu view cho 4 video để giảm rủi ro creator đăng mà flop
  tactic: g7-creator-ops
  threshold: 1.5M view tối thiểu
- stage: grow
  ts: 03:42:18
  what: Trả trước 20% (ví dụ 5K), phần còn lại gắn với mốc 2.5 triệu view tối thiểu; giữ tiền mặt để ký thêm creator
  tactic: g7-creator-ops
  threshold: 2.5M view tối thiểu, trả trước 20%
- stage: grow
  ts: 03:43:46
  what: 'Điều khoản hợp đồng: mọi video đều có full usage rights để sau này chạy làm quảng cáo'
  tactic: g7-creator-ops
- stage: grow
  ts: 03:46:46
  what: 'Thưởng view: trả base cộng thưởng khi chạm mốc (ví dụ 10 triệu view thêm 15K); hoặc cap (6 triệu view thì 12K)'
  tactic: g7-creator-ops
  threshold: 10M view thưởng 15K
- stage: grow
  ts: 03:48:29
  what: Mở đầu DM bằng 'paid promo' ngay dòng đầu để không bị lẫn trong tin nhắn của fan (video ghi là 'paid probo', lỗi auto-caption)
  tactic: g7-creator-ops
  tool: DM (message requests)
- stage: grow
  ts: 03:49:42
  what: 'Tin nhắn ngắn: chào tên, giới thiệu team, nói đã xem content, rồi ''Let us know if you''re interested''; sau đó đẩy lên call'
  tactic: g7-creator-ops
- stage: grow
  ts: 03:52:41
  what: 'Brief video cho creator: app hiện trong 10–15 giây đầu, không bán quá, tên app nhìn thấy được; hiện muộn hoặc không hiện làm giảm conversion'
  tactic: g7-creator-ops
  threshold: 10–15 giây đầu
- stage: grow
  ts: 03:55:32
  what: 'Loại creator có audience quá trẻ (ví dụ 14 tuổi): trả khoảng 5K vẫn không có doanh thu, dừng hợp tác'
  tactic: g7-creator-ops
  cost: 5K
- stage: grow
  ts: 03:56:54
  what: 'Khi ngách chính hết đà (conversion giảm), mở sang ngách kề intent thấp hơn: quit porn, self-improvement, Christianity, gym'
  tactic: g7-creator-ops
  tactic_note: mở ngách kề cho creator
- stage: grow
  ts: 03:59:16
  tactic: g7-creator-ops
  tactic_note: marketplace UGC kết nối brand với creator
  what: Dùng nền tảng marketplace UGC (Sideshift) để tìm creator làm nội dung; Alex gọi là kênh yêu thích
- stage: grow
  ts: 04:00:58
  tactic: g7-creator-ops
  what: 'UGC: trả creator cố định khoảng 400 USD; mọi view sau đó là lãi vì đã cap; view của creator này có thể chuyển đổi tốt hơn'
  cost: 400 USD
- stage: grow
  ts: 04:04:38
  case: rift
  what: 'Chạy hai chiến dịch: ''real campaign'' (creator đang được trả thật) và ''discovery campaign'' (trang tuyển cho ứng viên mới), để tách
    creator thật khỏi người xin vào'
  tactic: g7-creator-ops
- stage: grow
  ts: 04:06:19
  case: rift
  what: Viết offer (mức trả, việc cần làm) rõ ràng trên trang tuyển; Alex coi đây là phần quan trọng nhất và khác nhau theo từng brand
  tactic: g7-creator-ops
- stage: grow
  ts: 04:08:36
  case: rift
  what: 'Tự động hoá: ứng viên đi qua automation tới form Tally, rồi tới trang đặt lịch ''onboarding call'' với đội ngũ'
  tactic: g7-creator-ops
  tool: Tally (form), automation
- stage: grow
  ts: 04:10:29
  case: rift
  what: 'Ưu tiên chất lượng hơn số lượng: 3-5 creator top lấy phần lớn view, nên onboarding call dùng để dạy creator cách viral'
  tactic: g7-creator-ops
- stage: grow
  ts: 04:15:31
  case: rift
  what: Creator phù hợp (ở Mỹ, hứng thú) được gửi creator handbook và mời vào Discord (nơi vận hành), rồi mới mời vào campaign thật để theo dõi
    view, duyệt video, trả tiền
  tactic: g7-creator-ops
  tool: Discord
- stage: grow
  ts: 04:16:14
  case: rift
  what: Trên Discord, sau khi creator đăng, Alex góp ý ngay công khai cho cả cộng đồng (ví dụ hook quá dài, nên dùng âm thanh trend hơn)
  tactic: g7-creator-ops
  tool: Discord
- stage: grow
  ts: 04:16:48
  case: rift
  what: 'Kênh ''wins'' trên Discord: đăng video viral của creator để cả nhóm có động lực và copy phong cách thắng'
  tactic: g7-creator-ops
  tool: Discord
- stage: grow
  ts: 04:17:24
  case: rift
  what: Khi một format viral, yêu cầu nhiều creator làm lại cùng format để nhân quy mô (Alex ước 20 creator cùng đăng); phong cách thắng sống
    khoảng 1-2 tuần
  tactic: g3-organic-content-formats
  tactic_note: Phần copy format là g3; phần yêu cầu creator làm theo là vận hành creator (g7).
- stage: grow
  ts: 04:18:38
  case: rift
  what: Họp nhóm creator bắt buộc 2 lần/tháng (khoảng 15 phút) để nhắc 'content wins' và chia sẻ style; creator không dự được thì Alex coi là
    không phù hợp
  tactic: g7-creator-ops
  threshold: 2 lần/tháng, khoảng 15 phút
- stage: grow
  ts: 04:21:06
  case: rift
  what: Trả creator 35 USD/video; điều kiện video phải về Rift và đạt tối thiểu 1.000 view; sau mốc đó trả thêm CPM 1 USD theo view
  tactic: g7-creator-ops
  cost: 35 USD/video + 1 USD CPM theo view sau mốc 1.000 view
- stage: grow
  ts: 04:24:18
  case: rift
  what: 'Thử CPM cao để học: thưởng thêm cho video đầu tiên đạt 1 triệu view ở Mỹ, rồi đo doanh thu của 1 triệu view để tính ngược CPM có lãi
    (ví dụ Alex: thu 3.000 USD, trả 1.000 USD, lãi 2.000 USD)'
  tactic: g7-creator-ops
  cost: thưởng tổng khoảng 2.500 USD (Alex nói)
  tactic_note: Số trong ví dụ 1 triệu view là 'let's say', minh hoạ.
- stage: grow
  ts: 04:26:18
  case: rift
  what: Đăng 2 bài/ngày trên cả TikTok, Instagram và Facebook để tăng reach ('triple dipping')
  tactic: g3-organic-content-formats
  tactic_note: Alex nói 'the structure that we do', chưa rõ là creator hay tài khoản brand đăng.
  threshold: 2 bài/ngày x 3 nền tảng
- stage: grow
  ts: 04:30:00
  case: rift
  what: Mở chiến dịch tiếng Tây Ban Nha (đã có 20 triệu view trong tháng); cần tìm một leader nói tiếng Tây Ban Nha để chạy như chiến dịch tiếng
    Anh
  tactic: g7-creator-ops
- stage: grow
  ts: 04:30:54
  case: rift
  what: Scale creator từ 20 lên khoảng 100, thêm campaign manager và 3-5 người lead dự án để góp ý theo style
  tactic: g7-creator-ops
  threshold: 20 -> khoảng 100 creator; 3-5 người lead
- stage: grow
  ts: 04:32:31
  case: rift
  what: 'Dựng biểu đồ tự theo dõi: tách view English/Spanish, số signup Rift, doanh thu theo ngày và chi phí campaign để tính return'
  tactic: g8-funnel-measurement
  tool: PostHog (hoặc Mixpanel)
- stage: grow
  ts: 04:33:23
  case: rift
  what: 'Quy tắc đo lãi theo ngày: so doanh thu trong ngày với chi phí trả view; doanh thu lớn hơn chi phí thì tiếp tục scale'
  tactic: g8-funnel-measurement
  threshold: doanh thu ngày > chi phí view ngày
  tactic_note: Ví dụ 1,5K chi phí và 5K doanh thu đều là 'let's say' (minh hoạ).
- stage: grow
  ts: 04:33:39
  case: rift
  what: Khi thiếu creator giỏi, tăng CPM có chủ đích để kéo creator từ brand khác; trước khi tăng phải tính CPM mới còn có lãi
  tactic: g7-creator-ops
- stage: grow
  ts: 04:36:27
  case: quitter
  what: Chạy quảng cáo Meta tối ưu theo sự kiện 'subscription start' (người dùng bắt đầu đăng ký) để thuật toán tìm người có hành vi giống
  tactic: g6-paid-ads
  tool: Meta Ads
- stage: grow
  ts: 04:37:32
  case: quitter
  what: Đưa video UGC đã viral của creator vào Meta ads để chạy tiếp ('double dip')
  tactic: g6-paid-ads
  tool: Meta Ads
- stage: grow
  ts: 04:38:05
  case: quitter
  what: Tăng ngân sách Meta khi đang có lãi (ROAS từ 1,01x), vì còn người renew về sau; ROAS thường giảm khi chi nhiều nên cần đổi creative
  tactic: g6-paid-ads
  threshold: ROAS từ 1.01x
  tactic_note: Bản chép lời ghi 'rorowaz'; theo ngữ cảnh đây là ROAS (suy từ ngữ cảnh, không chắc).
- stage: grow
  ts: 04:40:12
  case: quitter
  what: 'Bài học tự nhận: Quitter có lãi nhưng Alex không tăng ngân sách, giữ mức chi ''vài nghìn mỗi ngày'' trong thời gian dài'
  tactic: g6-paid-ads
  cost: '''a few thousand a day'' (đơn vị không nói rõ)'
- stage: grow
  ts: 04:45:42
  case: quitter
  what: Chuyển bài 'Quitter buys Pornhub' (10K like) thành bài 'Quitter mua OnlyFans' (auto-caption ghi 'Twitter') gắn với chủ đề đang nổi để
    viral hơn
  tactic: g3-organic-content-formats
- stage: grow
  ts: 04:47:47
  what: Tìm ý tưởng meme bằng cách soi các bài 'popular' của tài khoản Polymarket (tin tức hài, văn hoá đang nổi)
  tactic: g3-organic-content-formats
  tool: X (tài khoản Polymarket)
- stage: grow
  ts: 04:53:49
  case: quitter
  what: Bài viral trên X thường lan sang Instagram, TikTok, YouTube Shorts; Alex không đẩy TikTok và Shorts và nói lẽ ra nên làm
  tactic: g3-organic-content-formats
- stage: grow
  ts: 04:54:35
  case: quitter
  what: 'Nhắn các meme page Instagram đăng lại ''ASAP'': một page đăng sau khoảng một tuần, đạt 161K like; gói ''big package deal'' đăng trên
    nhiều page giá 10K (một page trong gói chỉ đạt 10K like)'
  tactic: g7-creator-ops
  cost: gói 10K USD (Alex nói)
- stage: grow
  ts: 05:04:08
  case: menu-iq
  what: Nhắn DM admin meme page trên X với nội dung 'Paid promo' và đề nghị làm meme về app; Alex chọn tài khoản có bài đạt nhiều like, thanh
    toán qua PayPal, một bài khoảng 100 USD
  tactic: g7-creator-ops
  tool: X DM; PayPal; Telegram
  cost: khoảng 100 USD/bài, trả qua PayPal
  tactic_note: Alex nói admin ở nước thu nhập thấp dễ thương lượng giá hơn; đây là cảm nhận cá nhân, không có số.
- stage: grow
  ts: 05:05:30
  case: menu-iq
  what: 'Meme đơn giản: ghép logo thương hiệu (McDonald''s) với logo app và một ảnh có sẵn; Alex nói làm vậy ''you will print'''
  tactic: g3-organic-content-formats
- stage: grow
  ts: 05:08:41
  case: rift
  tactic: g8-funnel-measurement
  what: 'Dựng dashboard PostHog so hai đường: lượt xem chiến dịch UGC trên Sideshift và signup Rift. Hai đường tương quan nên Alex coi Sideshift
    là kênh tốt và nói nên bớt thời gian cho Instagram.'
  tool: PostHog
- stage: grow
  ts: 05:10:05
  case: rift
  tactic: g8-funnel-measurement
  what: 'Xem dashboard cohort theo ngày signup (chọn 21/10): 2.7K signup ngày đó mang $120 doanh thu sau gần 2 tuần; Alex tự nhận là thấp.'
  tool: PostHog
- stage: grow
  ts: 05:10:19
  case: rift
  tactic: g7-creator-ops
  what: 'Tính lãi/lỗ theo đợt creator: trả khoảng $1,000 (Alex nói ''for example'') cho lượng signup đó, thu $120, nên lỗ khoảng 900 trước mắt;
    Alex vẫn chọn scale tiếp vì kỳ vọng cohort tăng theo thời gian.'
  cost: ~$1,000 cho creator (ví dụ Alex nêu)
- stage: monetize
  ts: 05:12:54
  tactic: other
  tactic_note: Đăng ký chương trình phí thấp của Apple (Small Business Program). Không khớp tactic nào trong vocab.
  tool: Apple Small Business Program
  threshold: Doanh thu (proceeds) dưới $1M/năm
  what: Tìm 'Apple small business program' trên Google, bấm link đầu tiên và enroll. Dev mới đủ điều kiện ngay; không đăng ký thì bị tính phí
    30% thay vì 15%.
- stage: grow
  ts: 05:20:40
  case: quitter
  tactic: g7-creator-ops
  tactic_note: Video gọi đây là 'công ty cũ' và không nêu tên trong đoạn này; ghi vào Quitter theo ngữ cảnh (cần đối chiếu).
  what: 'Ở công ty cũ (video không gọi tên, nhiều khả năng là Quitter): thuê một người làm distribution lương khoảng 6K/tháng, giao ''nghiên cứu
    các app khác'' rồi chờ; người này về sau tiêu hơn 50K/tháng ads, Alex bỏ qua hoá đơn 9 tháng, lỗ khoảng 450K'
  cost: ~6K/tháng lương; ads trên 50K/tháng (lúc cao nhất)
- stage: grow
  ts: 05:23:16
  case: rift
  tactic: g7-creator-ops
  what: 'Thuê người chạy UGC đầu tiên ở Rift: thất bại, 0 view, sa thải. Thuê người thứ hai thì cũng không ra view.'
- stage: grow
  ts: 05:23:59
  case: rift
  tactic: g7-creator-ops
  what: 'Alex tự học vai trò UGC: khoảng 2 tuần ngồi call 8 giờ/ngày cùng người mới, gửi video qua lại và trao đổi với người làm UGC khác; sau
    đó thêm khoảng 1 tuần rồi lùi ra.'
  cost: ~2 tuần x 8 giờ/ngày + ~1 tuần thêm (thời gian founder)
- stage: grow
  ts: 05:24:49
  case: rift
  tactic: g7-creator-ops
  what: Sau khi người mới tự chạy khoảng 1 tuần, campaign tiếng Anh và tiếng Tây Ban Nha đạt 17.6 triệu view (Alex nói).
- stage: scale
  ts: 05:27:26
  case: rift
  what: 'Giữ team Rift gọn: Nathan (UGC; Alex nói campaign của anh đạt 12 triệu view), Mario (chạy campaign tiếng Tây Ban Nha, view gần gấp đôi
    tiếng Anh), 2 dev, Henry (gần như COO, giúp xử lý kỹ thuật).'
- stage: scale
  ts: 05:28:43
  what: Alex và Henry sa thải 3–4 người vì lương tốn kém mà không tác động tới biểu đồ doanh thu.
- stage: scale
  ts: 05:34:18
  tool: Discord
  what: Tuyển người qua Discord server riêng có kênh tìm co-founder; Alex cho rằng người trong server có 'high intent' (quan tâm app, vào server,
    muốn kết nối).
- stage: scale
  ts: 05:36:57
  what: 'Khi gọi phỏng vấn: nói trước vai trò ''cực kỳ căng, chỉ dành cho hustler'' để lọc người chỉ muốn làm cho xong việc (Alex học cách này
    từ Zach/Cali).'
- stage: scale
  ts: 05:38:35
  what: 'Trả bằng equity khi chưa có tiền: người đầu tiên có thể được cấp tới 50% (ví dụ dev rất sớm), kèm vesting cliff 1 năm (rời hoặc bị sa
    thải trong năm đầu = 0%). Về sau founder giảm phần của mình để lập pool khoảng 40% cấp cho nhân viên (theo ví dụ Alex nêu).'
- stage: scale
  ts: 05:43:15
  what: 'Mức lương: tối thiểu 5K/tháng cho mọi nhân viên, tăng theo hiệu suất (ví dụ head of UGC từ 5K lên 8K mà không đụng equity). Người rất
    sớm có thể 1–2K/tháng ''để lấy kinh nghiệm''.'
  cost: tối thiểu 5K/tháng (đơn vị tiền không nói)
- stage: scale
  ts: 05:45:51
  case: quitter
  what: Đồng sáng lập với anh trai Chris (33% mỗi người) nhưng Alex làm gần hết việc; Alex giữ nguyên lương/equity cho Chris lâu năm, tích oán,
    và không thể gây áp lực như với nhân viên.
- stage: grow
  ts: 06:02:07
  tactic: g7-creator-ops
  what: 'Thuê agency chạy ads: pitch là retainer khoảng 5K/tháng cộng 1–10% ad spend. Alex thấy incentive lệch vì agency được lợi khi chi ads
    tăng, kể cả khi lợi nhuận giảm.'
  cost: 'pitch: 5K/tháng + 1–10% ad spend'
- stage: scale
  ts: 06:05:21
  what: 'Tính chi phí team: 5–6K/người/tháng, cộng lại khoảng 23K/tháng, tương đương phải lãi khoảng 1K/ngày chỉ để hoà vốn lương (chưa tính ROAS,
    phí Apple, phần mềm, domain).'
- stage: grow
  ts: 06:10:26
  tactic: g3-organic-content-formats
  what: 'Đăng hành trình thay vì pitch: post kiểu ''vừa lên hạng 19 trên charts'', khoe kết quả và doanh thu; một post đạt 1.2K like và 250K view,
    kéo theo nhiều comment, DM và follower.'
quotes:
- ts: 00:02:05
  who: Alex Slater
  stage: mindset
  theme:
  - revenue-first
  text: If you don't have some sort of strategy where downloads turn into sales, there's no real point of building it.
  vi: Nếu không có chiến lược biến lượt tải thành doanh thu thì không có lý do gì để build.
- ts: 00:05:33
  who: Alex Slater
  stage: mindset
  theme: []
  text: And the reason is distribution is the most important part of this business.
  vi: Lý do là phân phối (distribution) là phần quan trọng nhất của kinh doanh app.
- ts: 00:05:45
  who: Alex Slater
  stage: mindset
  theme:
  - builder-trap
  text: Typing to AI to build you an app is the easy part.
  vi: Gõ cho AI để làm app là phần dễ; phân phối, paywall, onboarding, giữ chân mới khó.
- ts: 00:07:45
  who: Alex Slater
  stage: mindset
  theme:
  - builder-trap
  text: I'm just going to build something else, right? Which is a common [ __ ] trap.
  vi: '''Tôi sẽ làm cái khác'' là một cái bẫy phổ biến, trong khi chỗ hỏng có thể là paywall, onboarding hoặc giá.'
- ts: 00:14:34
  who: Alex Slater
  stage: mindset
  theme:
  - persistence
  text: Like every failure gives you some bit of info and intel that brings you closer to the truth.
  vi: Mỗi thất bại cho thêm thông tin, đưa bạn gần sự thật hơn.
- ts: 00:15:11
  who: Alex Slater
  stage: mindset
  theme:
  - persistence
  text: Do not give up or drop it until you get one download.
  vi: Đừng bỏ app cho tới khi có một lượt tải; rồi nâng mục tiêu lên 10, 100, 1.000, 10.000.
- ts: 00:16:06
  who: Alex Slater
  stage: mindset
  theme:
  - focus-one-thing
  text: And attention is like 95% of the work, right?
  vi: Alex coi sự chú ý (lượt tải) là khoảng 95% công việc ở giai đoạn đầu.
- ts: 00:17:09
  who: Alex Slater
  stage: build
  theme:
  - ship-ugly
  text: The next thing is just don't be a perfectionist when you're building your app.
  vi: Đừng cầu toàn khi build app.
- ts: 00:17:31
  who: Alex Slater
  stage: build
  theme:
  - ship-ugly
  text: why are you perfecting and building for no one if you have no users or downloads?
  vi: Chưa có người dùng hay lượt tải thì đang hoàn thiện app cho ai?
- ts: 00:22:30
  who: Alex Slater
  stage: find-idea
  theme:
  - right-audience
  text: It's a high painoint problem that people don't really want to talk about out loud, right?
  vi: Ý tưởng taboo là nỗi đau lớn mà người ta không muốn nói to; Alex coi đây là loại ý tưởng bán tốt nhất.
- ts: 00:23:29
  who: Alex Slater
  stage: find-idea
  theme:
  - right-audience
  text: And what I really suggest when it comes to one of these taboo ideas is pick a problem that you understand.
  vi: Với ý tưởng taboo, hãy chọn nỗi đau bạn thực sự hiểu, nếu không bạn sẽ thiếu động lực và viết sai thông điệp.
- ts: 00:25:06
  who: Alex Slater
  stage: find-idea
  theme:
  - revenue-first
  text: And then would you pay to make it stop? Would you pay $30 a year to make it go away forever?
  vi: Bạn có trả để nỗi đau dừng lại không, kể cả 30 USD một năm? Nếu có, có thể bạn đã có ý tưởng đúng.
- ts: 00:28:02
  who: Alex Slater
  stage: find-idea
  theme:
  - revenue-first
  text: And I would probably recommend you not to get into the space that doesn't have any money flowing through it right now.
  vi: Alex khuyên không vào ngách chưa có tiền chảy qua.
- ts: 00:29:10
  who: Alex Slater
  stage: find-idea
  theme:
  - learn-from-others
  text: One, the fact they're making money is a great sign. It means that there's already money flowing through. there's already an onboarding
    and a pay wall that you can copy and get inspired by.
  vi: 'App đang ra tiền là tín hiệu tốt: đã có dòng tiền, có onboarding và paywall để học theo.'
- ts: 00:30:05
  who: Alex Slater
  stage: find-idea
  theme: []
  text: 100k a month isn't scary because there are billions of people in the world.
  vi: Doanh thu 100K/tháng của đối thủ không đáng sợ vì thế giới có hàng tỉ người.
- ts: 00:38:33
  who: Alex Slater
  stage: grow
  theme:
  - right-audience
  text: how do we make quitting porn cool?
  vi: 'Câu hỏi định vị: làm sao để cai porn trông thật cool với thế hệ của mình.'
- ts: 00:38:49
  who: Alex Slater
  stage: grow
  theme:
  - right-audience
  text: And you know what? I'm probably going to pay for it because I don't feel shamed.
  vi: Khi không thấy xấu hổ hay bị gán là trị liệu, người trẻ sẵn sàng trả tiền cho app cool (Alex mô tả cảm nhận của thế hệ mình).
- ts: 00:56:03
  who: Alex Slater
  stage: build
  theme:
  - ship-ugly
  text: Um all you need to do is get a product out there in the world. Um and just move forward, right?
  vi: Việc cần làm là đưa sản phẩm ra thế giới, rồi cứ tiến tiếp.
- ts: 00:58:14
  who: Alex Slater
  stage: build
  theme:
  - ship-ugly
  text: but again for the f for the final time I'm saying this you need to keep things simple and not over complicate it.
  vi: 'Nói lần cuối: giữ đơn giản, đừng làm phức tạp; cứ phát hành MVP.'
- ts: 01:00:49
  who: Alex Slater
  stage: mindset
  theme:
  - action-over-research
  text: Um, and so nothing should ever slow you down. You have super intelligence in your pocket, right?
  vi: Không gì được phép làm bạn chậm lại; bạn đang có siêu trí tuệ trong túi.
- ts: 01:04:24
  who: Alex Slater
  stage: launch
  theme: []
  text: If you launch a product that just doesn't work, you know, you're kind of a scammer and I don't want you to do that.
  vi: Ra một sản phẩm không chạy được thì bạn gần như là kẻ lừa đảo; tôi không muốn bạn làm vậy.
- ts: 01:04:59
  who: Alex Slater
  stage: build
  theme:
  - builder-trap
  text: So it's like developing a drug that no one needs, right? You don't want to spend three years doing it and perfecting it when no one needs
    it, right?
  vi: Giống như phát triển một loại thuốc chẳng ai cần; đừng mất ba năm hoàn thiện thứ không ai cần.
- ts: 01:13:42
  who: Alex Slater
  stage: build
  theme:
  - clarity
  text: I don't I think less is more in almost every instance. I don't think that having a bunch of elements on the screen is very useful.
  vi: Gần như lúc nào ít hơn cũng là nhiều hơn; một màn hình có nhiều thành phần thì không hữu ích.
- ts: 01:33:42
  who: Alex Slater
  stage: launch
  theme: []
  text: And a lot of people don't like AI, right? And so if if I can avoid the hate, then I'm just going to avoid the hate.
  vi: Nhiều người không thích AI; nếu tránh được sự ghét bỏ thì tôi sẽ tránh.
- ts: 02:08:18
  who: Alex Slater
  stage: mindset
  theme:
  - builder-trap
  text: So I just want to say the onboarding and the payw wall are the product. A lot of people they get caught up in trying to build this like
    perfect application and they spend you know weeks and months building refining changing the fonts changing how good the calorie tracker is,
    how accurate it is.
  vi: Onboarding và paywall chính là sản phẩm. Nhiều người cứ cố làm app hoàn hảo, tốn hàng tuần hàng tháng chỉnh font, chỉnh độ chính xác của
    app đếm calo.
- ts: 02:08:52
  who: Alex Slater
  stage: monetize
  theme:
  - revenue-first
  text: But honestly if we're focused on revenue in the short term none of that matters. The only product that any customers or any users will
    ever interact with until they pay is the onboarding and is the payw wall because that's what they can access for free.
  vi: Nếu đang ưu tiên doanh thu ngắn hạn thì phần lớn những thứ đó không quan trọng. Thứ duy nhất khách thấy trước khi trả tiền là onboarding
    và paywall.
- ts: 02:20:19
  who: Alex Slater
  stage: mindset
  theme: []
  text: That's pretty I don't know. I don't know. I still don't know how I feel about that morally, but we had it for a long time.
  vi: Alex vẫn chưa biết mình cảm thấy thế nào về mặt đạo đức khi bảo khách 'đầu tư vào bản thân' rồi bán gói, nhưng đã dùng nó rất lâu.
- ts: 02:20:55
  who: Alex Slater
  stage: monetize
  theme: []
  text: Well, there's two reasons. One, we didn't want to set unrealistic goals and make someone feel bad. And two, we were price anchoring the
    subscription.
  vi: 'Hai lý do: không muốn đặt mục tiêu phi thực tế làm người dùng thấy tệ, và để neo giá gói năm.'
- ts: 02:29:10
  who: Alex Slater
  stage: monetize
  theme: []
  text: But what we saw was one in four people actually paid and subscribed which is so insane.
  vi: Nhưng điều chúng tôi thấy là cứ 4 người thì 1 người thực sự trả tiền và đăng ký. Điên thật.
- ts: 02:30:14
  who: Alex Slater
  stage: monetize
  theme:
  - revenue-first
  text: I think onboarding was the most important part of our app and it is the quickest way to boost conversions.
  vi: Tôi nghĩ onboarding là phần quan trọng nhất của app, và là cách nhanh nhất để tăng conversion.
- ts: 02:30:44
  who: Alex Slater
  stage: monetize
  theme:
  - revenue-first
  text: If I had deleted the onboarding and I just shown a payw wall, I would have made I would have made zero.
  vi: Nếu xoá onboarding và chỉ có paywall, Alex nói sẽ gần như không kiếm được gì.
- ts: 02:31:00
  who: Alex Slater
  stage: mindset
  theme:
  - focus-one-thing
  text: And so if you are, you know, beginning and starting out, you need to obsess over onboarding.
  vi: Nếu bạn mới bắt đầu, bạn nên ám ảnh với onboarding.
- ts: 02:45:14
  who: Alex Slater
  stage: monetize
  theme:
  - many-bets
  text: Test everything because you do not know what the most optimal pricing your app should have. You do not know. No one knows.
  vi: Hãy test mọi thứ, vì bạn không biết mức giá tối ưu cho app của mình là bao nhiêu. Không ai biết.
- ts: 02:45:26
  who: Alex Slater
  stage: monetize
  theme:
  - learn-from-others
  text: And you are fool to just copy. It's very easy to go and look at Twitter and Cali and be like, look, they charge $29.99 a year. That must
    be optimal.
  vi: Chép y nguyên là dại. Dễ thấy 'Twitter' (phiên âm, ý là Quitter) hay Cali thu 29.99 USD/năm rồi nghĩ đó là giá tối ưu; nhưng mỗi app khác
    nhau.
- ts: 02:46:51
  who: Alex Slater
  stage: monetize
  theme:
  - revenue-first
  text: This is a, you know, cash flow game. Apps are, you know, our business at the end of the day. Why would we not want to maximize for revenue?
  vi: Đây là trò chơi dòng tiền. App là doanh nghiệp của mình, vậy sao không tối đa hoá doanh thu?
- ts: 02:48:59
  who: Alex Slater
  stage: monetize
  theme:
  - persistence
  text: And so don't be quick to um changing to 100% on any pricing. You need some time to let it sit and get real results.
  vi: Đừng vội chuyển 100% sang một mức giá; cần thời gian để kết quả thật sự lộ ra.
- ts: 02:50:40
  who: Alex Slater
  stage: monetize
  theme:
  - revenue-first
  text: Now, this funny enough made us the most revenue out of any other payw wall, even our main one, right?
  vi: Paywall giảm giá này (exit discount) mang nhiều doanh thu nhất trong mọi paywall, kể cả paywall chính.
- ts: 02:52:24
  who: Alex Slater
  stage: monetize
  theme: []
  text: So, this brought in most of Quitter's revenue and it's an essential part of the stack because if we like zoom out a little bit and think
    about it, they go through app store download on boarding, fill out the questionnaire, then they click, they see the payw wall, they click
    subscribe, they cancel, then they get to this one.
  vi: 'Paywall giảm giá mang phần lớn doanh thu Quitter và là mắt xích thiết yếu: khách tải app, làm khảo sát, thấy paywall, bấm đăng ký, rồi
    huỷ, và tới đây.'
- ts: 02:53:45
  who: Alex Slater
  stage: monetize
  theme:
  - risk-and-leap
  text: Um, and when we run this test, I thought like, [ __ ] it, no one's going to trust it. No one's going to do it.
  vi: Khi chạy test thanh toán qua Stripe, Alex nghĩ 'kệ, chẳng ai tin đâu'. Kết quả thì ngược lại.
- ts: 03:05:14
  who: Alex Slater
  stage: monetize
  theme:
  - revenue-first
  text: Um, and the main thing you want to be looking at when you're reviewing your pay walls is the ARPU number.
  vi: Khi xem paywall, thứ quan trọng nhất là con số ARPU.
- ts: 03:08:25
  who: Alex Slater
  stage: monetize
  theme:
  - focus-one-thing
  text: um not just the price but these are way smaller levers maybe like 5 10% gains whereas pricing could be 20 30 50 100% gains so I would
    always focus on the big levers first
  vi: Ngoài giá, các đòn bẩy nhỏ (màu, ngôn ngữ, ảnh) chỉ tăng khoảng 5 đến 10%, còn giá có thể tăng 20 đến 100%. Nên luôn ưu tiên đòn bẩy lớn.
- ts: 03:09:42
  who: Alex Slater
  stage: retain
  theme: []
  text: I think because it was sitting on the fact that you can solve your issues, the cancellation rate is just going to be really high.
  vi: Tỉ lệ huỷ cao vì app giải quyết được vấn đề, nên người ta huỷ khi hết cần; đây là vấn đề của mô hình kinh doanh
- ts: 03:12:27
  who: Alex Slater
  stage: retain
  theme: []
  text: So, retention is amazing because you don't want to play this leaky bucket game where every new person you acquire, you can never monetize
    again.
  vi: 'Giữ chân quan trọng vì không muốn chơi trò xô thủng: người mới nào cũng phải tìm lại'
- ts: 03:13:41
  who: Alex Slater
  stage: retain
  theme: []
  text: And I know we saved so many like hund tens of thousands if not hundreds of thousands of, you know, cancelled subscriptions just because
    of our community.
  vi: Cộng đồng được Alex cho là cứu rất nhiều gói bị huỷ (lời nói, không đo)
- ts: 03:14:31
  who: Alex Slater
  stage: retain
  theme: []
  text: But as soon as you start getting a lot of subscribers, this is when the product matters
  vi: Khi có nhiều subscriber, sản phẩm mới quan trọng; trước đó onboarding và paywall quyết định
- ts: 03:21:11
  who: Alex Slater
  stage: grow
  theme: []
  text: But if you have quitter and then you have like seven normal comments and then quitter, seven normal comments, 10 normal comments, then
    quitter, even though it takes more time, um, there's a lower likelihood you get banned and the more money you can squeeze from the community.
  vi: 'Xen comment thường giữa các lần nhắc: chậm hơn nhưng ít bị ban và kiếm được nhiều hơn'
- ts: 03:24:05
  who: Alex Slater
  stage: grow
  theme: []
  text: And I did no marketing online. I wouldn't bet on this.
  vi: Alex không làm marketing online, nhưng ông không chắc đây là cách lặp lại được
- ts: 03:31:22
  who: Alex Slater
  stage: grow
  theme: []
  text: you have as much like attention and and power in the health and fitness niche as what Kylie Jenner would have but for a fraction of the
    price.
  vi: Nhiều micro creator trong một ngách cộng lại có sức ảnh hưởng ngang mega creator với giá thấp hơn nhiều
- ts: 03:33:40
  who: Alex Slater
  stage: grow
  theme: []
  text: Um, and so every time we've worked with an influencer, we had a way higher conversion rate than than if we had if we were running ads,
    for example.
  vi: Creator có tỉ lệ chuyển đổi cao hơn ads (lời nói, không đo)
- ts: 03:40:45
  who: Alex Slater
  stage: grow
  theme: []
  text: Um, you know, maybe over the course of 100 deals, you realize your CPM is actually more like uh like CPM for profitability is actually
    more like $3 CPM.
  vi: Sau nhiều deal, CPM hoà vốn thật có thể cao hơn mức chuẩn (~3 USD)
- ts: 03:43:46
  who: Alex Slater
  stage: grow
  theme: []
  text: You should always say for every video that we work with you as a partner in, we get full usage rights.
  vi: Luôn đòi full usage rights trong hợp đồng để dùng video làm quảng cáo sau này
- ts: 03:44:18
  who: Alex Slater
  stage: grow
  theme: []
  text: And one single creator video made us $40,000 in a day.
  vi: Một video creator mang về 40K trong một ngày (lời nói, không đo)
- ts: 03:48:29
  who: Alex Slater
  stage: grow
  theme: []
  text: The first thing, and this has been pioneered by me and Zach, is just say paid probo on the first line because influencers, they get tons
    and tons of DMs.
  vi: Dòng đầu tin nhắn nên có 'paid promo' vì creator nhận rất nhiều DM
- ts: 03:49:12
  who: Alex Slater
  stage: grow
  theme: []
  text: So, having paid promo catches their attention amongst the sea of fans messaging them.
  vi: Nói rõ là có trả tiền giúp creator không bỏ qua tin nhắn
- ts: 03:52:41
  who: Alex Slater
  stage: grow
  theme: []
  text: Not straight away. Not straight away because it's going to nuke um how viral it goes.
  vi: 'Đừng hiện app ngay đầu video: làm giảm khả năng viral'
- ts: 03:56:03
  who: Alex Slater
  stage: grow
  theme: []
  text: But his audience was so young, they couldn't afford to pay the subscription.
  vi: Creator có audience quá trẻ thì views không có giá trị với app trả tiền
- ts: 04:03:34
  who: Alex Slater
  stage: grow
  theme:
  - revenue-first
  text: Maybe memes is a close second, but UGC is my favorite channel. It's just a lot more fun. There's a higher return than ads.
  vi: Meme về nhì, UGC là kênh yêu thích; vui hơn và có lợi nhuận cao hơn quảng cáo (theo Alex).
- ts: 04:10:47
  who: Alex Slater
  stage: grow
  theme:
  - right-audience
  text: Getting ones that actually get views, those are the ones that matter.
  vi: Điều quan trọng là lấy được creator thật sự có view, không phải số lượng creator.
- ts: 04:19:59
  who: Alex Slater
  stage: grow
  theme:
  - right-audience
  text: more creators doesn't equal better. Having a smaller group of creators that actually get views is way more beneficial.
  vi: Nhiều creator không có nghĩa là tốt hơn; nhóm nhỏ creator có view thì có lợi hơn nhiều.
- ts: 04:26:07
  who: Alex Slater
  stage: grow
  theme: []
  text: Try listen to creators. they push back, maybe increase the numbers and like just bite your tongue
  vi: Lắng nghe creator; nếu họ phản đối thì có thể tăng con số, chịu đựng cho đến khi có chương trình creator ổn định.
- ts: 04:26:18
  who: Alex Slater
  stage: grow
  theme:
  - revenue-first
  text: When you have a creator program, you need to get your million views on a single video to measure your actual return and see if you're
    profitable.
  vi: Khi đã có chương trình creator, cần một video đạt 1 triệu view để đo lợi nhuận thật.
- ts: 04:32:12
  who: Alex Slater
  stage: grow
  theme:
  - revenue-first
  text: And scale is just consistent shots on target.
  vi: 'Scale chính là số lần bắn trúng đều đặn: nhiều creator thì nhiều cơ hội viral.'
- ts: 04:38:05
  who: Alex Slater
  stage: grow
  theme:
  - revenue-first
  text: Um, and I'm still getting users, right? Um, and scale is all that matters.
  vi: Miễn còn người dùng và đang có lãi thì cứ tăng ngân sách, vì scale là tất cả (theo Alex).
- ts: 04:40:12
  who: Alex Slater
  stage: grow
  theme: []
  text: and yeah I just like I just never fought to scale even though it was profitable which is stupid because I wasted a lot of time sitting
    around the same benchmark in revenue.
  vi: 'Alex tự nhận sai lầm: có lãi nhưng không đòi scale, nên mất nhiều thời gian ở cùng một mức doanh thu.'
- ts: 04:49:50
  who: Alex Slater
  stage: grow
  theme: []
  text: you just need to get obsessed over like what is cultural and see how it applies to you.
  vi: Phải ám ảnh với văn hoá đang hot rồi xem nó áp dụng vào sản phẩm của bạn thế nào.
- ts: 04:53:27
  who: Alex Slater
  stage: grow
  theme: []
  text: So yeah, if a post goes viral once, it will probably go viral again. And this is huge.
  vi: Bài đã viral trên một nền tảng thì có khả năng viral lại ở nền tảng khác (theo Alex).
- ts: 04:55:50
  who: Alex Slater
  stage: grow
  theme:
  - revenue-first
  text: And just for a few $100, if I come up with something funny enough, I can make 100k plus from $100, right?
  vi: Chỉ vài trăm đô cho một meme đủ hài là có thể kiếm 100K trở lên (theo Alex).
- ts: 04:56:23
  who: Alex Slater
  stage: grow
  theme: []
  text: Always be going against the current and you should be following playbooks but if you can get really good at memes you will make a lot
    of money
  vi: Đi ngược dòng nhưng vẫn theo playbook; giỏi meme thì kiếm được nhiều tiền (theo Alex).
- ts: 05:11:00
  who: Alex Slater
  stage: grow
  theme:
  - revenue-first
  text: if I can trade $1 for $130, then I'm going to do that every [ __ ] time, right?
  vi: Nếu tôi có thể đổi $1 lấy $130 thì tôi sẽ làm vậy mọi lúc.
- ts: 05:20:09
  who: Alex Slater
  stage: scale
  theme:
  - action-over-research
  text: So never hire before you learn the role yourself.
  vi: Vì vậy đừng bao giờ tuyển người trước khi bạn tự học vai trò đó.
- ts: 05:25:40
  who: Alex Slater
  stage: scale
  theme: []
  text: Now, imagine an employee you've hired and you've given him like 5%. Right? He's going to care 20 times less than you.
  vi: Hãy tưởng tượng nhân viên bạn thuê chỉ được 5%, anh ta sẽ quan tâm ít hơn bạn 20 lần.
- ts: 05:26:54
  who: Alex Slater
  stage: scale
  theme:
  - action-over-research
  text: Because if you don't learn it yourself, if you're not putting in the [ __ ] hours, you will never know what it takes.
  vi: Vì nếu bạn không tự làm, không bỏ công sức, bạn sẽ không bao giờ biết việc đó cần gì.
- ts: 05:33:02
  who: Alex Slater
  stage: grow
  theme: []
  text: This is why personal brand really matters and you should build it early because now you know I I I also struggled as that kid, right?
  vi: Đó là lý do thương hiệu cá nhân thực sự quan trọng và nên xây sớm; tôi cũng từng là đứa trẻ vật lộn như vậy.
- ts: 05:35:58
  who: Alex Slater
  stage: scale
  theme:
  - passion-fuel
  text: Those people are the ones you want to watch. Those people are the great ones before they become great.
  vi: Đó là những người bạn nên để ý; họ là những người giỏi trước khi họ thành giỏi.
- ts: 05:36:57
  who: Alex Slater
  stage: scale
  theme: []
  text: You always have to scare them. explain the role is super super intense and only for hustlers.
  vi: 'Bạn luôn phải làm họ hơi sợ: giải thích vai trò cực kỳ căng và chỉ dành cho người hustler.'
- ts: 05:41:40
  who: Alex Slater
  stage: scale
  theme:
  - revenue-first
  text: as you grow your company, it is smarter to just pay people.
  vi: Khi công ty lớn lên, trả tiền cho người làm việc là lựa chọn khôn ngoan hơn.
- ts: 05:49:31
  who: Alex Slater
  stage: scale
  theme: []
  text: The biggest mistake that will kill your team is working with B and C players.
  vi: Sai lầm lớn nhất sẽ giết team là làm việc với người hạng B và C.
- ts: 05:55:54
  who: Alex Slater
  stage: scale
  theme: []
  text: Never hire agencies. Their incentives are never going to be aligned with your company and they are more focused on getting more clients.
  vi: Đừng bao giờ thuê agency. Động cơ của họ không bao giờ khớp với công ty bạn, họ tập trung vào việc có thêm khách.
- ts: 06:01:22
  who: Alex Slater
  stage: scale
  theme:
  - learn-from-others
  text: And lastly, you know, you can't outsource greatness.
  vi: Cuối cùng, bạn không thể thuê ngoài sự xuất sắc.
- ts: 06:06:15
  who: Alex Slater
  stage: scale
  theme:
  - revenue-first
  text: Just because you're making 1k, 30k a month, doesn't mean you're a goat.
  vi: Chỉ vì bạn kiếm được 1K hay 30K một tháng không có nghĩa là bạn giỏi nhất.
rules: []
numbers:
- ts: 00:00:30
  metric: 'Quitter (phần mở đầu gọi là ''my first app''): doanh thu tháng đầu'
  value: 30000
  unit: usd
  evidence: claimed
- ts: 00:00:30
  metric: 'Quitter: lượt tải sau 9 tháng (nay trên 2 triệu)'
  value: 1000000
  unit: downloads
  evidence: claimed
- ts: 00:00:30
  metric: 'Quitter: thời gian build (ngày)'
  value: 10
  unit: days
  evidence: claimed
- ts: 00:01:03
  metric: Doanh thu năm 2025 (không nêu tiền tệ; gán cho Quitter vì câu sau gọi Rift là app thứ hai)
  value: 4200000
  unit: other
  evidence: claimed
- ts: 00:01:03
  metric: 'Rift: booking volume 30 ngày đầu (đơn vị không nêu)'
  value: 250000
  unit: other
  evidence: claimed
- ts: 00:01:03
  metric: 'Rift: doanh thu hiện tại mỗi tháng'
  value: 50000
  unit: usd_per_month
  evidence: claimed
- ts: 00:05:45
  metric: 'Quitter (auto-caption ghi ''Twitter''): doanh thu khoảng mỗi tháng khi funnel còn yếu'
  value: 10000
  unit: usd_per_month
  evidence: claimed
- ts: 00:06:07
  metric: 'Quitter: tỉ lệ người tải trả tiền ban đầu, mẫu 100 người (ảnh chụp trong video)'
  value: 9
  unit: percent
  evidence: measured
- ts: 00:06:07
  metric: 'Quitter: tỉ lệ người tải trả tiền sau khi chỉnh onboarding và giá'
  value: 25
  unit: percent
  evidence: claimed
- ts: 00:12:42
  metric: 'Quitter: mục tiêu lượt tải đầu tiên'
  value: 1000
  unit: downloads
  evidence: claimed
- ts: 00:13:15
  metric: 'Quitter: đạt khoảng 5.000–6.000 (ngữ cảnh ''hit that'')'
  value: 5000
  unit: downloads
  evidence: claimed
- ts: 00:17:31
  metric: Thời gian build MVP (2–3 ngày, ghi giá trị thấp)
  value: 2
  unit: days
  evidence: claimed
- ts: 00:25:06
  metric: 'Ngưỡng tự hỏi: trả để nỗi đau biến mất (USD/năm)'
  value: 30
  unit: usd
  evidence: opinion
- ts: 00:27:38
  metric: 'Đa số app cùng keyword: dưới 5K tải và dưới 5K doanh thu (kỳ không rõ)'
  value: 5000
  unit: usd
  evidence: measured
- ts: 00:28:36
  metric: 'Brain Buddy: doanh thu khoảng 100K/tháng (Sensor Tower trên màn hình)'
  value: 100000
  unit: usd_per_month
  evidence: measured
- ts: 00:31:31
  metric: 'Opal: nửa triệu đến 1 triệu/tháng (Sensor Tower, theo lời; ghi giá trị thấp)'
  value: 500000
  unit: usd_per_month
  evidence: measured
- ts: 00:33:08
  metric: 'Flighty: khoảng 1 triệu/tháng'
  value: 1000000
  unit: usd_per_month
  evidence: claimed
- ts: 00:33:08
  metric: 'Các app theo dõi chuyến bay khác cùng ngách: dưới 5K'
  value: 5000
  unit: usd_per_month
  evidence: claimed
- ts: 00:34:41
  metric: 'Swingmax (học trò): trên 10K trong dưới 2 tháng'
  value: 10000
  unit: usd
  evidence: claimed
- ts: 00:59:24
  metric: thời gian AI build bản đầu, thực tế (phút)
  value: 40
  unit: minutes
  evidence: claimed
- ts: 01:50:15
  metric: thời gian từ lúc bắt đầu đến khi app đã upload (phút, Alex gọi là một giờ)
  value: 60
  unit: minutes
  evidence: claimed
- ts: 02:18:42
  metric: 'Quitter: số đánh giá 5 sao App Store (Alex nói khoảng 60.000)'
  value: 60000
  unit: count
  evidence: claimed
- ts: 02:21:22
  metric: 'Quitter: giá gói tháng trên paywall'
  value: 14.99
  unit: usd
  evidence: claimed
- ts: 02:23:15
  metric: 'Quitter: giá gói năm lúc launch'
  value: 44.99
  unit: usd
  evidence: claimed
- ts: 02:23:15
  metric: 'Quitter: giá gói năm cuối cùng sau nhiều test'
  value: 29.99
  unit: usd
  evidence: claimed
- ts: 02:29:10
  metric: 'Quitter: tỉ lệ người tới paywall cuối onboarding trả tiền (Alex nói khoảng 1/4 = 25%)'
  value: 25
  unit: percent
  evidence: claimed
- ts: 02:29:32
  metric: 'Tỉ lệ trả tiền trung bình ngành theo Alex: 5 đến 10% (ghi cận dưới)'
  value: 5
  unit: percent
  evidence: claimed
- ts: 02:30:28
  metric: 'Quitter: số lượt tải (Alex nói 2 triệu)'
  value: 2000000
  unit: downloads
  evidence: claimed
- ts: 02:31:54
  metric: 'School-friend app: MRR (transcript ghi ''MR'') khoảng tháng 9'
  value: 2000
  unit: usd_per_month
  evidence: claimed
- ts: 02:43:12
  metric: Thời gian Alex vận hành Quitter (2 năm)
  value: 24
  unit: months
  evidence: claimed
- ts: 02:44:06
  metric: Tỉ lệ chuyển đổi paywall premium (theo RevenueCat, qua lời Alex)
  value: 2.1
  unit: percent
  evidence: claimed
- ts: 02:44:06
  metric: Tỉ lệ chuyển đổi paywall cứng hard paywall (theo RevenueCat, qua lời Alex)
  value: 10.7
  unit: percent
  evidence: claimed
- ts: 02:51:40
  metric: 'Quitter: giá paywall giảm giá khi thoát (USD/năm)'
  value: 20
  unit: usd
  evidence: claimed
- ts: 02:52:06
  metric: 'Quitter: conversion paywall chính, Alex nói khoảng 5% (không rõ là đo hay ước)'
  value: 5
  unit: percent
  evidence: claimed
- ts: 02:53:14
  metric: 'Reset: conversion trước khi test Stripe (gói 29.99 USD/năm)'
  value: 13
  unit: percent
  evidence: claimed
- ts: 02:53:14
  metric: 'Reset: ARPU trước khi test Stripe (USD)'
  value: 288
  unit: usd
  evidence: claimed
- ts: 02:54:04
  metric: 'Reset: ARPU khi đẩy thanh toán qua Stripe so với Apple (Alex nói gần gấp đôi)'
  value: 2
  unit: ratio
  evidence: claimed
- ts: 03:04:29
  metric: 'Reset: conversion không free trial (Alex đọc từ dashboard, theo lời)'
  value: 8.7
  unit: percent
  evidence: measured
- ts: 03:04:29
  metric: 'Reset: conversion có free trial (Alex đọc từ dashboard, theo lời)'
  value: 37
  unit: percent
  evidence: measured
- ts: 03:09:42
  metric: Tỉ lệ huỷ năm-qua-năm của Quitter (Alex nói khoảng)
  value: 80
  unit: percent
  evidence: claimed
- ts: 03:14:00
  metric: Tỉ lệ huỷ gói subscription xảy ra trong tháng đầu
  value: 35
  unit: percent
  evidence: claimed
- ts: 03:19:02
  metric: Tỉ lệ tải thành trả từ Reddit (Quitter), nói 25 hoặc 35%
  value: 25
  unit: percent
  evidence: claimed
- ts: 03:19:16
  metric: Doanh thu từ một bài đăng Reddit (USD)
  value: 2500
  unit: usd
  evidence: claimed
- ts: 03:24:22
  metric: Ước doanh thu từ từ khoá App Store organic của Quitter (USD)
  value: 500000
  unit: usd
  evidence: claimed
- ts: 03:26:14
  metric: Doanh thu 8 video golf của học viên (USD, cộng dồn)
  value: 100
  unit: usd
  evidence: claimed
- ts: 03:32:10
  metric: 'Cali: lượt tải nhờ micro creator'
  value: 20000000
  unit: downloads
  evidence: claimed
- ts: 03:33:40
  metric: Tỉ lệ tải thành trả trong ngày (subscription, Quitter)
  value: 10
  unit: percent
  evidence: claimed
- ts: 03:33:55
  metric: Tỉ lệ tải thành trả khi có influencer đăng
  value: 20
  unit: percent
  evidence: claimed
- ts: 03:35:45
  metric: 'Cali: doanh thu đạt 1 triệu USD/tháng trong dưới 8 tháng'
  value: 1000000
  unit: usd_per_month
  evidence: claimed
- ts: 03:36:19
  metric: 'Quitter (auto-caption ghi ''Twitter''): doanh thu khoảng 40K/tháng sau đợt influencer đầu tiên'
  value: 40000
  unit: usd_per_month
  evidence: claimed
- ts: 03:36:48
  metric: Chi phí influencer đầu tiên (USD), Alex nói có thể không chính xác
  value: 3000
  unit: usd
  evidence: claimed
- ts: 03:38:41
  metric: CPM chuẩn để trả creator (USD / 1.000 view)
  value: 2
  unit: usd
  evidence: claimed
- ts: 03:39:24
  metric: 'Mức trả ví dụ: 800 USD cho 4 video/tháng ở CPM 2'
  value: 800
  unit: usd
  evidence: claimed
- ts: 03:40:45
  metric: CPM hoà vốn sau nhiều deal (USD / 1.000 view), ước
  value: 3
  unit: usd
  evidence: claimed
- ts: 03:41:02
  metric: Điều kiện tối thiểu view cho 4 video (lượt)
  value: 1500000
  unit: views
  evidence: claimed
- ts: 03:42:18
  metric: Tỉ lệ trả trước trong thoả thuận bảo đảm view
  value: 20
  unit: percent
  evidence: claimed
- ts: 03:42:18
  metric: Điều kiện view tối thiểu cho gói 5K
  value: 2500000
  unit: views
  evidence: claimed
- ts: 03:44:18
  metric: Một video creator mang về (USD, trong một ngày)
  value: 40000
  unit: usd
  evidence: claimed
- ts: 03:44:18
  metric: Một video 10 triệu view mang về (USD, 2–3 ngày)
  value: 100000
  unit: usd
  evidence: claimed
- ts: 03:46:46
  metric: Thưởng khi đạt 10 triệu view (USD)
  value: 15000
  unit: usd
  evidence: claimed
- ts: 03:47:59
  metric: 'Ví dụ cap thưởng: 6 triệu view thì 12K (USD)'
  value: 12000
  unit: usd
  evidence: claimed
- ts: 04:00:58
  metric: 'UGC: trả creator cố định (USD)'
  value: 400
  unit: usd
  evidence: claimed
- ts: 04:01:52
  metric: 'Rift: view UGC trong 30 ngày'
  value: 35000000
  unit: views
  evidence: claimed
- ts: 04:01:52
  metric: 'Rift: signups trong tháng từ chiến dịch UGC'
  value: 50000
  unit: users
  evidence: claimed
- ts: 04:02:43
  metric: APU (doanh thu trung bình mỗi lượt cài) của Rift theo lời Alex
  value: 2
  unit: usd
  evidence: claimed
- ts: 04:03:15
  metric: Tổng tiền trả creator trong tháng (35 triệu view x CPM 1 USD)
  value: 35000
  unit: usd
  evidence: claimed
- ts: 04:04:38
  metric: Số ứng viên creator đã apply
  value: 3500
  unit: count
  evidence: claimed
- ts: 04:09:09
  metric: Tỉ lệ ứng viên thật sự đến onboarding call (khoảng 1/3, đôi khi 1/5 = 20%)
  value: 33
  unit: percent
  evidence: claimed
- ts: 04:19:11
  metric: Lượt xem video style của Nathan trong 48 giờ
  value: 300000
  unit: views
  evidence: claimed
- ts: 04:19:11
  metric: Tiền Nathan kiếm được từ style đó
  value: 600
  unit: usd
  evidence: claimed
- ts: 04:21:06
  metric: Giá trả creator mỗi video Rift
  value: 35
  unit: usd
  evidence: claimed
- ts: 04:21:39
  metric: Mốc view tối thiểu để creator được trả
  value: 1000
  unit: views
  evidence: claimed
- ts: 04:22:37
  metric: CPM trả thêm sau mốc tối thiểu (USD trên 1.000 view)
  value: 1
  unit: usd
  evidence: claimed
- ts: 04:24:18
  metric: Thưởng cho video đầu tiên đạt 1 triệu view ở Mỹ (tổng, theo Alex)
  value: 2500
  unit: usd
  evidence: claimed
- ts: 04:30:00
  metric: View trong tháng của chiến dịch tiếng Tây Ban Nha
  value: 20000000
  unit: views
  evidence: claimed
- ts: 04:30:54
  metric: Số creator hiện tại của campaign (mục tiêu khoảng 100)
  value: 20
  unit: count
  evidence: claimed
- ts: 04:38:05
  metric: Ngưỡng ROAS để tiếp tục tăng ngân sách (theo Alex)
  value: 1.01
  unit: ratio
  evidence: claimed
- ts: 04:38:37
  metric: ROAS thường gặp khi chi nhiều (Alex nêu 2x, 1.8x, 1.6x, 1.7x; ghi 1.7)
  value: 1.7
  unit: ratio
  evidence: claimed
- ts: 04:45:00
  metric: 'Bài ''Quitter buys Pornhub'': lượt xem'
  value: 660000
  unit: views
  evidence: claimed
- ts: 04:46:24
  metric: 'Bài meme ''Quitter mua OnlyFans'' (auto-caption ghi ''Twitter''): lượt xem'
  value: 11000000
  unit: views
  evidence: claimed
- ts: 04:46:37
  metric: Chi cho tài khoản X đăng một bài
  value: 100
  unit: usd
  evidence: claimed
- ts: 04:46:37
  metric: Thu về trong một ngày từ bài đó (return theo lời Alex)
  value: 21000
  unit: usd
  evidence: claimed
- ts: 04:52:16
  metric: Chi cho bài meme flop (Alex nói 'maybe like 2K')
  value: 2000
  unit: usd
  evidence: claimed
- ts: 04:54:35
  metric: Lượt like bài meme trên Instagram (đăng sau khoảng một tuần)
  value: 161000
  unit: count
  evidence: claimed
- ts: 04:54:51
  metric: Chi phí gói 'big package deal' đăng trên nhiều page
  value: 10000
  unit: usd
  evidence: claimed
- ts: 05:10:05
  metric: Số signup Rift ngày 21/10 (cohort Alex chọn)
  value: 2700
  unit: count
  evidence: claimed
- ts: 05:10:05
  metric: Doanh thu từ cohort 2.7K signup đó sau gần 2 tuần (USD)
  value: 120
  unit: usd
  evidence: claimed
- ts: 05:12:20
  metric: Ngưỡng doanh thu (proceeds/năm) để đủ điều kiện Apple Small Business Program
  value: 1000000
  unit: usd
  evidence: claimed
- ts: 05:12:37
  metric: Phí Apple nếu không đăng ký Small Business Program (%)
  value: 30
  unit: percent
  evidence: claimed
- ts: 05:12:37
  metric: Phí Apple khi đã đăng ký Small Business Program (%)
  value: 15
  unit: percent
  evidence: claimed
- ts: 05:20:40
  metric: Lương người làm distribution/influencer ở công ty cũ (đơn vị tiền không nói)
  value: 6000
  unit: other
  evidence: claimed
- ts: 05:21:26
  metric: Chi ads/influencer lúc cao nhất của người đó (đơn vị tiền không nói)
  value: 50000
  unit: other
  evidence: claimed
- ts: 05:21:49
  metric: Số tháng Alex bỏ qua hoá đơn 50K
  value: 9
  unit: months
  evidence: claimed
- ts: 05:21:49
  metric: Tổng lỗ sau khi bỏ qua hoá đơn (đơn vị tiền không nói)
  value: 450000
  unit: other
  evidence: claimed
- ts: 05:23:59
  metric: Thời gian Alex ngồi call 8 giờ/ngày cùng người mới (ghi khoảng 2 tuần = 14 ngày)
  value: 14
  unit: days
  evidence: claimed
- ts: 05:24:49
  metric: Tổng view campaign tiếng Anh và tiếng Tây Ban Nha sau khi người mới tự chạy ~1 tuần
  value: 17600000
  unit: views
  evidence: claimed
- ts: 05:27:36
  metric: View campaign UGC của Nathan (Alex nói)
  value: 12000000
  unit: views
  evidence: claimed
- ts: 05:42:21
  metric: Mức lương trung bình Alex trả (đơn vị tiền không nói, ghi 5k)
  value: 5000
  unit: other
  evidence: claimed
- ts: 05:54:09
  metric: View campaign Rift sau khoảng 2 tuần (Alex nói)
  value: 30000000
  unit: views
  evidence: claimed
- ts: 05:54:09
  metric: Số signup Rift trong tháng này (Alex nói)
  value: 50000
  unit: count
  evidence: claimed
- ts: 06:04:28
  metric: Doanh thu/tháng Cali (Zach) theo lời Alex (USD)
  value: 5000000
  unit: usd_per_month
  evidence: claimed
- ts: 06:05:21
  metric: Tổng chi phí lương team mỗi tháng (đơn vị không nói)
  value: 23000
  unit: other
  evidence: claimed
- ts: 06:06:01
  metric: Lợi nhuận mỗi ngày cần để hoà vốn lương team (đơn vị không nói)
  value: 1000
  unit: other
  evidence: claimed
- ts: 06:10:26
  metric: Số view của post đó
  value: 250000
  unit: views
  evidence: claimed
- ts: 06:11:09
  metric: Follower Instagram của Alex
  value: 30000
  unit: count
  evidence: claimed
- ts: 06:11:09
  metric: Subscriber YouTube của Alex
  value: 5000
  unit: count
  evidence: claimed
frameworks:
- niche-down-proven-category
- annual-plan-push
- organic-find-format-then-paid-scale
- right-audience-over-views
idea_patterns:
- gamified-habit-blocker
- snap-and-get-result
---

## Một câu

Alex Slater (Anh) kể trong 6 giờ cách anh làm Quitter, app bỏ porn có 2 triệu lượt tải và tự khai 4,2 triệu doanh thu năm 2025, rồi lặp lại "cùng playbook" với Rift, app vé máy bay tự khai 50K/tháng. Playbook gồm năm bước: chọn nỗi đau "taboo" đã có app ra tiền trên Sensor Tower, chép onboarding của app đó và đổi định vị, dùng onboarding dài + hard paywall + test giá theo ARPU, phân phối bằng Reddit, creator trả theo CPM, UGC, meme và Meta ads, và chỉ tuyển người cho vai trò mình đã tự làm qua.

## Bài học cho tôi

- Trước khi đi tìm thêm lượt tải, sửa onboarding và giá. Ảnh chụp đầu video cho thấy 9% người tải trả tiền; Alex nói chỉnh xong lên 25% (`00:06:07`). Đọc A/B giá bằng ARPU, chia đều traffic và để chạy đủ lâu, đừng chuyển 100% sau một ngày (`02:47:17`).
- Ngách nên chọn là ngách đã có app ra tiền nhưng app đó không nhắm đúng tệp của mình. Brain Buddy khoảng 100K/tháng, Alex chép onboarding rồi nhắm người trẻ hơn qua short form. Ngách mà đa số app dưới 5K thì bỏ (`00:27:21`, `00:29:43`).

## Đừng tin vội

- **Phễu bán mentorship.** Cuối video là lời mời apply qua link, không có giá. Video còn dẫn về mentorship và Discord của Alex nhiều lần (`03:57:59`, `06:14:09`). Chương Superwall là hướng dẫn dùng công cụ; video không nói có tài trợ hay không.
- **Số nói miệng, nhiều chỗ mâu thuẫn.**
  - Cùng một reel, Alex nói "over 40K" rồi "32K" trong một ngày (`00:00:30`, `00:00:47`).
  - Quitter "tháng đầu $30.000" nhưng cũng "khoảng 10K/tháng khi funnel yếu" (`00:05:45`, `06:13:22`).
  - Reset: conversion 8,7% và 37% cùng câu "gần 20 lần" doanh thu, không rõ bản nào thắng (`03:04:13`).
  - Chiến dịch Rift lúc 35 triệu, lúc 30 triệu, lúc 17,6 triệu view.
  - Alex tự nói có số là "made up numbers" (`03:35:30`). Nhiều phép tính mở đầu bằng "let's say". Doanh thu không nêu tiền tệ.
- **Số của app khác là ước tính hoặc kể lại.** Brain Buddy, Opal, Flighty lấy từ Sensor Tower. "Cali" và 20 triệu lượt tải là chuyện bạn cùng phòng của Alex.
- **Onboarding của Quitter có dark pattern.** Có đáp án "therapist" để tạo uy tín, màn "phân tích" thực chất là dữ liệu tĩnh, và có đáp án mồi. Alex tự nói chưa biết cảm thấy thế nào về mặt đạo đức (`02:20:19`). Bán cho khách Mỹ/EU trả cao, làm vậy có rủi ro hoàn tiền, review xấu và luật quảng cáo gây hiểu lầm.
- **Cách làm Reddit là lách luật cấm tự quảng bá.** Alex comment nhắc app xen giữa 7–10 comment thường, và tự nhận bị ban nhiều lần (`03:19:02`). Cách này không bền.
- **Điều kiện riêng khó sao chép.**
  - Ngách porn là taboo: ít creator chịu nói, nên Alex chuyển sang ads và meme.
  - Co-founder là anh trai, bỏ tiền chạy influencer đầu tiên.
  - Alex có quan hệ với Zach ("Cali"): mẹo DM "paid promo" là "pioneered by me and Zach".
  - Alex có audience: IG 30K, YouTube 5K.
  - Rift có team 6 người và chi creator khoảng 35K/tháng.
- **Survivor bias.** Video có kể vài thất bại: Rich AI; lỗ khoảng 450K vì thuê người rồi bỏ qua hoá đơn ads; hai lần thuê người làm UGC đều 0 view. Nhưng tỉ lệ app thất bại của học trò thì không có. Video cũng không có CAC, LTV hay churn đo được.
- **Founder ở VN cần lưu ý thêm.**
  - Mức CPM creator $1–2 và UGC $35/video là giá Alex trả creator ở Mỹ (ưu tiên ứng viên ở Mỹ, `04:09:39`).
  - Tài khoản TikTok tự đăng từ VN thường bị phân phối cho người xem ở VN (`VALIDATE.md`).
  - Mẹo đẩy thanh toán qua Stripe thay Apple (`02:53:14`) còn phụ thuộc luật App Store từng khu vực và pháp nhân nhận Stripe; video không bàn hai điều kiện này.
