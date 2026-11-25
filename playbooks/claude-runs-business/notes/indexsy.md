---
video_id: ghf8R_G9oNs
channel: indexsy
speaker: "Jacky Chou, chủ Indexsy/Local Rank (SEO, agency, LLM citation), podcast hằng ngày; nhắc co-founder Peter"
title: "I Let Claude Cowork Run My Business for a Day"
date: 2026-01-13
url: https://www.youtube.com/watch?v=ghf8R_G9oNs
transcript: youtube-other/indexsy/2026-01-13_i-let-claude-cowork-run-my-business-for-a-day/transcript.md
views: 2509
duration: "12:19"
kind: experiment
business: "Nhiều site/dịch vụ của Jacky (báo cáo doanh thu ngày $772: Amazon $112, Mediavine $66, nguồn 'adult' $593; Local Rank là SaaS/dịch vụ citation cho business địa phương); nói trực tiếp, thử trong ngày Cowork ra mắt"
claude_surface: [cowork, claude-in-chrome, connectors-mcp, claude-code]
functions: [finance, ops-admin, research, lead-gen-outbound, content-marketing]
evidence: partly_shown
bias: "Được tài trợ bởi chính sản phẩm của mình (Local Rank 'LLM citation builder', 500 citation) và đọc doanh thu để đẩy kênh; bán show notes/newsletter; tiêu đề clickbait vì thực tế chỉ thử vài việc, không 'chạy business một ngày'; có affiliate/links mô tả (marketingletter.com)."
---

## Tóm tắt (≤4 dòng)
Ngày Cowork ra mắt (tuần đầu tiên), tác giả thử 2 việc thật: dọn folder Downloads và kiểm toán sao kê thẻ tín dụng (tìm được khoản phí cần hoàn, lấy lại $1K). Phần còn lại là đọc danh sách use case do Grok/ChatGPT/Claude gợi ý, chưa thử. Kết luận: "chưa quyết định giữ", vì $200/tháng; khuyên đừng mua vội. Giá trị cho playbook: thấp, chủ yếu như điểm dữ liệu "ấn tượng đầu".

## Setup: cho Claude hiểu business thế nào
- Không có setup. Tác giả "cho Claude hết dữ liệu" (không CLAUDE.md, không context file) [00:02:14].
- Ý định nạp file MD chứa thông tin cá nhân để điền form PDF; chưa làm [00:06:23].
- Connectors được liệt kê: Google Drive, Gmail, Google Calendar, GitHub, Chrome, và custom connectors (beta) [00:09:17].
- Trải nghiệm Chrome extension: điều khiển nhiều trình duyệt song song (theo lời Peter) [00:02:55].

## Workflow
| # | Chức năng | Kích hoạt | Input → Claude làm gì → Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | ops-admin | Tay | Folder Downloads → Cowork phân loại, xoá file không cần → folder sạch (chiếu bản sau khi dọn, "30 giây") | Quyết định phạm vi; nói trước là từng sợ xoá nhầm | Cowork (file) | [00:02:55], [00:05:28], [00:06:23] |
| 2 | finance | Tay | Sao kê thẻ tín dụng → tìm chi phí cao, khoản không nhận ra (nhiều khoản ~$2K; tên miền ~$2K/tháng; trùng School và Circle; ConvertKit + ActiveCampaign) → danh sách để cắt | Tự kiểm tra từng khoản; xin hoàn tiền ActiveCampaign (đang trả hằng năm) và nhận lại ~$1K | Cowork | [00:04:20], [00:05:03] |
| 3 | research (đề xuất, chưa làm) | Tay | Cho danh sách đối thủ → duyệt web, so sánh khác biệt, gợi ý tính năng nên ra | Đọc | Claude Code/Chrome (nói "we are doing this for several") | [00:08:32] |
| 4 | lead-gen (đề xuất) | Tay | "Lead list builder: find 500"; tác giả chỉ cần ~10 người, web scraping nhẹ | — | Cowork + Chrome | [00:08:32] |
| 5 | ops-admin (nhận xét) | — | Tác giả nói đội của mình được yêu cầu dùng ChatGPT; support viết prompt cho dev khi có bug ở Local Rank | Dev sửa | ChatGPT (không phải Claude) | [00:07:10] |

## Marketing: làm cụ thể thế nào
- Chỉ nêu gợi ý (chưa thử): repurposing blog → thread Twitter → LinkedIn ("Yes") [00:09:51]; competitive research và comparison table "on demand" [00:08:00]; market research, data summarizer [00:08:57].
- Không có bước, prompt, cách giữ giọng hay đo lường nào.

## Prompt / file mẫu được nói rõ
- Prompt dùng thật (mô tả sát): "go through all my credit card statements, find any expenses that are too high, give me a shout, see if I can close this up" [00:04:20].
- Không có prompt nào khác.

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| $772 doanh thu tổng ngày hôm trước (giảm $60) | Báo cáo hằng ngày của kênh, không liên quan Claude | claimed (đọc từ sheet) | [00:01:05] |
| "8,700 per month" chi phí tìm thấy | Kết quả kiểm toán sao kê (caption có thể sai ở "per month") | claimed | [00:04:20] |
| Hoàn lại ~$1K từ ActiveCampaign | Kết quả cụ thể của kiểm toán | claimed (kể có chi tiết; không chiếu bằng chứng) | [00:05:03] |
| $200/tháng | Giá gói đang trả | claimed | [00:10:12] |
| "30 giây" | Thời gian dọn file | claimed | [00:06:23] |

## Chỗ hỏng, giới hạn, cảnh báo
- Claude hỏi quyền liên tục: "Only thing I don't like about claude is it asks for permission" [00:08:00].
- Từng xoá "hella" file trong Downloads; tác giả vui nhưng đây là rủi ro mất file [00:02:55].
- Khoản $2K không nhận diện được, tác giả tự xử lý (Claude chỉ gợi ý) [00:04:20].
- Chưa chắc giữ gói vì $200/tháng [00:10:12].
- Nhiều đoạn là bình luận/Q&A, không phải demo; tiêu đề "run my business" phóng đại.

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:** kiểm toán sao kê/subscription (ghi chú: chạy trên dữ liệu thẻ, cẩn thận quyền); dọn Downloads.
- **Bỏ qua / không hợp:** gần như mọi thứ khác, vì chỉ là danh sách ý tưởng chưa thử; phần tài trợ Local Rank là quảng cáo sản phẩm của chính tác giả.
- **Rủi ro khi chép:** đưa toàn bộ dữ liệu tài chính nhạy cảm vào Claude mà không phân tích rủi ro riêng tư; nghe lời tuyên bố "$200/tháng" khi chưa biết quota; tin vào "$1K hoàn lại" mà không có bằng chứng.

## Trích nguyên văn
> "it's claude code for normies" [00:02:14]
> "Thank you so much, Cloud Code. Save me $1,000." [00:05:28]
> "Only thing I don't like about claude is it asks for permission." [00:08:00]
> "I think this is taking a bite out of Zapier's lunch." [00:08:57]
> "Don't buy it just yet." [00:10:12]
