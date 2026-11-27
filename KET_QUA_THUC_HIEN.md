# Kết quả thực hiện `plan.md`

## 1. Sản phẩm bàn giao

**Báo cáo PDF:** [`bao_cao_nhom20.pdf`](bao_cao_nhom20.pdf) — **55 trang**, gồm trang bìa, phần đầu, 7 chương, tài liệu tham khảo và 3 phụ lục.

**Mã nguồn chính:** [`bao_cao_nhom20.tex`](bao_cao_nhom20.tex).

Đã giữ document class `article`, font, lề, thông tin trường/khoa, học phần, giảng viên và ba thành viên của bìa có sẵn. Đề tài tiếng Việt/Anh được đặt ở trang mở đầu nội dung. Logo được tạo bản sao RGB không mất dữ liệu điểm ảnh để khắc phục ICC profile lỗi khi biên dịch; `figures/uet.jpg` gốc không bị thay đổi.

### Nội dung hoàn thành

1. Đọc văn bản toàn bộ bài báo 10 trang và slide 32 trang; kiểm tra các hình kiến trúc, công thức, bảng và đường cong.
2. Viết bảy chương tiếng Việt theo mạch bài toán → khảo sát → khoảng trống → phương pháp → thực nghiệm → ablation → kết luận.
3. Bổ sung tóm tắt, từ khóa, mục lục, danh mục hình/bảng và từ viết tắt.
4. Trình bày mô hình vật lý, Haar DWT/IWT, LFRN, DEN, hai adapters, residual RGB cộng một lần và hàm loss đầy đủ.
5. Tổng hợp bốn bảng benchmark với 7 phương pháp mỗi tập (**28 hàng**), chi phí, cấu hình huấn luyện và so sánh WDMamba.
6. Viết đủ **8 nhóm ablation / 23 hàng cấu hình** kể cả hàng mặc định lặp; mỗi nhóm có mục tiêu, giả thuyết, bảng, phân tích và kết luận lựa chọn.
7. Báo cáo có **23 bảng, 13 hình**, trong đó có sơ đồ TikZ, 5 biểu đồ PDF vẽ từ số liệu thật và 3 đường cong huấn luyện nguyên bản.
8. Tạo BibTeX với **15 tài liệu**, gồm hai nguồn nội bộ, 12 tài liệu từ danh mục nguồn và Depth Anything V2 bổ sung. Tên tác giả của ba bản thảo arXiv và metadata Depth Anything V2 đã được đối chiếu với arXiv; CAP được kiểm tra thêm qua Crossref.
9. Tạo phụ lục thông số/tái lập, đường cong và đối chiếu nguồn; đánh dấu `% TODO:` tại các thông tin chưa được cung cấp.
10. Biên dịch thành công, rà soát hình thức PDF và kiểm tra số liệu.

## 2. Kết quả kiểm tra

Lệnh biên dịch:

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error bao_cao_nhom20.tex
```

- XeLaTeX + BibTeX hoàn thành; nhật ký cuối không có warning, lỗi citation/reference, `Overfull`, `Underfull` hoặc thiếu ký tự.
- Mục lục, danh mục hình/bảng và các tham chiếu đã cập nhật.
- Đối chiếu bằng chương trình toàn bộ 28 bộ PSNR/SSIM/FPS benchmark và 23 hàng ablation với văn bản trích từ bài báo: khớp.
- Đối chiếu các bộ PSNR/SSIM/FPS trong bảng ablation LaTeX với dữ liệu đã nhập: khớp.
- Tính lại QSS từ cặp PSNR/FPS gốc; kiểm tra lại các tỷ lệ giảm tham số/GFLOPs và tăng tốc.
- Kiểm tra văn bản PDF: không có `??` hoặc ký tự thay thế, không có đoạn chữ vượt lề ngang.
- Kiểm tra hình thức qua ảnh render các trang; đã sửa sơ đồ tổng thể cho dễ đọc, rút gọn caption trong danh mục và gom đường cong huấn luyện vào một trang.
- Bản sao logo RGB có dữ liệu điểm ảnh giống logo gốc.
- Tóm tắt kiểm tra máy đọc được: `data/verification.json`.

### Các số liệu nổi bật đã xác minh

| Nội dung | Kết quả theo bài báo nguồn |
|---|---:|
| Parameters | 7.458 triệu |
| GFLOPs ở 256 × 256 | 28.57 |
| Giảm Parameters so với WDMamba | 33.74% |
| Giảm GFLOPs | 26.44% |
| Tăng FPS trên SOTS-ITS / SOTS-OTS | 25.50% / 33.63% |
| Tăng FPS trên I-HAZE / O-HAZE | 31.23% / 6.77% |
| Chênh PSNR trên SOTS-ITS / SOTS-OTS | −0.583 / −0.800 dB |
| Chênh PSNR trên I-HAZE / O-HAZE | +4.523 / +0.610 dB |
| PSNR tăng nhờ hai adapters so với compact không adapters | +0.415 dB |

**Phạm vi:** các số liệu mô hình là kết quả được hai PDF ghi nhận. Quá trình thực hiện kế hoạch này biên soạn và kiểm tra báo cáo, không chạy lại huấn luyện hoặc phép đo GPU.

## 3. Sai khác nguồn đã xử lý

- Slide 29 ghi FPS lần lượt 23.08, 24.97, 28.39, 16.97 cho SOTS-ITS, SOTS-OTS, I-HAZE, O-HAZE; các bảng chính và bài báo ghi 34.628, 37.580, 42.580, 17.375.
- Các chuỗi QSS `17,370`, `24,968`, `2,479`, `9,729` trên slide 29 không cùng thang giá trị với QSS trong bài báo. Chưa đủ metadata để xác định nguyên nhân.
- Quyết định: sử dụng nhất quán Bảng 3–4 bài báo cho PSNR/SSIM/FPS; tính lại QSS, không trộn slide 29 vào biểu đồ chính.
- Chuẩn hóa các sai khác QSS nhỏ ở slide 18–19 bằng cùng công thức; ví dụ DCP/I-HAZE là 0.00195 khi làm tròn năm chữ số, không phải 0.00197.
- Chuẩn hóa tên O-HAZY thành O-HAZE.
- Không dùng nhãn “Adapter” trên hình khái quát slide 8 để quy residual adapters cho WDMamba gốc.
- Không coi dấu 0 FLOPs của DCP/CAP trong slide là bằng chứng không có chi phí: báo cáo dùng “chưa đo”.

## 4. Thông tin còn thiếu hoặc cần xác minh

Các nội dung này nằm ở Phụ lục C và comment TODO trong LaTeX:

- Mã mô hình, cấu hình chi tiết LFSSBlock/scan, padding, fusion, activation/bias; kiến trúc lớp cụ thể của DetailAdapter và độ sâu DEN của checkpoint WDMamba.
- Peak learning rate, crop size, stage lengths, số epoch thực chạy, lịch EMA chi tiết, frozen layers và giao thức thích nghi cho từng mô hình/tập dữ liệu.
- Danh sách chia tập theo cảnh sạch, checkpoint/hash và metric protocol đầy đủ.
- Phiên bản framework/CUDA/cuDNN/toán tử; kích thước đầu vào, precision, batch, warmup, đồng bộ GPU, số lần lặp và phạm vi timing, bao gồm sinh depth hay không.
- Scalar logs, checkpoint EMA, ranh giới stage và epoch dừng thực tế; hình nguồn có nhãn early stopping nhưng đường cong vẫn tiếp tục.
- Ảnh input/GT/predictions có kiểm soát, cùng crop, cùng checkpoint và failure cases. Hai PDF chưa cung cấp đủ để lập bộ so sánh trực quan giữa mô hình.
- Nhiều random seed, sai số theo cảnh và tập sương thực lớn hơn; mỗi tập test thực hiện tại chỉ có 5 ảnh.
- Số đo Edge Camera, video/temporal consistency/flicker và ảnh hưởng detection/tracking chưa có.

Không còn lỗi kỹ thuật biên dịch đã biết. Các giới hạn còn lại thuộc dữ liệu và bằng chứng thực nghiệm nguồn.

## 5. Danh sách tệp tạo/chỉnh sửa

### Tệp chính được chỉnh sửa

- `bao_cao_nhom20.tex`
- `bao_cao_nhom20.pdf` (biên dịch lại)
- Các tệp trung gian cũ `.aux`, `.log`, `.out`, `.fls`, `.fdb_latexmk`, `.xdv` được công cụ biên dịch cập nhật.

### Tệp nội dung được tạo

```text
chapters/frontmatter.tex
chapters/chapter01_introduction.tex
chapters/chapter02_related_work.tex
chapters/chapter03_motivation.tex
chapters/chapter04_proposed_method.tex
chapters/chapter05_experiments.tex
chapters/chapter06_ablation_study.tex
chapters/chapter07_conclusion.tex
appendix/reproducibility.tex
references.bib
README.md
KET_QUA_THUC_HIEN.md
```

### Bảng, dữ liệu và script được tạo

```text
tables/lightwave/sots-its.tex
tables/lightwave/sots-ots.tex
tables/lightwave/i-haze.tex
tables/lightwave/o-haze.tex
data/benchmark.csv
data/ablation.csv
data/figure_sources.json
data/verification.json
scripts/prepare_assets.py
scripts/requirements.txt
```

### Hình được tạo/trích xuất

```text
figures/architecture/uet_rgb.png
figures/architecture/wavelet_bands.png
figures/architecture/inherited_ll_swap.png
figures/architecture/source_pipeline.png
figures/architecture/source_lfrn.png
figures/architecture/source_den.png
figures/architecture/source_backprop.png
figures/training/psnr.png
figures/training/ssim.png
figures/training/mse.png
figures/experiments/model_cost.pdf
figures/experiments/quality_speed.pdf
figures/experiments/qss_comparison.pdf
figures/experiments/ablation_qss.pdf
figures/experiments/ablation_speed.pdf
```

Sơ đồ tổng thể TikZ nằm trực tiếp trong `chapters/chapter04_proposed_method.tex`. Hai hình nguồn `source_pipeline.png`, `source_backprop.png` được lưu phục vụ đối chiếu; số hình thực sự đưa vào PDF là 13.

Tệp phụ được tạo bởi LaTeX/BibTeX: `bao_cao_nhom20.bbl`, `.blg`, `.toc`, `.lof`, `.lot`. Các hình/bảng cũ không liên quan và `plan.md` được giữ nguyên. Hai PDF nguồn trong Downloads không được chỉnh sửa.
