# Hi Tim — Blog, CV & Markdown Wiki

Bản chuyển tĩnh của ba trang thuộc [hitim.blog](https://hitim.blog/), giữ HTML nội dung, bố cục và CSS gốc, bổ sung menu **Wiki**.

| Trang | Đường dẫn |
|---|---|
| Home | `/hitim-blog/` |
| CV | `/hitim-blog/cv/` |
| About | `/hitim-blog/who-am-i/` |
| Wiki | `/hitim-blog/wiki/` |

## Bật GitHub Pages

Trong **Settings → Pages → Build and deployment → Source**, chọn **GitHub Actions**. Vào **Actions → Deploy GitHub Pages → Run workflow** nếu lần chạy đầu chưa thành công. Sau khi workflow hoàn tất, website nằm ở **https://izdoc.github.io/hitim-blog/**.

Mỗi lần commit vào `main`, workflow dựng lại và triển khai website.

## Cấu trúc

```text
templates/                 HTML của ba trang gốc, gồm CSS nội tuyến
assets/                    CSS, ảnh và font tải từ website gốc
wiki/                      Các bài Wiki Markdown, hỗ trợ thư mục con
scripts/build.py           Dựng HTML, menu Wiki và danh sách bài
scripts/check.py           Kiểm tra liên kết và tài nguyên cục bộ
.github/workflows/pages.yml Build và deploy GitHub Pages
migration-assets.json      Nguồn tài nguyên và các lỗi tải nếu có
```

## Viết Wiki

Tạo `wiki/chuyen-muc/ten-bai.md`, bắt đầu bằng `# Tiêu đề bài`. Commit vào `main`; bài được tự động thêm vào mục lục Wiki. Liên kết đến file `.md` tương đối được đổi thành đường dẫn trang HTML. Hỗ trợ bảng, fenced code và `[TOC]`. Đây là Wiki bên trong website và repository, không dùng tab GitHub Wiki riêng.

## Chạy trên máy

```sh
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/build.py --base-url "" --site-url "http://localhost:8000"
python scripts/check.py
python -m http.server 8000 --directory dist
```

Mở `http://localhost:8000`. Khi triển khai, workflow tự lấy đường dẫn gốc từ GitHub Pages, hỗ trợ cả project site và custom domain.

## Phạm vi chuyển đổi

- Sao chép nội dung công khai của đúng ba URL đã yêu cầu; không viết lại hoặc tóm tắt CV và About.
- Trang Home giữ nội dung các bài đang hiển thị tại thời điểm chuyển. Liên kết đến bài viết riêng, trang phân trang và các trang khác ngoài ba URL vẫn trỏ về website gốc.
- Bổ sung Wiki trống với một bài hướng dẫn. Các kho Wiki cũ chưa được nhập; có thể chép Markdown vào `wiki/` để xuất bản.
- Đã bỏ JavaScript theo dõi và thành phần cần máy chủ WordPress (đăng ký email, iframe, chia sẻ động). GitHub Pages chỉ phục vụ nội dung tĩnh.
- CSS và tài nguyên tải thành công được giữ trong `assets/`. Xem `migration-assets.json` để biết tài nguyên gốc không tải được; các URL đó vẫn được giữ làm nguồn bên ngoài.
- Không đổi DNS của `hitim.blog`. Chỉ chuyển domain khi anh đã kiểm tra bản GitHub Pages.

## Sửa ba trang gốc

Chỉnh file tương ứng trong `templates/`. Giữ `__BASE__` trong liên kết nội bộ để website chạy được dưới `/hitim-blog/` lẫn domain riêng. Giữ `__SITE__` cho URL metadata.

Nội dung thuộc Tim Nguyen. Các tài nguyên/theme bên thứ ba giữ quyền và giấy phép của chủ sở hữu tương ứng.
