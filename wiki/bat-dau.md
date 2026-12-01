# Bắt đầu với Wiki

Đây là nơi lưu các bài Wiki của Tim, viết bằng **Markdown** và quản lý ngay trong repository `hitim-blog`.

## Thêm bài mới

1. Tạo file `.md` trong thư mục `wiki/`, ví dụ `wiki/dotnet/dependency-injection.md`.
2. Dùng dòng đầu làm tiêu đề: `# Dependency Injection trong .NET`.
3. Viết nội dung và commit vào nhánh `main`.
4. GitHub Actions dựng lại website; bài mới tự xuất hiện trong mục **Wiki**.

Bài ví dụ trên có địa chỉ `/hitim-blog/wiki/dotnet/dependency-injection/`.

## Định dạng hỗ trợ

- Tiêu đề, danh sách, liên kết và hình ảnh.
- Bảng Markdown.
- Khối mã nguồn có tên ngôn ngữ.
- Mục lục tự động bằng `[TOC]`.

```csharp
public interface IWikiService
{
    string GetArticle(string slug);
}
```

## Liên kết giữa các bài

Dùng đường dẫn tương đối đến file Markdown, chẳng hạn `[Bài tiếp theo](dotnet/dependency-injection.md)`. Trình dựng sẽ đổi sang đường dẫn website.

Các bài Wiki cũ chưa được nhập vào thư mục này. Anh có thể đưa các file Markdown hiện có vào `wiki/`; giữ nguyên cấu trúc thư mục để tiện quản lý.
