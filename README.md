# Hi Tim — Markdown Wiki, About & CV

Trang GitHub Pages của [hitim.blog](https://hitim.blog/) mở mục lục **Wiki** ngay tại trang chủ.

| Trang | Đường dẫn |
|---|---|
| Wiki | `/` và `/wiki/` |
| CV | `/cv/` |
| About | `/who-am-i/` |

## Bật GitHub Pages

Trong **Settings → Pages → Build and deployment → Source**, chọn **GitHub Actions**. Vào **Actions → Deploy GitHub Pages → Run workflow** nếu lần chạy đầu chưa thành công. Sau khi workflow hoàn tất, website nằm ở **https://wiki.hitim.blog/**.

Mỗi lần commit vào `main`, workflow dựng lại và triển khai website.

## Cấu trúc

```text
templates/                 HTML bố cục của Wiki, CV và About
posts/                     Bài viết blog Markdown lưu trữ trong repository
assets/                    CSS, ảnh và font tải từ website gốc
wiki/                      Các bài Wiki Markdown, hỗ trợ thư mục con
scripts/build.py           Dựng các trang HTML của website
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

Mở `http://localhost:8000`. Workflow triển khai dùng gốc của `wiki.hitim.blog`, với `--base-url ""`.

## Phạm vi chuyển đổi

- CV và About dùng HTML từ website gốc.
- Các bài blog Markdown trong `posts/` được lưu trữ trong repository.
- Đã bỏ JavaScript theo dõi và thành phần cần máy chủ WordPress (đăng ký email, iframe, chia sẻ động). GitHub Pages chỉ phục vụ nội dung tĩnh.
- CSS và tài nguyên tải thành công được giữ trong `assets/`. Xem `migration-assets.json` để biết tài nguyên gốc không tải được; các URL đó vẫn được giữ làm nguồn bên ngoài.
- Website dùng custom domain `wiki.hitim.blog`.

## Sửa bố cục trang

Chỉnh file tương ứng trong `templates/`. Giữ `__BASE__` trong liên kết nội bộ để website chạy được dưới `/` lẫn domain riêng. Giữ `__SITE__` cho URL metadata.

Nội dung thuộc Tim Nguyen. Các tài nguyên/theme bên thứ ba giữ quyền và giấy phép của chủ sở hữu tương ứng.
