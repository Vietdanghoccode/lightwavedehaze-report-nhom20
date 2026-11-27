# Hướng dẫn đóng góp

Mọi người có thể đề xuất chỉnh sửa nội dung, công thức, hình/bảng hoặc cách trình bày báo cáo thông qua issue và pull request.

## Quy trình chỉnh sửa

1. Fork repository về tài khoản GitHub của bạn và clone bản fork.
2. Tạo nhánh cho thay đổi, ví dụ:

   ```bash
   git switch -c docs/cap-nhat-bao-cao
   ```

3. Sửa nội dung trong `chapters/`, `appendix/`, `references.bib` hoặc các tệp liên quan.
4. Biên dịch từ thư mục gốc:

   ```bash
   latexmk -xelatex -interaction=nonstopmode -halt-on-error bao_cao_nhom20.tex
   ```

5. Kiểm tra PDF, citation, tham chiếu, bảng và hình. Khi thay đổi báo cáo, cập nhật cả `bao_cao_nhom20.pdf` tương ứng; các tệp build trung gian đã được bỏ qua bởi `.gitignore`.
6. Commit, push nhánh lên bản fork và mở pull request về nhánh `main` của repository gốc. Mô tả phần thay đổi và cách kiểm tra.

## Quy ước nội dung

- Viết bằng tiếng Việt học thuật, giữ cấu trúc và thông tin hành chính hiện có.
- Ghi nguồn cho số liệu và tài liệu tham khảo. Nếu thay số liệu, cập nhật đồng bộ bảng, biểu đồ, CSV và phần phân tích liên quan.
- Phân biệt kết quả thực nghiệm được nguồn ghi nhận với những nội dung cần kiểm chứng; dùng `% TODO:` cho thông tin chưa xác nhận.
- Nếu chỉnh script vẽ biểu đồ, xem cách tái tạo trong `README.md`. Việc biên dịch LaTeX thông thường không cần hai PDF nguồn.

Repository public cho phép mọi người đọc, fork và gửi pull request. Quyền push trực tiếp do chủ repository cấp cho collaborator.
