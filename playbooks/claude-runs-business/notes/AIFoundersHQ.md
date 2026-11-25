---
video_id: rJSdQ9pLkas
channel: AIFoundersHQ
speaker: "Người dẫn kênh AI Founders (tên không nêu trong transcript; nhắc 'Dan' là cộng sự), chủ cộng đồng Skool + dịch vụ dựng agent"
title: "I Spent 60 Minutes Onboarding Claude. Now It Runs My Business."
date: 2026-04-24
url: https://www.youtube.com/watch?v=rJSdQ9pLkas
transcript: youtube-other/AIFoundersHQ/2026-04-24_i-spent-60-minutes-onboarding-claude-now-it-runs-my-business/transcript.md
views: 170940
duration: "15:26"
kind: tutorial
business: "Nhiều business/khách hàng của người nói (nhắc subfolder cho từng business và từng client, community trên Skool); không nêu quy mô doanh thu; không rõ có chiếu màn hình hay không (chỉ có transcript)"
claude_surface: [cowork, projects, skills, connectors-mcp, scheduled-tasks, claude-code, khác:plugins, khác:slash-commands, khác:sub-agents]
functions: [ops-admin, content-marketing, strategy, research]
evidence: claimed_only
bias: "Bán cộng đồng Skool trả phí (AI Founders Hive, ARC.OS course, Claude Academy, AI Agent Vault), dịch vụ dựng agent (Outcomes Mapping call), affiliate Coursera/Google trong mô tả; challenge 7 ngày miễn phí là phễu vào community [00:13:50]. Disclaimer tự nêu kết quả không đảm bảo."
---

## Tóm tắt (≤4 dòng)
Khung 5 bước "onboard Claude như nhân viên": (1) personal preferences, (2) folder làm "bàn làm việc" ánh xạ vào project, (3) connectors, (4) skills, (5) performance stack (plugins, slash commands, sub agents, scheduled tasks, routines). Nhiều lời khuyên thực dụng (import memory, đừng nối hết connector ngay) nhưng gần như không có ví dụ đầu-ra cụ thể hay số liệu kiểm chứng. Con số "tiết kiệm 5-15 giờ/tuần" chỉ là lời nói.

## Setup: cho Claude hiểu business thế nào
- Bước 1, Personal preferences: vào settings, capabilities, "import memory" để lấy prompt, đưa cho ChatGPT/Gemini cũ, rồi dán kết quả vào Claude với câu "here is context about me. What else do you need to know about me to be the most useful assistant possible?". Trả lời bằng giọng nói, dán kết quả cuối vào personal preferences [00:03:53], [00:04:39].
- Bước 2, "desk": nối một folder máy tính/cloud vào Cowork; mọi thứ Claude tạo lưu ở đó, mọi thứ cho Claude làm việc cũng để ở đó [00:05:13].
- Cấu trúc ví dụ: root `claude cowork` > subfolder mỗi business > subfolder mỗi project/client; mỗi subfolder ánh xạ tới một Claude project; nếu chưa biết cấu trúc thì nhờ Claude brainstorm [00:05:13], [00:06:00].
- Bước 3, connectors: Gmail, Drive, Notion, calendar, Slack, "dozens of others" qua MCP registry [00:06:57]. Ví dụ: nhờ Claude đọc cộng đồng school, tóm tắt 3 câu hỏi hay gặp nhất để trả lời trong buổi livestream; "30 giây" [00:06:57].
- Bước 4, skills = file hướng dẫn tái sử dụng; skill "motion graphics" của người nói biết brand, avatar, nội dung của mình và khách; dùng được giữa Cowork và Code [00:08:57], [00:09:23].

## Workflow
| # | Chức năng | Kích hoạt | Input → Claude làm gì → Output | Người còn làm gì | Công cụ | ts |
|---|---|---|---|---|---|---|
| 1 | research / support | Tay | Cộng đồng school → tóm tắt 3 câu hỏi thường gặp nhất → danh sách chuẩn bị cho buổi live | Trả lời trong buổi live | Cowork + connector school (nói qua MCP) | [00:06:57] |
| 2 | content-marketing | Tay (slash/skill) | Yêu cầu "create motion graphics" → Claude gọi skill motion graphics, làm theo brand/avatar đã khai | Duyệt | Skill | [00:08:57] |
| 3 | ops-admin / strategy | Lịch | "Mỗi thứ Hai 8h sáng: kiểm tra analytics, lấy 3 video tốt nhất tuần trước, viết tóm tắt" → kết quả vào Claude inbox hoặc nơi khác | Đọc | Scheduled task | [00:11:14] |
| 4 | ops-admin | Tay | Routine nhiều bước chạy theo yêu cầu (khác scheduled task chạy theo đồng hồ); 13 ví dụ ở video khác, không nêu ở đây | Kích hoạt | Routines | [00:11:14] |
| 5 | research | Tay | Sub agent chạy riêng để research/review tài liệu/scrape web trong khi Claude chính làm việc lớn | Tổng hợp | Sub agents | [00:10:42] |
| 6 | các việc lặp | Tay | Skill cho: proposal khách hàng, báo cáo tuần, email sequences, tóm tắt họp, lead qualification | Duyệt | Skills | [00:09:23] |

## Marketing: làm cụ thể thế nào
Video không dạy quy trình marketing cụ thể. Ý duy nhất: dùng thời gian tiết kiệm cho "sales conversations, offer refinement, content that converts" [00:12:24]; skill motion graphics giữ nhất quán hình ảnh theo brand [00:08:57]. Không có kênh, định dạng hay cách đo.

## Prompt / file mẫu được nói rõ
- Prompt onboarding nguyên ý: "here is context about me. What else do you need to know about me to be the most useful assistant possible? Feel free to ask me any questions." [00:03:53].
- Prompt scheduled task mẫu ở Workflow #3 [00:11:14].
- Tên tính năng: Claude "import memory" ở settings, capabilities [00:03:53].
- Không đưa nội dung skill hay CLAUDE.md thật; "exact prompts, templates, skill starters" nằm trong challenge 7 ngày (cần vào community) [00:13:50].

## Con số và mức bằng chứng
| Con số | Nói về gì | shown / claimed | ts |
|---|---|---|---|
| 5-15 giờ/tuần tiết kiệm | Solopreneur sau khi setup; "across the hundreds of founders in my community"; tự nói không đảm bảo | claimed | [00:12:24] |
| 5-10 giờ/tuần "có thể đang mất" | Chi phí của cách dùng sai | claimed | [00:01:32] |
| 60 phút onboard | Tiêu đề; không kể thời gian thật từng bước | claimed | tiêu đề |
| "30 giây" cho 3 câu hỏi thường gặp | Ví dụ connector | claimed | [00:06:57] |
| "hàng chục nghìn" người trong cùng hành trình | Community | claimed | [00:14:36] |

## Chỗ hỏng, giới hạn, cảnh báo
- Đừng nối mọi connector ngay ngày đầu; chọn 2-3 công cụ dùng hằng ngày, "more noise than signal is going to kill this step" [00:07:46].
- Giữ ranh giới riêng tư: ví dụ tạo một tài khoản Notion riêng cho Claude rồi mời vào đúng các trang muốn cho truy cập [00:07:46].
- Hầu hết người xem sẽ không làm theo ("not change a thing"); vì thế bán challenge [00:13:50].
- Kết quả "không bảo đảm", phụ thuộc cách tự động hoá và mức đều đặn [00:12:24].
- Không nói về Claude làm sai chỗ nào, chi phí gói, rủi ro prompt injection hay quota.
- Khung "employee, không phải calculator" hay nhưng mang tính marketing; không có bằng chứng kết quả [00:01:32].

## Với solo founder bán SaaS/app cho khách global
- **Đáng chép:** (1) lấy context từ ChatGPT/Gemini sang Claude qua import memory rồi để Claude phỏng vấn ngược; (2) folder-per-project ánh xạ Claude project; (3) nối ít connector, tài khoản riêng cho Claude; (4) skill hoá việc lặp lại; (5) scheduled task weekly analytics summary.
- **Bỏ qua / không hợp:** phần slash commands/sub agents/routines không có ví dụ; con số 5-15 giờ; challenge 7 ngày (phễu bán community).
- **Rủi ro khi chép:** tin con số tiết kiệm giờ; cấp quyền rộng cho Gmail/Drive/CRM; dành quá nhiều thời gian dựng hệ thống thay vì làm việc ra doanh thu.

## Trích nguyên văn
> "A skill is basically a reusable instruction file." [00:08:57]
> "do not connect everything on day one." [00:07:46]
> "More noise than signal is going to kill this step." [00:07:46]
> "setting Claude up like an employee typically eliminates somewhere between 5 and 15 hours a week of repetitive work" [00:12:24]
> "Of course, that's not a guarantee and results will depend on what you actually automate and how consistently you use it." [00:12:24]
