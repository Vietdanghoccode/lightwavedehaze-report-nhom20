# Báo cáo cuối kỳ — Nhóm 20

**Đề tài:** Nghiên cứu và phát triển mô hình khử sương ảnh đơn hiệu suất cao hướng tới ứng dụng trên hệ thống Edge Camera.

## Cùng chỉnh sửa báo cáo

Mọi người có thể mở issue để góp ý hoặc fork repository, chỉnh sửa và gửi pull request về nhánh `main`. Xem [hướng dẫn đóng góp](CONTRIBUTING.md) để biết quy trình và lệnh kiểm tra trước khi gửi thay đổi.

## Đọc và biên dịch

- PDF: `bao_cao_nhom20.pdf`.
- File chính: `bao_cao_nhom20.tex` (giữ document class `article`, font và thông tin bìa có sẵn).
- Nội dung: `chapters/`, phụ lục: `appendix/`, bibliography: `references.bib`.
- Biên dịch từ thư mục này bằng TeX Live có XeLaTeX và BibTeX:

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error bao_cao_nhom20.tex
```

Không cần Python hoặc hai PDF nguồn để biên dịch: mọi hình và bảng được sử dụng đã lưu trong dự án.

## Tái tạo hình và dữ liệu bảng

```bash
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/prepare_assets.py \
  --slides '/home/viet/Downloads/LIGHTWAVEDEHAZE.pdf' \
  --paper '/home/viet/Downloads/main (1).pdf'
```

Script trích ảnh nhúng nguyên vẹn, xuất 5 biểu đồ PDF, 4 bảng benchmark LaTeX và 2 CSV. Số đo PSNR/SSIM/FPS lấy từ bảng nguồn; QSS tính lại theo quy ước 8-bit. Script không huấn luyện hoặc tạo kết quả mô hình. Nguồn hình có trong `data/figure_sources.json`.

## Tính chính xác và phạm vi

- Các kết quả thực nghiệm được tổng hợp từ hai PDF, chưa chạy lại độc lập.
- Sử dụng nhất quán Bảng 3–4 bài báo thay cho số FPS/QSS khác biệt ở slide 29.
- Các bảng ablation ghi đầy đủ 23 hàng trong 8 nhóm (có hàng mặc định lặp).
- Chưa có bằng chứng triển khai Edge Camera, video hoặc cải thiện detection/tracking.
- Thông tin còn thiếu được đánh dấu `% TODO:` trong LaTeX và liệt kê ở Phụ lục C cùng `KET_QUA_THUC_HIEN.md`.
- Các tệp hình/bảng cũ về fading/pathloss trong `figures/`, `tables/` được giữ nguyên; nội dung mới dùng các thư mục con riêng.
