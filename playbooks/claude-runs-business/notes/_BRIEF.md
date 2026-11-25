# Brief cho subagent: rút note từ video "Claude chạy business của tôi"

Mục tiêu cuối: một playbook để **một solo founder (ở VN, làm remote) bán SaaS/app cho khách global trả cao** dùng Claude chạy business, nhất là **marketing**, theo hướng **organic** (SEO/ASO, content, cộng đồng, email). Note của bạn là nguyên liệu cho playbook đó.

## Quy tắc
- Viết tiếng Việt, giữ nguyên thuật ngữ tiếng Anh khi cần (CLAUDE.md, skill, MCP, Cowork...).
- Mọi ý quan trọng phải có mốc thời gian `[hh:mm:ss]` lấy từ transcript.md (mốc cuối mỗi đoạn là `[bắt đầu → kết thúc]`, dùng mốc bắt đầu của đoạn chứa ý đó).
- **Không bịa.** Chỉ ghi điều video nói/chiếu. Không chắc thì ghi "không rõ". Auto-caption hay sai tên riêng: ghi đúng chữ trong transcript và đánh dấu "(caption có thể sai)".
- Tách rõ **bằng chứng**: con số được chiếu trên màn hình/kể có chi tiết (shown) ≠ chỉ nói miệng (claimed). Bạn chỉ có transcript, nên "shown" chỉ khi người nói mô tả rõ đang chiếu ("as you can see here...", "this is my dashboard...").
- Ghi **bias**: bán khoá học/cộng đồng, agency, tài trợ, affiliate link trong mô tả (đọc `description` trong meta.json cùng thư mục), video đăng cho kênh của chính sản phẩm.
- Không viết phần "áp dụng cho thị trường Việt Nam".
- Trích nguyên văn: tối đa 5 câu, mỗi câu ≤ 25 từ, phải khớp từng chữ với transcript.md. Kiểm bằng `grep -F "<câu>" <transcript.md>`; không khớp thì sửa hoặc bỏ.
- Ghi file bằng tool Write. Không dùng heredoc, không `rm`, không lệnh Bash dài. Không tạo subagent.

## Định dạng file note
Đường dẫn: `/Users/nguyencuong/Desktop/SAAS/playbooks/claude-runs-business/notes/<handle>.md` (handle = tên thư mục kênh trong youtube-other, ví dụ `nicksaraev.md`).

```markdown
---
video_id: ...
channel: <handle>
speaker: "tên người nói + vai trò"
title: "..."
date: YYYY-MM-DD
url: https://www.youtube.com/watch?v=...
transcript: youtube-other/<handle>/<thư mục>/transcript.md
views: <số>
duration: "mm:ss"
kind: practitioner | experiment | product_walkthrough | tutorial | interview
business: "loại business, quy mô (ai nói, có chiếu không), khách là ai"
claude_surface: [chọn từ: claude-ai-chat, projects, cowork, claude-code, managed-agents, skills, connectors-mcp, claude-in-chrome, scheduled-tasks, artifacts, api, khác:<tên>]
functions: [chọn từ: content-marketing, seo, social, email, ads, lead-gen-outbound, sales, customer-support, ops-admin, finance, research, product, hiring, strategy]
evidence: shown | partly_shown | claimed_only
bias: "..."
---

## Tóm tắt (≤4 dòng)

## Setup: cho Claude hiểu business thế nào
(file context, CLAUDE.md, brand voice, cấu trúc thư mục, connectors/MCP, memory, cách onboard — mỗi ý kèm [ts])

## Workflow
| # | Chức năng | Kích hoạt (tay / lịch / sự kiện) | Input → Claude làm gì → Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|

## Marketing: làm cụ thể thế nào
(kênh, định dạng content, bước, cách giữ giọng thương hiệu, cách đo; bỏ mục này nếu video không nói)

## Prompt / file mẫu được nói rõ
(nguyên văn hoặc mô tả sát; không bịa)

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|

## Chỗ hỏng, giới hạn, cảnh báo
(Claude làm sai gì, người nói dặn gì, chi phí, rủi ro bảo mật/uy tín)

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:** ...
- **Bỏ qua / không hợp:** ... (vì sao)
- **Rủi ro khi chép:** ...

## Trích nguyên văn
> "..." [hh:mm:ss]
```

Độ dài mục tiêu: 60–140 dòng mỗi note. Dày ở Workflow, Marketing, Chỗ hỏng; mỏng ở phần hype.

## Báo cáo cuối (ngắn, gửi lại cho người giao việc)
Với mỗi video: đường dẫn file note; 3 workflow đáng chép nhất (1 dòng mỗi cái, kèm ts); 1 dòng bias/độ tin. Cuối cùng: tối đa 5 dòng về mẫu chung bạn thấy lặp lại giữa các video của nhóm bạn.
