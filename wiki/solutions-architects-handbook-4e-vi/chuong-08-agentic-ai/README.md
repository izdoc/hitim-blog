# Chương 8 — Các mẫu thiết kế ứng dụng Agentic AI

[Mục lục sách](../README.md)

**Đã dịch hết chương.** Bản dịch nháp bao phủ trang PDF 369–421, từ mở đầu đến tổng kết.

## Mở đầu

Trong các chương trước, bạn đã tìm hiểu cách các cloud-native architecture pattern giúp xây dựng ứng dụng có thể mở rộng, phục hồi, tích hợp và vận hành tin cậy. Bạn cũng đã học các nguyên tắc kiến trúc agentic AI, gồm ranh giới tự chủ, control plane, memory, orchestration, governance và safety. Chương này áp dụng những nền tảng đó thành các application design pattern thực tế.

Các tổ chức đang tiến xa hơn chatbot đơn giản và bản trình diễn proof of concept. Họ muốn hệ thống AI có thể truy xuất tri thức doanh nghiệp, kết hợp với context của người dùng và ứng dụng để tạo câu trả lời phù hợp. Hệ thống cũng có thể lập kế hoạch công việc, dùng tool đã được phê duyệt, phối hợp với agent khác và hỗ trợ con người quyết định. Sự thay đổi này tạo ra trách nhiệm kiến trúc mới: ngoài tương tác với model, bạn còn phải thiết kế dữ liệu, tích hợp, cơ chế kiểm soát và workflow bao quanh model.

Ứng dụng agentic AI trên production cần kênh trải nghiệm, identity, quyền truy cập model, retrieval, memory, workflow state, tool gateway, policy check, observability, evaluation, phê duyệt của con người và bằng chứng audit. Thiếu các thành phần này, ứng dụng có thể chạy được trong demo nhưng thất bại khi vận hành thực tế. Nó có thể gọi sai tool, dùng context lỗi thời, làm lộ dữ liệu nhạy cảm, retry hành động không an toàn hoặc tạo câu trả lời không có đủ cơ sở để giải trình.

Chương sử dụng một lộ trình ra quyết định thực tế. Bạn bắt đầu từ các agentic pattern đơn giản, rồi đến workflow orchestration, phối hợp multi-agent, memory, tích hợp tool, governance, deployment, các use case theo ngành và anti-pattern. Trình tự này giúp tránh sai lầm phổ biến: dùng thiết kế multi-agent phức tạp trong khi một pattern đơn giản, an toàn hơn đã đáp ứng tốt.

Các chủ đề của chương theo thứ tự bản gốc:

1. [Giới thiệu các mẫu thiết kế ứng dụng agentic AI](01-gioi-thieu.md).
2. [Lựa chọn agentic AI pattern phù hợp](02-lua-chon-pattern.md).
3. [Các pattern ứng dụng single-agent](03-single-agent.md).
4. [Các pattern điều phối agentic workflow](04-workflow-orchestration.md).
5. [Các pattern phối hợp multi-agent](05-multi-agent.md).
6. [Các pattern thiết kế context, state và memory](06-context-state-memory.md).
7. [Tích hợp tool, API và agent protocol](07-tool-api-protocol.md).
8. [Các cơ chế kiểm soát safety, governance và reliability](08-safety-governance-reliability.md).
9. [Các mô hình kiến trúc deployment và platform](09-deployment-platform.md).
10. [Ứng dụng kiến trúc Agentic AI theo từng ngành](10-industry-use-cases.md).
11. [Các anti-pattern phổ biến trong kiến trúc Agentic AI](11-anti-patterns.md).
12. [Kết hợp các pattern](12-putting-patterns-together.md).
13. [Checklist đánh giá Well-Architected cho kiến trúc Agentic AI](13-well-architected-checklist.md).
14. [Tổng kết Chương 8](14-tong-ket.md).

Chương 4 đã xây dựng nền tảng nguyên tắc của kiến trúc agentic AI; Chương 7 giới thiệu các cloud-native pattern. Chương này áp dụng hai nền tảng đó vào ứng dụng agentic AI có thể vận hành trên production.
