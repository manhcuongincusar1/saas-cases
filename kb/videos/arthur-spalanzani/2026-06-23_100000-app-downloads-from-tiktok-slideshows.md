---
schema: 2
video_id: NgsLwjkNo7A
channel: arthur-spalanzani
title: "100,000 App Downloads From TikTok Slideshows"
date: 2026-06-23
url: https://www.youtube.com/watch?v=NgsLwjkNo7A
transcript: youtube/arthurspalanzani/2026-06-23_100000-app-downloads-from-tiktok-slideshows/transcript.md
kind: founder_case
speakers:
  - {name: Alberto, role: founder}
  - {name: Arthur Spalanzani, role: host}
bias: "Đây là phỏng vấn khách (Alberto), không phải case riêng của chủ kênh. Arthur bán AppSprint (công cụ attribution cho app founder), community AppSprint và 1-1 call, mô tả còn có link grewit.app (chợ mua bán app) và postback.sh; lời chào hàng nằm ở đầu và cuối tập. Mọi số liệu (100k lượt tải, 5 triệu view/tháng, 8.000 USD/tháng) là lời nói miệng, không có dashboard hay ảnh chụp. Video không nêu tên app nào của Alberto."
analyzed: 2026-11-27
cases:
  - id: alberto-budget-tracker
    depth: full
    product: "App theo dõi ngân sách/tài chính cá nhân (không nêu tên), 'financial tracker for girls mostly', màu pastel; app chính của Alberto, có widget màn hình chính"
    what: "Theo dõi tài chính cá nhân; quảng bá bằng slideshow (carousel) đăng TikTok, ảnh chụp màn hình app có 'wow moment'"
    type: [mobile-app]
    customer: "Chủ yếu nữ; thị trường chính Tây Ban Nha, có đăng tiếng Anh cho Mỹ/Canada/Úc"
    founder: {who: Alberto, base: "Tây Ban Nha (điện thoại chính đặt ở Tây Ban Nha)", technical: false, team: null, background: "xuất thân marketing/làm video viral, không phải dev; dùng công cụ AI để code app"}
    revenue: {amount: 8000, unit: usd, basis: monthly, note: "tổng hai app chính, lời dẫn của host Arthur; không tách từng app", q: "making $8,000 a month", ts: "00:00:00", evidence: claimed}
    pricing: "Ở Tây Ban Nha 4 USD/tháng, ở Mỹ 5 USD/tháng, 35 USD/năm; hard paywall"
    idea_origin: []
    scale_channels: [tiktok_organic]
    community_at_discovery: null
    demand_signal: null
    prior_failures: null
    unfair_advantage:
      - {value: domain_expertise, what: "biết làm video viral/marketing organic", q: "I know how to make a a a viral video", ts: "00:02:26"}
    time_to_revenue:
      first_dollar: null
      to_1k_mrr: null
      to_10k_mrr: null
      to_current: null
    first_users: []
    build: null
steps:
  - stage: monetize
    ts: "00:02:00"
    case: alberto-budget-tracker
    what: "Đang kiếm khoảng 20 USD/ngày thì một người quen khuyên đặt hard paywall; Alberto đổi cách thu tiền sang hard paywall và nói doanh số tăng mạnh (không nêu số)."
    tactic: g4-pricing-paywall
    tactic_note: "chuyển sang hard paywall theo lời một người quen; không có số trước/sau"
  - stage: grow
    ts: "00:03:46"
    case: alberto-budget-tracker
    what: "Chọn loại nội dung làm được ba lần một ngày với ít thời gian (slideshow, không quay UGC), thấy video nào lên viral thì lặp lại đúng loại đó nhiều lần."
    tactic: g3-organic-content-formats
    tactic_note: "slideshow thay cho UGC/video quay; nhân bản video đã viral"
  - stage: find-idea
    ts: "00:04:31"
    case: alberto-budget-tracker
    what: "Khi làm app, đi tìm trước loại nội dung có thể lặp lại với số lượng lớn rồi mới nghĩ app; app phải có ít nhất một ảnh chụp màn hình gây ấn tượng để dùng cho TikTok."
    tactic: s15-idea-filter-criteria
    tactic_note: "tiêu chí lọc: có nội dung lặp lại được ở khối lượng lớn và có một màn hình 'wow' để đăng"
  - stage: grow
    ts: "00:04:31"
    case: alberto-budget-tracker
    what: "Với tài khoản mới, đăng năm đến sáu kiểu video khác nhau trong hai tuần đầu; nếu không video nào bùng thì cân nhắc đổi app; một video vượt 15k view là dấu hiệu nội dung có thể viral."
    tactic: g3-organic-content-formats
    threshold: "một video > 15k view"
  - stage: grow
    ts: "00:06:21"
    case: alberto-budget-tracker
    what: "Slideshow cho người xem cảm giác tự tìm ra app (không giống quảng cáo): chèn ảnh chụp màn hình app đẹp, màu pastel, để người xem comment xin tên app."
    tactic: g3-organic-content-formats
    tactic_note: "ảnh app 'wow moment' làm CTA mềm, hỏi tên app trong comment"
  - stage: grow
    ts: "00:07:24"
    case: alberto-budget-tracker
    what: "Dùng widget màn hình chính làm 'wow moment' (không phải màn hình trong app) vì dễ đem lên mạng xã hội; nói đã dùng cho cả hai app tốt nhất."
    tactic: g3-organic-content-formats
    tactic_note: "widget làm hình để marketing"
  - stage: grow
    ts: "00:08:13"
    case: alberto-budget-tracker
    what: "Không tự động hoá bằng API (sợ TikTok nhận ra video tự động): chụp màn hình app trên điện thoại riêng, dán chữ bằng tay trong trình chỉnh sửa TikTok với đúng font gốc của TikTok."
    tactic: g3-organic-content-formats
    tactic_note: "làm tay, dùng font native của TikTok"
  - stage: grow
    ts: "00:09:07"
    case: alberto-budget-tracker
    what: "Chạy sáu bảy tài khoản trên một điện thoại đặt ở Tây Ban Nha (đăng ở năm tài khoản); với thị trường nói tiếng Anh thì dùng điện thoại thứ hai bật VPN liên tục và đăng nội dung tiếng Anh."
    tactic: g3-organic-content-formats
    tactic_note: "nhiều tài khoản/nhiều điện thoại theo quốc gia; điện thoại VPN khó viral hơn"
  - stage: monetize
    ts: "00:12:58"
    case: alberto-budget-tracker
    what: "Đặt giá thấp hơn các app cùng ngách (họ khoảng 6 đến 10 euro/tháng) vì khách tải app tài chính để tiết kiệm tiền nên khó bán đắt; thử vài mức giá rồi chọn mức hiện tại, tham khảo đối thủ."
    tactic: g4-pricing-paywall
    tactic_note: "giá theo đối thủ, thấp hơn thị trường"
quotes:
  - {ts: "00:03:23", who: Alberto, stage: grow, theme: [focus-one-thing], text: "You need a content that you can do upload to Tik Tok three times a day.", vi: "Cần loại nội dung mà bạn đăng được lên TikTok ba lần một ngày."}
  - {ts: "00:04:31", who: Alberto, stage: grow, theme: [right-audience], text: "if the people are not looking about your app, you are going to make tons of views but zero downloads.", vi: "Nếu người xem không quan tâm tới app của bạn thì bạn sẽ có hàng đống view nhưng không có lượt tải nào."}
  - {ts: "00:05:29", who: Alberto, stage: grow, theme: [clarity], text: "You have to find a way to tell the user to feel that the user found your app and not in reverse.", vi: "Phải làm sao để người xem cảm thấy chính họ tìm ra app, chứ không phải app đi tìm họ."}
  - {ts: "00:07:05", who: Alberto, stage: find-idea, theme: [builder-trap], text: "So that's also a thing that I recommend to to build an app that has at least one screenshot that is very animative.", vi: "Nên làm app có ít nhất một màn hình thật ấn tượng (để dùng cho TikTok)."}
  - {ts: "00:10:16", who: Alberto, stage: grow, theme: [focus-one-thing], text: "I I really recommend to to to start with your own phone like based on your country", vi: "Tôi khuyên bắt đầu bằng chính điện thoại đặt ở nước mình."}
  - {ts: "00:14:21", who: Alberto, stage: find-idea, theme: [builder-trap], text: "For me, the most important thing is to build an app thinking of the content that you are going to do.", vi: "Điều quan trọng nhất là làm app trong khi nghĩ tới nội dung bạn sẽ đăng."}
rules:
  - {ts: "00:14:21", who: Arthur, stage: monetize, theme: [], text: "You just take what looks logical based on your competitors and only content.", vi: "Chỉ cần lấy mức giá có vẻ hợp lý theo đối thủ, còn lại dồn vào nội dung.", evidence: opinion}
  - {ts: "00:15:31", who: Arthur, stage: mindset, theme: [builder-trap], text: "And in the end, the only thing that matters is marketing.", vi: "Rốt cuộc điều duy nhất quan trọng là marketing.", evidence: opinion}
numbers:
  - {ts: "00:00:00", metric: "doanh thu hai app chính mỗi tháng (lời host)", value: 8000, unit: usd_per_month, evidence: claimed}
  - {ts: "00:00:00", metric: "lượt tải của app chính (lời host)", value: 100000, unit: downloads, evidence: claimed}
  - {ts: "00:00:00", metric: "view TikTok organic mỗi tháng (host nói 5 triệu; Alberto nói 2 đến 5 triệu ở 00:02:00)", value: 5000000, unit: views, evidence: claimed}
  - {ts: "00:01:20", metric: "tiền kiếm mỗi ngày khi bắt đầu có doanh thu (tháng 12)", value: 20, unit: usd_per_day, evidence: claimed}
  - {ts: "00:04:10", metric: "tỉ lệ bài lên viral ở Tây Ban Nha theo host (một trong sáu bài)", value: 0.17, unit: ratio, evidence: claimed}
  - {ts: "00:04:31", metric: "ngưỡng view cho một video để coi là dấu hiệu viral", value: 15000, unit: views, evidence: claimed}
  - {ts: "00:10:16", metric: "tỉ lệ video viral ở Tây Ban Nha theo Alberto (một trong mười)", value: 0.1, unit: ratio, evidence: claimed}
  - {ts: "00:10:16", metric: "tỉ lệ video viral ở Mỹ bằng điện thoại VPN (một trong 30 đến 35)", value: 0.03, unit: ratio, evidence: claimed}
  - {ts: "00:12:58", metric: "giá tháng ở Tây Ban Nha", value: 4, unit: usd, evidence: claimed}
  - {ts: "00:12:58", metric: "giá tháng ở Mỹ", value: 5, unit: usd, evidence: claimed}
  - {ts: "00:12:58", metric: "giá năm", value: 35, unit: usd, evidence: claimed}
frameworks: [content-before-product]
idea_patterns: []
---

## Một câu

Alberto, người làm marketing không phải dev, kể cách dùng slideshow đăng tay lên TikTok ở Tây Ban Nha (kèm ảnh app và widget "wow") để có khoảng 100.000 lượt tải và, theo host, khoảng 8.000 USD/tháng từ hai app tài chính giá rất thấp.

## Bài học cho tôi

- Alberto chọn app theo thứ nội dung đăng được hàng loạt: cần có sẵn một màn hình hoặc widget "wow" để đưa lên slideshow, và đăng 5 đến 6 kiểu video trong hai tuần đầu, video nào vượt 15k view thì lặp lại (`00:04:31`).
- Slideshow phải giống người dùng tình cờ chia sẻ app, không giống quảng cáo; nếu người xem không quan tâm app thì chỉ có view mà không có lượt tải (`00:05:29`).

## Đừng tin vội

- Host bán AppSprint, community và 1-1 call (lời chào ở `00:00:49` và `00:15:59`), nên khung "tải về không tốn quảng cáo" phục vụ phễu của host. Alberto có tài khoản X chia sẻ về organic (host nhắc ở `00:02:58`) nhưng video không nói ông có bán gì.
- Doanh thu 8.000 USD/tháng là tổng hai app, do host nói trong lời dẫn; Alberto không đọc số từ dashboard, không nêu tên app nào, không cho số lượt trả tiền hay tỉ lệ view sang tải. Câu "sales comes crazy" sau khi đặt hard paywall không kèm số.
- Giá 4 đến 5 USD/tháng thấp hơn nhiều so với đối thủ, nên 8.000 USD/tháng ngụ ý khối lượng người trả lớn, nhưng video không nói bao nhiêu người trả hay churn.
- Điều kiện riêng: ông làm ở Tây Ban Nha trên điện thoại đặt tại Tây Ban Nha, tỉ lệ viral 1/10; ông nói điện thoại VPN cho Mỹ chỉ khoảng 1/30 đến 1/35 và "stressing" (`00:10:16`). Tức cách này chạy tốt nhất ở thị trường ARPU thấp, còn thị trường trả cao phải chịu tỉ lệ viral thấp hơn.
- Chạy sáu bảy tài khoản trên một điện thoại trái với điều ông kể là "some people tells that is you can only use two accounts per phone" (`00:09:07`), tức có rủi ro bị nền tảng khoá; video chỉ nói "với tôi vẫn chạy".
- Survivor bias: chỉ một người trả lời; video không nêu bao nhiêu app/tài khoản đã thử mà không lên, và "một trong sáu" hay "một trong mười" bài viral là số nói miệng.
