---
video_id: rvkjS3YoVio
channel: nicksaraev
speaker: "Nick Saraev, chủ LeftClick (agency AI growth) và người bán khoá Maker School"
title: "Can Claude Run a $1M/Yr Business? I Tested It on Mine.."
date: 2026-10-13
url: https://www.youtube.com/watch?v=rvkjS3YoVio
transcript: youtube-other/nicksaraev/2026-10-13_can-claude-run-a-1myr-business-i-tested-it-on-mine/transcript.md
views: 107905
duration: "07:30"
kind: tutorial
business: "Agency làm lead-gen/outbound (cold email, lead list, booking call, proposal) khoảng 1 triệu USD/năm (claimed; transcript nói 'a business of mine', mô tả kênh gọi là LeftClick). Khách là doanh nghiệp. Không chiếu màn hình trong transcript."
claude_surface: [claude-code, skills, scheduled-tasks, claude-ai-chat, cowork]
functions: [lead-gen-outbound, sales, content-marketing, email, ops-admin, strategy]
evidence: claimed_only
bias: "Cao. Bán Maker School (chương trình 90 ngày, cam kết có khách hoặc hoàn tiền) và cộng đồng Skool 'Maker Zero' lấy prompt miễn phí (lead magnet). Chủ agency AI, video là phễu cho khoá học. Tiêu đề 'tested it on mine' nhưng không đưa kết quả đo được."
---

## Tóm tắt
- Quy trình 6 bước để tự động hoá "knowledge work": audit công việc (chụp màn hình), liệt kê task, nhờ Claude lập hệ thống, chấm eval từng task đến ~8/10, biến bản đạt thành skill, lên lịch những gì chạy được [00:00:33] [00:02:08] [00:02:33] [00:03:58] [00:04:41].
- Kết quả theo lời Nick: còn 5-6 việc mỗi ngày làm tay, phần còn lại "80 hoặc 90" tự động; anh chủ yếu đi dự call [00:05:02] [00:05:41].
- Không có số đo: doanh thu, thời gian tiết kiệm, tỉ lệ thành công của eval đều không có. Video kết bằng chào bán Maker School [00:07:04].

## Setup: cho Claude hiểu business thế nào
- Cách "onboard" là quan sát: nhờ Opus (caption ghi "Opus 5.5", max thinking) dựng công cụ chụp màn hình khoảng mỗi 5 giây (~12 lần/phút), nén ảnh, mô tả điều đang làm, lưu vào database [00:00:33].
- Claude hỏi lại 10-15 câu trong ngày ("đang làm gì, vì sao, cần hệ thống nào") vì "bạn không biết hết context cần cho một quyết định; cho xem hiệu quả hơn nói" [00:00:33].
- Mất khoảng một tuần và "một session usage đầy đủ", phải nâng gói [00:00:00] [00:01:19].
- Sau đó đưa danh sách task vào một instance Claude mới, nhờ lập hệ thống tự động cho phần việc không đối mặt khách; Claude hỏi lại những gì thiếu, Nick trả lời bằng voice transcription (~1 giờ) [00:02:08].
- Template/asset phải tự đưa: ví dụ cold email hiệu quả, lead list đạt chuẩn, proposal tốt [00:03:21].
- Chia sẻ trong tổ chức: skill dùng được với người không kỹ thuật qua Claude Teams, Cowork hoặc Claude chat [00:04:00].

## Workflow
| # | Chức năng | Kích hoạt | Input → Claude làm gì → Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | strategy (audit) | Một lần, ~1 tuần | Screenshot ~5s/lần + Q&A → danh sách mọi deliverable/quy trình của Nick | Trả lời 10-15 câu/ngày | Công cụ do Claude tự viết, database | [00:00:33] |
| 2 | strategy (lập kế hoạch) | Một lần | Danh sách task + mục tiêu "tự động hoá phần lớn việc không đối mặt khách" → hệ thống cho từng task; Claude hỏi thêm | Trả lời bằng giọng nói ~1 giờ | Claude (instance mới) | [00:02:08] |
| 3 | lead-gen-outbound | Theo yêu cầu (không lên lịch) | Scrape lead (Apify, LinkedIn Sales Navigator), enrich, verify email, viết cold email và sequence, mua và warm-up domain, trả lời cold reply, đặt call | Giữ người trong vòng lặp cho deliverable và campaign cold email | Skills, Apify, Sales Navigator | [00:01:34] [00:04:41] |
| 4 | strategy (eval) | Lặp theo task | Chạy mỗi task 10 lần → Nick chấm điểm → Claude đề xuất cải thiện skill → chạy lại tới ≥ ~8/10 | Chấm điểm và nói "sai ở đâu" (phần tốn thời gian nhất) | Claude Code, skills | [00:02:33] [00:03:21] |
| 5 | ops-admin / email | Lịch hằng sáng | Bản nháp update gửi khách ("tôi đang làm gì, hôm qua làm gì, vướng gì") | Đọc nhanh rồi nhấn gửi | Skill + lịch | [00:04:41] |
| 6 | sales | Tay | Thực hiện call, thảo luận bottleneck, đề xuất giải pháp | Nick vẫn đi call | n/a | [00:05:41] |

Việc sau cùng của Nick: khoảng 5-6 task mỗi ngày làm tay; phần còn lại tự động (nói "80 hoặc 90", đơn vị không rõ) [00:05:02].

## Marketing: làm cụ thể thế nào
- Chỉ có phần outbound của agency: scrape lead, enrich và verify email, viết cold email và sequence, mua rồi warm-up domain và tài khoản gửi, xử lý reply, đặt call [00:01:34]. Không nói kênh organic (SEO, content, community).
- Quy tắc Nick nêu: campaign cold email "from start to finish" không nên tự chạy, cần người duyệt [00:04:41].
- Đo lường: chỉ có điểm eval tự chấm (x/10); không có tỉ lệ trả lời, booking, doanh thu.

## Prompt / file mẫu được nói rõ
- Prompt lập kế hoạch (nói gần nguyên văn): "Here's everything that I do on a daily basis. My goal is automating the vast majority of my non-customer-facing work. Can you help me build systems for each of these ... if you don't have enough context, just ask me" [00:02:08] (transcript ghi "non-c customerf facing", caption lỗi).
- Prompt lên lịch: hỏi từng skill "Does it make sense to schedule this to run autonomously without me?" [00:04:41].
- Prompt cải thiện: nói điều nhận thấy ("nhiều output trông thế này, tôi muốn thế kia") và hỏi làm sao tăng điểm [00:02:33].
- Prompt đầy đủ nằm trong Skool "Maker Zero" (link mô tả) nên không có trong transcript [00:06:35].

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| ~1 triệu USD/năm | Doanh thu business được thử | claimed | [00:00:00] |
| ~5 giây/ảnh, ~12 ảnh/phút | Tần suất chụp màn hình | claimed (thiết kế) | [00:00:33] |
| ~1 tuần | Thời gian audit | claimed | [00:00:00] |
| 10 lần chạy/task, ngưỡng ~8/10 | Quy trình eval; có lúc chấp nhận thấp hơn | claimed | [00:02:33] |
| 3-4 test song song, "1 ngày thay vì 1 tuần" | Tăng tốc khi batch | claimed | [00:04:23] |
| 5-6 task tay mỗi ngày; "80 hoặc 90" tự động | Kết quả sau tự động hoá | claimed; đơn vị không rõ | [00:05:02] |
| Không có số về doanh thu, chi phí token, lỗi | n/a | n/a | n/a |

## Chỗ hỏng, giới hạn, cảnh báo
- Nick: đã thử nhiều lần trong 4 năm với model từ GPT-3.5 Turbo và "thường thất vọng"; lần này mới ổn [00:00:00]. Là tuyên bố cá nhân, không có dữ liệu.
- Bước eval là phần tốn công nhất: tự chấm 10 output mỗi task, nhiều vòng sửa; còn phải tự cung cấp template/ví dụ [00:03:21].
- Chi phí: phải nâng gói; khuyên dùng model mạnh nhất với max thinking vì đây là skill "upstream"; có thể hết quota phải chờ reset [00:01:19] [00:06:35].
- Eval 10 mẫu chấm tay là mẫu nhỏ, không đo lỗi hiếm; video nói sơ về "sometimes does really poorly" nhưng không bàn rủi ro đuôi [00:02:33].
- Không nói về bảo mật khi chụp màn hình liên tục (có thể chứa dữ liệu khách); đây là nhận xét của tôi, video không đề cập.
- Cold email với domain mới/warm-up: video không nhắc rủi ro uy tín tên miền hay spam (nhận xét của tôi).
- Phần việc khách đối mặt vẫn do người; anh tự nói đó là phần anh thích [00:05:41].

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:** (1) Quy trình audit → liệt kê task → eval 10 lần/task đến ngưỡng → mới thành skill [00:02:33] [00:03:58]; hợp cho từng tác vụ marketing lặp (viết bài, trả lời review, cold outreach). (2) Hỏi Claude "có nên lên lịch không?" cho từng skill và giữ người duyệt cho deliverable [00:04:41]. (3) Batch 3-4 thay đổi skill rồi chạy eval song song [00:04:23]. (4) Dùng voice transcription để trả lời câu hỏi của Claude [00:02:08].
- **Bỏ qua / không hợp:** Cả stack cold email (Apify, Sales Navigator, domain warm-up): hướng outbound agency, trái hướng organic. Audit chụp màn hình 5 giây có thể quá nặng cho solo founder; thay bằng tự viết danh sách task.
- **Rủi ro khi chép:** Mọi kết quả là lời kể; phễu bán khoá; "tự động 80-90%" không có thước đo; chấm 10 mẫu chủ quan dễ tự lừa mình.

## Trích nguyên văn
> "Does it make sense to schedule this to run autonomously without me?" [00:04:41]
> "Can you help me build systems for each of these to automate as much as possible?" [00:02:08]
> "An eval is a test that repeatedly over many many times records how well an AI model performs a specific task given a specific prompt." [00:02:33]
