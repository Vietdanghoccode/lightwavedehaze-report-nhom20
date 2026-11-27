# Báo cáo cuối kỳ — Nhóm 20

**Đề tài:** Nghiên cứu và phát triển mô hình khử sương ảnh đơn hiệu suất cao hướng tới ứng dụng trên hệ thống Edge Camera.

## Cùng chỉnh sửa báo cáo

Mọi người có thể mở issue để góp ý hoặc fork repository, chỉnh sửa và gửi pull request về nhánh `main`. Xem [hướng dẫn đóng góp](CONTRIBUTING.md) để biết quy trình và lệnh kiểm tra trước khi gửi thay đổi.

## Đọc và biên dịch

- PDF: `bao_cao_nhom20.pdf`.
- File chính: `bao_cao_nhom20.tex` (document class `article`, phông Latin Modern Roman, trình bày theo `Template.pdf`).
- Nội dung: 5 phần chính trong `chapters/`, phần phân công trong `chapters/work_distribution.tex`, bibliography trong `references.bib`.
- Biên dịch từ thư mục này bằng TeX Live có XeLaTeX và BibTeX:

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error bao_cao_nhom20.tex
```

Không cần Python hoặc hai PDF nguồn để biên dịch: mọi hình và bảng được sử dụng đã lưu trong dự án.

### Thông tin và trình bày trang bìa

Các biến đầu `bao_cao_nhom20.tex` quản lý tên đại học, trường, báo cáo, học phần, đề tài, địa điểm và năm. Lớp hiện tại là `INT3507 1`. Tên bộ môn trên bìa dùng chung biến `\TenMonHoc`; đối số tùy chọn của `\TenDeTai` quy định ngắt dòng trên bìa. Danh sách giảng viên và ba thành viên Nhóm 20 nằm trong môi trường `titlepage`.

Bìa có khung đôi và các khối thông tin căn giữa theo mẫu. Nội dung dùng khổ A4, lề trái/phải 2,5 cm và trên/dưới 3 cm, cỡ chữ 12 pt, giãn dòng đơn; số trang Ả Rập liên tục từ mục lục, tiêu đề đánh số phân cấp và hình/bảng đánh số liên tục trong toàn báo cáo.

### Cấu trúc theo mục 11 của `plan.md`

1. Giới thiệu — `chapters/chapter01_introduction.tex`.
2. Cơ sở lý thuyết — `chapters/chapter02_theoretical_background.tex` (gồm Haar, Mamba, WDMamba và thí nghiệm LL swap kế thừa).
3. Phương pháp — `chapters/chapter03_method.tex` (gồm động lực thiết kế, kiến trúc, adapters và loss).
4. Kết quả và phân tích — `chapters/chapter04_results_analysis.tex` (8 nhóm ablation tại mục 4.9, thảo luận tại 4.10).
5. Kết luận và đề xuất hướng phát triển — `chapters/chapter05_conclusion.tex`.
6. Danh mục tài liệu tham khảo — đánh số tự động bằng `\bibsection` của `natbib`.
7. Phân công công việc — `chapters/work_distribution.tex`.

Phần đầu giữ mục lục ba cấp → danh sách bảng → danh mục hình ảnh → tóm tắt/từ khóa → từ viết tắt. Báo cáo kết thúc tại phần 7; phụ lục A–C đã được bỏ khỏi bản biên dịch. Các bảng nội dung và từ viết tắt đều có đường kẻ ô; bảng dài lặp tiêu đề khi sang trang. Bảng phân công có nền xanh nhạt và **đang chờ xác nhận nhiệm vụ/tỷ lệ đóng góp**.

Bản PDF sau điều chỉnh có **43 trang, 20 bảng, 10 hình và 13 tài liệu tham khảo**. Nội dung được trình bày theo văn phong nghiên cứu thực nghiệm, từ thiết kế mô hình và cấu hình huấn luyện đến kết quả đối chứng, ablation và kết luận. Các đoạn nhắc tới hai tài liệu nguồn nội bộ đã được bỏ khỏi nội dung và danh mục tài liệu tham khảo. Kết quả kiểm tra được ghi tại `data/verification.json` và `KET_QUA_THUC_HIEN.md`.

## Tái tạo hình và dữ liệu bảng

```bash
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/prepare_assets.py \
  --slides '/home/viet/Downloads/LIGHTWAVEDEHAZE.pdf' \
  --paper '/home/viet/Downloads/main.pdf'
```

Script trích ảnh nhúng nguyên vẹn, xuất 5 biểu đồ PDF, 4 bảng benchmark LaTeX và 2 CSV. Số đo PSNR/SSIM/FPS lấy từ bảng nguồn; QSS tính lại theo quy ước 8-bit. Script không huấn luyện hoặc tạo kết quả mô hình. Nguồn hình có trong `data/figure_sources.json`.

Tệp bài báo hiện có tên `main.pdf`, có SHA-256 trùng với tệp `main (1).pdf` đã dùng ở lần biên soạn trước. Tham số `--paper` cho phép chỉ rõ tên tệp thực tế. Phần sinh bảng trong script xuất kiểu kẻ ô và giữ nguyên cách tính QSS.

## Tính chính xác và phạm vi

- Các kết quả thực nghiệm được tổng hợp từ hai PDF, chưa chạy lại độc lập.
- Sử dụng nhất quán Bảng 3–4 bài báo thay cho số FPS/QSS khác biệt ở slide 29.
- Các bảng ablation ghi đầy đủ 23 hàng trong 8 nhóm (có hàng mặc định lặp).
- Chưa có bằng chứng triển khai Edge Camera, video hoặc cải thiện detection/tracking.
- Thông tin còn thiếu được đánh dấu `% TODO:` trong LaTeX và liệt kê ở `KET_QUA_THUC_HIEN.md`.
- Các tệp hình/bảng cũ về fading/pathloss trong `figures/`, `tables/` được giữ nguyên; nội dung mới dùng các thư mục con riêng.
