# Jarvis AI · Brand Kit

Trang bộ nhận diện thương hiệu Jarvis AI cho team: logo (ngang, dọc, biểu tượng), quy chuẩn khoảng cách, font Mona Sans, màu sắc, quy tắc đúng/sai, icon app & favicon, họa tiết, mẫu ứng dụng, **tạo danh thiếp** và **chữ ký email**.

Site tĩnh, không cần build. Toàn bộ trang nằm trong `public/`.

```
public/
├── index.html                 # Trang brandkit (font, SVG nhúng sẵn; tải SVG/PNG/ZIP ngay trên trình duyệt)
└── assets/
    ├── favicon.svg
    ├── logo-email.png         # Logo cho chữ ký email (link cố định)
    ├── svg/*.svg              # 35 file gốc: logo, icon, họa tiết, nền chia chương, danh thiếp, post, slide chia chương
    └── png/                   # favicon, apple-touch-icon, ảnh og:image
```

## Chạy thử

```bash
python3 -m http.server 8080 -d public   # mở http://localhost:8080
```

## Deploy

**Docker / nginx** (giống các service khác của Jarvis):

```bash
docker build -t jarvis-brandkit .
docker run -d -p 8080:80 --name jarvis-brandkit jarvis-brandkit
```

**Đang chạy:** https://brandkit-rose.vercel.app (Vercel tự deploy mỗi lần push lên `main`).

**Host tĩnh** (Cloudflare Pages, Netlify, Vercel, GitHub Pages, S3…): trỏ thư mục publish vào `public/`, không có build command.

Sau khi deploy lên **https**, ô "Link ảnh logo" trong mục Chữ ký email tự điền `https://<domain>/assets/logo-email.png`, nên chữ ký dán vào Gmail/Outlook hiển thị logo ngay.

## Cập nhật thiết kế

Trang được dựng từ artifact thiết kế gốc trên claude.ai. Khi thay `public/index.html` bằng bản mới, chạy lại:

```bash
python3 scripts/export-assets.py   # xuất lại public/assets/svg + PNG (cần Google Chrome/Chromium)
```

Lưu ý khi lấy bản mới từ artifact: hàm `save()` trong bản gốc chỉ tải file được trên claude.ai; bản trong repo đã đổi sang tải trực tiếp trên trình duyệt (Blob + `<a download>`). Giữ lại thay đổi đó, cùng các thẻ favicon/og trong `<head>`.
