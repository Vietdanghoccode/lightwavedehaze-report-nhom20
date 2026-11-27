# Nhiệm vụ: Xây dựng báo cáo nghiên cứu cuối kỳ bằng LaTeX

> **Cập nhật kế hoạch theo `Template.pdf` — 27/11/2026**
>
> Nhiệm vụ của lượt cập nhật này là đọc mẫu, đối chiếu dự án hiện tại và ghi kế hoạch điều chỉnh vào chính tệp này. **Mục 11 là kế hoạch áp dụng mới nhất**, được ưu tiên khi có khác biệt về cấu trúc hoặc trình bày với các mục 1–10.
>
> Các quyết định đã được người dùng xác nhận:
> - Gộp nội dung hiện có thành **5 phần nội dung chính** theo mẫu.
> - Giữ **tóm tắt, từ khóa, danh mục từ viết tắt và các phụ lục**.
> - Chuyển bảng sang **kiểu có đường kẻ ô** và thêm **phần phân công công việc**.
> - Mã lớp: **INT3507 1**. Nhiệm vụ và tỷ lệ đóng góp của các thành viên **chưa chốt**, cần bổ sung sau.
>
> Các mục 1–10 lưu yêu cầu biên soạn nghiên cứu ban đầu để đối chiếu nội dung. Cấu trúc 7 chương ở mục 4 sẽ được ánh xạ theo mục 11; các câu yêu cầu triển khai ngay ở cuối kế hoạch cũ không mở rộng phạm vi của lượt lập kế hoạch này.

Bạn hãy đóng vai trò là một nhà nghiên cứu trong lĩnh vực Computer Vision, Deep Learning và Image Restoration, đồng thời có kinh nghiệm viết báo cáo khoa học bằng LaTeX.

## 1. Nguồn tài liệu

Đọc và phân tích toàn bộ hai file PDF sau:

- `/home/viet/Downloads/LIGHTWAVEDEHAZE.pdf`: Slide trình bày nghiên cứu, chứa kiến trúc mô hình, phương pháp triển khai, kết quả thực nghiệm và Ablation Study.
- `/home/viet/Downloads/main (1).pdf`: Bài báo khoa học LightWaveDehaze: Efficient Single-Image Dehazing with Wavelet–Mamba Restoration and Residual Adapters.

Sử dụng hai tài liệu trên làm nguồn thông tin chính để xây dựng báo cáo cuối kỳ.

Cần đọc đầy đủ nội dung văn bản, công thức toán học, hình ảnh kiến trúc, bảng số liệu và biểu đồ thực nghiệm trong cả hai tài liệu.

## 2. Yêu cầu thực hiện

- Kiểm tra toàn bộ cấu trúc thư mục làm việc hiện tại.
- Xác định file LaTeX chính, các file chương, file bibliography, thư mục hình ảnh và template báo cáo hiện có.
- Trực tiếp chỉnh sửa các file LaTeX trong thư mục làm việc hiện tại.
- Tận dụng template, định dạng, cấu trúc và các package LaTeX đang có.
- Giữ nguyên thông tin trang bìa, tác giả, giảng viên hướng dẫn, đơn vị và các thông tin hành chính nếu đã có.
- Nếu dự án chưa có cấu trúc báo cáo phù hợp, chủ động tổ chức lại thành các chương và mục rõ ràng.
- Không chỉ trả về hướng dẫn hoặc đoạn mã LaTeX trong terminal. Hãy thực sự tạo và chỉnh sửa các file cần thiết.
- Không chỉnh sửa hai file PDF nguồn trong thư mục Downloads.
- Không xóa các file hoặc nội dung không liên quan đến nhiệm vụ.

## 3. Định hướng nội dung báo cáo

Báo cáo cần được viết bằng tiếng Việt, sử dụng văn phong học thuật, khách quan, rõ ràng, phù hợp với báo cáo nghiên cứu khoa học của sinh viên ngành Công nghệ thông tin.

Các thuật ngữ chuyên ngành tiếng Anh cần được giữ lại hoặc chú thích khi xuất hiện lần đầu.

Tên đề tài đề xuất:

**Nghiên cứu và phát triển mô hình khử sương ảnh đơn hiệu suất cao hướng tới ứng dụng trên hệ thống Edge Camera**

Tên tiếng Anh:

**LightWaveDehaze: Efficient Single-Image Dehazing with Wavelet–Mamba Restoration and Residual Adapters**

Báo cáo cuối kỳ phải làm rõ các câu hỏi sau:

1. Bài toán nghiên cứu là gì và tại sao cần giải quyết?
2. Các hướng tiếp cận hiện có là gì?
3. Những phương pháp hiện tại còn tồn tại hạn chế nào?
4. Tại sao lựa chọn WDMamba làm mô hình tham chiếu?
5. LightWaveDehaze đã cải tiến những thành phần nào?
6. Những công việc nào đã được triển khai thực tế?
7. Kết quả thực nghiệm chứng minh hiệu quả cải tiến như thế nào?
8. Mức độ giải quyết bài toán ban đầu ra sao?
9. Những hạn chế còn tồn tại và hướng phát triển tiếp theo là gì?

Xây dựng báo cáo theo mạch lập luận:

Xác định bài toán → Khảo sát phương pháp hiện có → Xác định khoảng trống nghiên cứu → Đề xuất giải pháp → Triển khai → Thực nghiệm → Đánh giá → Kết luận.

## 4. Cấu trúc chi tiết báo cáo

### Phần đầu báo cáo

- Trang bìa.
- Tóm tắt đề tài (Abstract).
- Từ khóa (Keywords).
- Mục lục.
- Danh mục hình ảnh.
- Danh mục bảng biểu.
- Danh mục từ viết tắt.

### Chương 1. Tổng quan và phát biểu bài toán (Problem Statement)

#### 1.1. Bối cảnh nghiên cứu

- Ảnh hưởng của sương mù đến chất lượng hình ảnh.
- Sự suy giảm độ tương phản, màu sắc và chi tiết.
- Ảnh hưởng đối với các hệ thống thị giác máy tính.
- Ứng dụng trong camera giám sát, giao thông thông minh và Edge Camera.
- Vai trò tiềm năng của khử sương đối với Object Detection và Object Tracking.

#### 1.2. Phát biểu bài toán Single-Image Dehazing

- Định nghĩa đầu vào và đầu ra của bài toán.
- Trình bày Atmospheric Scattering Model.
- Giải thích ý nghĩa vật lý của từng thành phần trong công thức.
- Phân tích tính ill-posed của bài toán khử sương ảnh đơn.

#### 1.3. Các thách thức

- Chất lượng khôi phục hình ảnh.
- Tốc độ suy luận.
- Độ phức tạp tính toán.
- Giới hạn tài nguyên trên thiết bị Edge.
- Khả năng tổng quát hóa trên dữ liệu sương thực tế.

#### 1.4. Mục tiêu nghiên cứu

- Xây dựng mô hình khử sương ảnh đơn hiệu quả.
- Giảm số lượng tham số và GFLOPs.
- Tăng tốc độ suy luận.
- Duy trì chất lượng khôi phục phù hợp.
- Hướng tới ứng dụng trên Edge Camera.

#### 1.5. Phạm vi nghiên cứu

Phân biệt rõ phạm vi đã thực nghiệm trên ảnh đơn với mục tiêu ứng dụng trên camera và thiết bị Edge trong tương lai.

#### 1.6. Đóng góp chính của đề tài

Tóm tắt các đóng góp thực sự của LightWaveDehaze.

### Chương 2. Các nghiên cứu liên quan (Related Work)

#### 2.1. Các phương pháp dựa trên Physical Prior

- Dark Channel Prior (DCP).
- Color Attenuation Prior (CAP).
- Nguyên lý hoạt động.
- Ưu điểm và hạn chế.

#### 2.2. Các phương pháp dựa trên CNN

- Tổng quan về CNN trong bài toán Image Dehazing.
- GridDehazeNet.
- Khả năng trích xuất đặc trưng đa tỷ lệ.
- Ưu điểm và hạn chế.

#### 2.3. Các phương pháp dựa trên Transformer

- Attention và khả năng khai thác ngữ cảnh toàn cục.
- MB-TaylorFormer V2.
- Phân tích chất lượng khôi phục và chi phí tính toán.
- Phân biệt linear attention với global softmax self-attention.

#### 2.4. Các phương pháp sử dụng thông tin độ sâu

- Depth-guided Dehazing.
- UDPNet.
- Vai trò của Depth Anything V2.
- Chi phí tính toán của toàn bộ pipeline, bao gồm mô hình ước lượng độ sâu.

#### 2.5. Các phương pháp dựa trên Wavelet và State Space Model

- Discrete Wavelet Transform.
- State Space Model và Mamba.
- WDMamba.
- Ưu điểm của việc kết hợp miền tần số và mô hình hóa ngữ cảnh toàn cục.

#### 2.6. So sánh và đánh giá các hướng tiếp cận

Tạo bảng tổng hợp các phương pháp theo những tiêu chí:

- Nguyên lý hoạt động.
- Khả năng khai thác thông tin cục bộ.
- Khả năng khai thác thông tin toàn cục.
- Chất lượng khôi phục.
- Tốc độ xử lý.
- Chi phí tính toán.
- Ưu điểm.
- Hạn chế.

Phân tích sự đánh đổi giữa chất lượng và tốc độ của các phương pháp hiện có, từ đó dẫn đến hướng nghiên cứu của LightWaveDehaze.

### Chương 3. Cơ sở nghiên cứu và định hướng cải tiến (Motivation and Research Gap)

#### 3.1. Sự đánh đổi giữa chất lượng và tốc độ

Phân tích kết quả của các mô hình hiện có dựa trên PSNR, SSIM, FPS, Parameters và GFLOPs.

Làm rõ lý do không chỉ tập trung tối đa hóa PSNR mà còn cần quan tâm tới hiệu quả suy luận.

#### 3.2. Phân tích ảnh trên miền tần số

- Haar Wavelet Transform.
- Các thành phần LL, LH, HL và HH.
- Đặc điểm của thành phần tần số thấp và tần số cao.
- Mối liên hệ giữa sương mù và thành phần tần số thấp.
- Thí nghiệm hoán đổi thành phần tần số thấp được kế thừa từ WDMamba.

Cần phân biệt rõ thí nghiệm và phát hiện được kế thừa từ WDMamba với đóng góp mới của đề tài.

#### 3.3. Kiến trúc mô hình tham chiếu WDMamba

Trình bày:

- Haar DWT.
- Low-Frequency Restoration Network (LFRN).
- Mamba-based processing.
- Inverse Wavelet Transform (IWT).
- Detail Enhancement Network (DEN).
- Luồng xử lý tổng thể của mô hình.

#### 3.4. Phân tích hạn chế và khoảng trống nghiên cứu

- Chi phí tính toán của mô hình tham chiếu.
- Tiềm năng tinh gọn Detail Enhancement Network.
- Sự đánh đổi giữa độ sâu mạng và chất lượng phục hồi.
- Nhu cầu bù đắp chất lượng bị suy giảm sau khi tinh gọn.

Không suy diễn DEN là nút thắt hiệu năng duy nhất nếu chưa có kết quả profiling chứng minh.

#### 3.5. Định hướng cải tiến

- Kế thừa Wavelet–Mamba Low-Frequency Restoration.
- Tinh gọn Detail Enhancement Network.
- Bổ sung FeatureAdapter.
- Bổ sung DetailAdapter.
- Tối ưu cấu hình kiến trúc thông qua thực nghiệm.
- Điều chỉnh hàm loss.

### Chương 4. Phương pháp đề xuất – LightWaveDehaze (Proposed Method)

Đây là chương trọng tâm của báo cáo. Cần trình bày chi tiết các thành phần đã triển khai, cơ sở thiết kế và sự khác biệt so với WDMamba.

#### 4.1. Kiến trúc tổng thể

- Trình bày pipeline của LightWaveDehaze.
- Minh họa luồng dữ liệu từ ảnh đầu vào đến ảnh đầu ra.
- Phân biệt rõ các module kế thừa và các module được cải tiến.
- Trình bày công thức toán học tương ứng với từng giai đoạn.

#### 4.2. Low-Frequency Restoration Network

- Phân rã Haar Wavelet.
- Xử lý thành phần LL.
- Kiến trúc Encoder–Decoder.
- LFSSBlock và Mamba.
- Skip Connection và Residual Learning.
- Cấu hình [1, 2, 2, 4] gồm 19 LFSSBlocks.
- Tái tạo ảnh bằng IWT.

#### 4.3. Compact Detail Enhancement Network

- Nguyên lý hoạt động của DEN.
- Phương pháp tinh gọn kiến trúc.
- Cấu hình 3 refinement groups, mỗi group gồm 2 U-Blocks.
- Feature Enhancement Module.
- Spatial Branch.
- Fourier Branch.
- Channel Attention Fusion.
- Lý do lựa chọn cấu hình hiện tại.

#### 4.4. FeatureAdapter

- Động lực bổ sung FeatureAdapter.
- Vị trí của module trong kiến trúc.
- Cấu trúc Pointwise Convolution, Depthwise Convolution và Residual Connection.
- Quá trình biến đổi số kênh từ 16 lên 32 và trở lại 16.
- Depthwise Convolution kích thước kernel 5 × 5.
- Biểu diễn toán học.
- Vai trò hiệu chỉnh đặc trưng trong mạng đã được tinh gọn.

#### 4.5. DetailAdapter

- Động lực bổ sung DetailAdapter.
- Cơ chế hiệu chỉnh ảnh RGB.
- Biểu diễn toán học của residual correction.
- Phân biệt FeatureAdapter và DetailAdapter.
- Cơ chế zero-initialization của lớp convolution cuối.
- Đảm bảo residual correction chỉ được cộng một lần tại đầu ra.

#### 4.6. Hàm mất mát và chiến lược huấn luyện

Trình bày đầy đủ hàm loss:

L = L_MSE + 0.02 × L_1 + 0.01 × L_edge.

Giải thích:

- Mean Squared Error Loss.
- L1 Loss.
- Edge Loss.
- Quá trình lan truyền ngược.
- Vai trò của từng thành phần.
- Ảnh hưởng của hàm loss đối với chất lượng khôi phục.
- Các thành phần loss chỉ được sử dụng khi huấn luyện, không làm tăng chi phí suy luận.

#### 4.7. Tổng hợp các cải tiến so với WDMamba

Tạo bảng so sánh giữa WDMamba và LightWaveDehaze.

Phân loại rõ:

- Thành phần kế thừa.
- Thành phần được tinh gọn.
- Thành phần được bổ sung.
- Thành phần được điều chỉnh trong huấn luyện.
- Các đóng góp thực nghiệm.

Không được tuyên bố Wavelet, Mamba hoặc kiến trúc phục hồi hai giai đoạn là phát minh mới của LightWaveDehaze.

### Chương 5. Triển khai thực nghiệm và kết quả (Experiments and Results)

#### 5.1. Môi trường triển khai

- Phần cứng.
- GPU NVIDIA A100-SXM4-80GB.
- CPU x86_64, 12 cores.
- Các thông tin môi trường phần mềm nếu được xác nhận trong tài liệu hoặc mã nguồn.

#### 5.2. Bộ dữ liệu

Trình bày chi tiết:

- RESIDE ITS / SOTS-ITS.
- RESIDE OTS / SOTS-OTS.
- I-HAZE.
- O-HAZE.

Tạo bảng số lượng ảnh Train, Validation và Test dựa trên tài liệu nguồn.

Phân biệt dữ liệu sương nhân tạo và sương thực.

#### 5.3. Cấu hình huấn luyện

- AdamW.
- Gradient Accumulation.
- Gradient Clipping.
- Exponential Moving Average.
- Learning Rate Warmup.
- Cosine Decay.
- Early Stopping.
- Data Augmentation.
- Checkpoint Selection.
- Random Seed.

Không tự tạo các thông số như learning rate, số epoch, crop size hoặc batch size nếu không có căn cứ.

#### 5.4. Các chỉ số đánh giá

Trình bày định nghĩa, công thức và ý nghĩa của:

- PSNR.
- SSIM.
- FPS.
- Parameters.
- FLOPs và GFLOPs.
- Quality-Speed Score (QSS).

Giải thích QSS là chỉ số bổ trợ được sử dụng trong nghiên cứu, không phải metric benchmark tiêu chuẩn thay thế các chỉ số chất lượng gốc.

#### 5.5. Kết quả trên dữ liệu sương nhân tạo

- So sánh trên SOTS-ITS.
- So sánh trên SOTS-OTS.
- Phân tích PSNR, SSIM, FPS và QSS.
- Làm rõ sự đánh đổi giữa chất lượng và tốc độ.

#### 5.6. Kết quả trên dữ liệu sương thực

- So sánh trên I-HAZE.
- So sánh trên O-HAZE.
- Phân tích chất lượng khôi phục và tốc độ.
- Thảo luận giới hạn do số lượng ảnh kiểm thử nhỏ.

#### 5.7. Đánh giá độ phức tạp tính toán

- Parameters.
- GFLOPs.
- Chi phí mô hình ước lượng độ sâu của UDPNet.
- So sánh trực tiếp với WDMamba.

#### 5.8. Phân tích Quality–Speed Trade-off

- So sánh mối quan hệ giữa PSNR và FPS.
- Tạo biểu đồ scatter plot.
- So sánh QSS giữa các mô hình.
- Phân tích vị trí của LightWaveDehaze so với các phương pháp khác.

#### 5.9. Kết quả trực quan

Nếu có ảnh đầu vào, Ground Truth và ảnh đầu ra thực tế trong dự án, hãy sử dụng để tạo hình so sánh.

Nếu chưa có đủ dữ liệu hình ảnh thực nghiệm, ghi rõ nội dung cần bổ sung. Không tự tạo ảnh kết quả hoặc giả lập đầu ra của các mô hình.

#### 5.10. Phân tích quá trình huấn luyện

- Training và Validation PSNR.
- Training và Validation SSIM.
- MSE Loss.
- Khả năng hội tụ.
- Thảo luận về checkpoint selection và early stopping.

Không suy diễn epoch dừng huấn luyện chính xác khi chưa có log xác nhận.

### Chương 6. Đánh giá thành phần và thảo luận (Ablation Study and Discussion)

Trình bày đầy đủ 8 nhóm thực nghiệm Ablation Study.

Mỗi nhóm phải có:

- Mục tiêu thực nghiệm.
- Giả thuyết cần kiểm chứng.
- Các cấu hình được so sánh.
- Bảng số liệu.
- Phân tích kết quả.
- Kết luận và lý do lựa chọn cấu hình cuối cùng.

#### 6.1. Đánh giá các giai đoạn xử lý

- LFRN + IWT.
- LFRN + DEN.
- LFRN + DEN + Adapters.

#### 6.2. So sánh RGB và miền tần số thấp

- Direct RGB.
- Haar LL.
- Phân tích chất lượng và tốc độ.
- Lưu ý thí nghiệm đồng thời thay đổi biểu diễn và độ phân giải đầu vào.

#### 6.3. So sánh Mamba và Self-Attention

- Mamba.
- Global Spatial Multi-Head Self-Attention.
- Phân tích sự đánh đổi giữa PSNR và FPS.

#### 6.4. Đánh giá độ sâu LFRN

So sánh các cấu hình:

- [1, 1, 1, 2].
- [1, 2, 2, 4].
- [2, 3, 3, 6].

#### 6.5. Đánh giá độ sâu DEN

So sánh:

- 1 U-Block/group.
- 2 U-Blocks/group.
- 4 U-Blocks/group.

Phân tích Parameters, GFLOPs, PSNR, SSIM, FPS và QSS.

#### 6.6. Đánh giá hiệu quả của Adapters

So sánh bốn cấu hình:

- Không sử dụng Adapter.
- Chỉ sử dụng FeatureAdapter.
- Chỉ sử dụng DetailAdapter.
- Sử dụng đồng thời FeatureAdapter và DetailAdapter.

Nhấn mạnh đây là nhóm thực nghiệm trực tiếp đánh giá đóng góp được đề xuất.

#### 6.7. Đánh giá Fourier Branch

- Spatial Only.
- Spatial + Fourier.

#### 6.8. Đánh giá hàm Loss

- MSE.
- MSE + L1.
- MSE + Edge.
- MSE + L1 + Edge.

#### 6.9. Tổng hợp và thảo luận kết quả cải tiến

Phân tích tổng thể:

- Thành phần nào đóng góp nhiều nhất vào chất lượng khôi phục.
- Thành phần nào giúp tăng tốc độ.
- Chi phí bổ sung của Adapters.
- Lý do lựa chọn kiến trúc cuối cùng.
- Mức độ cải thiện so với WDMamba.
- Các trường hợp đánh đổi giữa chất lượng và tốc độ.
- Giới hạn của các kết luận thực nghiệm.

### Chương 7. Kết luận và hướng phát triển (Conclusion and Future Work)

#### 7.1. Những công việc đã triển khai

Tổng hợp các công việc đã thực hiện:

- Khảo sát các nghiên cứu liên quan.
- Nghiên cứu mô hình WDMamba.
- Phát triển LightWaveDehaze.
- Tinh gọn Detail Enhancement Network.
- Tích hợp FeatureAdapter và DetailAdapter.
- Điều chỉnh hàm loss.
- Huấn luyện và đánh giá trên 4 bộ dữ liệu.
- So sánh với 6 phương pháp khác.
- Thực hiện 8 nhóm Ablation Study.
- Đánh giá sự cân bằng giữa chất lượng và hiệu năng.

#### 7.2. Đánh giá mức độ hoàn thành mục tiêu

Tạo bảng đối chiếu giữa:

- Mục tiêu ban đầu.
- Phương pháp giải quyết.
- Kết quả đạt được.
- Minh chứng thực nghiệm.
- Mức độ hoàn thành.

Phân loại mức độ hoàn thành thành:

- Đã đạt.
- Đạt một phần.
- Chưa kiểm chứng.
- Chưa triển khai.

#### 7.3. Các kết quả nổi bật

Làm rõ các kết quả được báo cáo:

- Mô hình có 7.458 triệu tham số.
- Chi phí tính toán 28.57 GFLOPs.
- Giảm 33.74% số lượng tham số so với WDMamba.
- Giảm 26.44% GFLOPs.
- Tăng FPS từ 6.77% đến 33.63% tùy bộ dữ liệu.
- Cải thiện SSIM trên cả 4 tập dữ liệu.
- PSNR trên dữ liệu sương nhân tạo giảm từ 0.583 đến 0.800 dB.
- PSNR trên hai tập kiểm thử sương thực tăng từ 0.610 đến 4.523 dB.
- Hai residual adapters giúp tăng PSNR thêm 0.415 dB trên SOTS-ITS so với cấu hình compact không sử dụng adapters.

Kiểm tra lại các giá trị với bảng số liệu gốc trước khi đưa vào báo cáo.

#### 7.4. Hạn chế của nghiên cứu

- Khoảng cách chất lượng với các mô hình có PSNR cao trên dữ liệu sương nhân tạo.
- Số lượng ảnh kiểm thử sương thực còn nhỏ.
- Chưa đánh giá độ biến thiên qua nhiều random seed.
- Chưa có thực nghiệm trên thiết bị Edge thực tế.
- Chưa đánh giá Temporal Consistency và Flickering khi xử lý video.
- Chưa đánh giá ảnh hưởng tới Object Detection và Object Tracking.
- Các giới hạn về khả năng tái lập thực nghiệm.

#### 7.5. Hướng phát triển

- Knowledge Distillation.
- Model Pruning.
- Quantization.
- Tối ưu Inference Backend.
- Nghiên cứu ONNX và TensorRT nếu các toán tử được hỗ trợ.
- Triển khai trên thiết bị Edge.
- Real-time Video Dehazing.
- Đánh giá độ ổn định giữa các frame.
- Mở rộng dữ liệu sương thực.
- Đánh giá các tác vụ downstream.

Các nội dung trên phải được trình bày là hướng phát triển, không phải kết quả đã hoàn thành.

### Tài liệu tham khảo (References)

Tạo và cập nhật file BibTeX dựa trên các tài liệu tham khảo trong bài báo nguồn.

Sử dụng citation phù hợp trong từng chương, đặc biệt khi trình bày:

- DCP.
- CAP.
- GridDehazeNet.
- MB-TaylorFormer V2.
- UDPNet.
- WDMamba.
- Mamba.
- RESIDE.
- I-HAZE.
- O-HAZE.
- SSIM.
- AdamW.

Không tạo tài liệu tham khảo, DOI hoặc thông tin tác giả không có căn cứ.

### Phụ lục (Appendix)

- Các thông số huấn luyện chi tiết.
- Các bảng thực nghiệm đầy đủ.
- Biểu đồ quá trình huấn luyện.
- Các cấu hình Ablation Study.
- Thông tin hỗ trợ khả năng tái lập nghiên cứu.

## 5. Yêu cầu về hình ảnh, bảng biểu và công thức

- Trích xuất các hình ảnh cần thiết từ hai file PDF với chất lượng tốt.
- Lưu hình ảnh vào thư mục figures hoặc thư mục tương ứng trong dự án hiện tại.
- Ưu tiên sử dụng hình gốc từ tài liệu nguồn.
- Vẽ lại sơ đồ kiến trúc bằng TikZ khi cần thiết.
- Sử dụng màu sắc hoặc chú thích để phân biệt thành phần kế thừa và thành phần cải tiến.
- Tạo biểu đồ bằng PGFPlots, TikZ hoặc Python/Matplotlib dựa trên số liệu thực tế.
- Tạo biểu đồ so sánh Parameters, GFLOPs, FPS, PSNR, QSS và kết quả Ablation Study.
- Không tạo số liệu hoặc biểu đồ không có căn cứ.
- Sử dụng booktabs, tabularx hoặc longtable để trình bày bảng biểu chuyên nghiệp.
- Các hình ảnh, bảng biểu và công thức quan trọng phải có caption, label và cross-reference.
- Sử dụng các môi trường toán học LaTeX phù hợp như equation, align và amsmath.
- Đảm bảo không có hình ảnh hoặc bảng biểu vượt quá lề trang.
- Không chỉ đưa hình ảnh và bảng biểu vào báo cáo mà phải có nội dung giải thích, phân tích trước hoặc sau chúng.

## 6. Yêu cầu về tính chính xác và trung thực khoa học

Đây là yêu cầu bắt buộc.

- Không tự tạo số liệu thực nghiệm.
- Không tự tạo các kết quả triển khai chưa được thực hiện.
- Không sao chép nguyên văn toàn bộ nội dung từ bài báo hoặc slide.
- Tổng hợp và diễn giải lại theo văn phong học thuật.
- Phân biệt rõ kiến trúc kế thừa, đóng góp mới và những lựa chọn được kiểm chứng qua thực nghiệm.
- Không tuyên bố LightWaveDehaze vượt trội mọi mô hình về chất lượng khôi phục.
- Không tuyên bố đã triển khai thành công trên Edge Camera khi kết quả hiện tại mới được đánh giá trên GPU NVIDIA A100.
- Không đánh đồng FPS suy luận của mô hình với FPS end-to-end của hệ thống camera.
- Không khẳng định đã cải thiện Object Detection hoặc Object Tracking khi chưa có thực nghiệm.
- Không khẳng định kết quả trên 5 ảnh kiểm thử sương thực đại diện cho toàn bộ môi trường thực tế.
- Không xem FLOPs của DCP và CAP là bằng 0 nếu chi phí tính toán chưa được đo.
- Không xem QSS là một benchmark metric được cộng đồng nghiên cứu công nhận rộng rãi.
- Không coi kết quả tốt nhất trong Ablation Study là tối ưu toàn cục.

Đặc biệt, cần kiểm tra sự khác biệt giữa số liệu FPS và QSS tại slide 29 của LIGHTWAVEDEHAZE.pdf với các bảng thực nghiệm ở slide 16–19 và bài báo.

Nếu chưa xác định được nguyên nhân khác biệt, ưu tiên sử dụng nhất quán số liệu trong bài báo main (1).pdf cho báo cáo chính, đồng thời ghi chú những điểm cần xác minh. Không tự ý trộn số liệu giữa các điều kiện đo khác nhau.

Nếu thiếu thông tin quan trọng, hãy đánh dấu bằng comment `% TODO: ...` trong mã nguồn LaTeX và tổng hợp lại ở cuối quá trình thực hiện.

## 7. Yêu cầu về chất lượng nội dung

Báo cáo phải có chiều sâu kỹ thuật, không chỉ là bản chuyển đổi nội dung từ slide sang LaTeX.

- Mỗi chương cần có phần giới thiệu và kết luận ngắn phù hợp.
- Các mục phải có sự liên kết về mặt lập luận.
- Các phương pháp cần được giải thích về nguyên lý, ưu điểm và hạn chế.
- Các quyết định thiết kế cần được liên hệ với mục tiêu nghiên cứu.
- Các kết quả thực nghiệm phải được phân tích thay vì chỉ liệt kê số liệu.
- Ưu tiên làm rõ tại sao thực hiện cải tiến, cải tiến như thế nào và cải tiến đem lại hiệu quả gì.
- Hạn chế trùng lặp nội dung giữa các chương.
- Cân đối độ dài, ưu tiên dung lượng cho Chương 4, Chương 5 và Chương 6.
- Không kéo dài báo cáo bằng các nội dung chung chung không phục vụ bài toán nghiên cứu.

## 8. Yêu cầu kỹ thuật LaTeX

- Tôn trọng cấu trúc và document class hiện có.
- Đảm bảo hỗ trợ tiếng Việt và Unicode.
- Ưu tiên sử dụng XeLaTeX nếu phù hợp với template.
- Tách nội dung các chương thành những file riêng nếu cấu trúc dự án cho phép.
- Quản lý tài liệu tham khảo bằng BibTeX hoặc Biber theo cấu hình hiện có.
- Sử dụng đường dẫn tương đối cho hình ảnh và các file được include.
- Đảm bảo mục lục, danh mục bảng biểu, hình ảnh và tham chiếu được cập nhật chính xác.
- Kiểm tra citation, label, reference và các lỗi định dạng.
- Không thay thế toàn bộ template hiện tại bằng một template mới nếu không cần thiết.

Nếu thư mục hiện tại chưa có cấu trúc rõ ràng, có thể tổ chức theo cấu trúc tham khảo:

```
.
├── main.tex
├── chapters/
│   ├── chapter01_introduction.tex
│   ├── chapter02_related_work.tex
│   ├── chapter03_motivation.tex
│   ├── chapter04_proposed_method.tex
│   ├── chapter05_experiments.tex
│   ├── chapter06_ablation_study.tex
│   └── chapter07_conclusion.tex
├── figures/
│   ├── architecture/
│   ├── experiments/
│   └── training/
├── tables/
├── scripts/
├── appendix/
└── references.bib
```

Đây chỉ là cấu trúc tham khảo, không bắt buộc thay đổi cấu trúc hiện tại nếu dự án đã được tổ chức hợp lý.

## 9. Quy trình thực hiện

Hãy thực hiện tuần tự các công việc sau:

1. Kiểm tra thư mục làm việc hiện tại và các file LaTeX.
2. Đọc và phân tích toàn bộ hai file PDF nguồn.
3. Đối chiếu nội dung, công thức, hình ảnh và số liệu.
4. Xác định cấu trúc báo cáo phù hợp.
5. Trích xuất và tổ chức hình ảnh.
6. Xây dựng các bảng biểu và biểu đồ thực nghiệm.
7. Viết đầy đủ nội dung từng chương.
8. Cập nhật tài liệu tham khảo.
9. Trực tiếp chỉnh sửa hoặc tạo các file LaTeX cần thiết.
10. Biên dịch toàn bộ báo cáo bằng công cụ phù hợp, chẳng hạn latexmk kết hợp XeLaTeX nếu dự án sử dụng XeLaTeX.
11. Kiểm tra và khắc phục lỗi biên dịch, lỗi tham chiếu, lỗi citation, lỗi bảng biểu và hình ảnh.
12. Kiểm tra file PDF đầu ra để đảm bảo chất lượng nội dung và định dạng.

Không dừng lại ở bước lập kế hoạch. Hãy thực hiện toàn bộ các bước có thể thực hiện trong môi trường hiện tại.

## 10. Kết quả đầu ra

Sau khi hoàn thành, cần cung cấp:

- Bộ mã nguồn LaTeX hoàn chỉnh trong thư mục hiện tại.
- Các chương được viết đầy đủ nội dung.
- Các hình ảnh và sơ đồ kiến trúc.
- Các bảng biểu và biểu đồ thực nghiệm.
- File tài liệu tham khảo.
- File PDF đã được biên dịch thành công nếu môi trường hỗ trợ.
- Danh sách các file đã tạo hoặc chỉnh sửa.
- Tóm tắt những nội dung đã hoàn thành.
- Danh sách các thông tin còn thiếu hoặc cần xác minh.
- Các lỗi hoặc giới hạn chưa thể xử lý, nếu có.

Mục tiêu cuối cùng là tạo ra một báo cáo nghiên cứu cuối kỳ hoàn chỉnh, có tính học thuật, logic và đủ chiều sâu kỹ thuật để trình bày trước hội đồng đánh giá.

Hãy bắt đầu bằng việc kiểm tra thư mục hiện tại, đọc hai file PDF nguồn và trực tiếp triển khai báo cáo.

## 11. Kế hoạch điều chỉnh báo cáo hiện tại theo `Template.pdf`

### 11.1. Căn cứ đối chiếu và hiện trạng

Đã đọc toàn bộ `Template.pdf` gồm 30 trang PDF và đối chiếu với `bao_cao_nhom20.tex`, `chapters/`, `appendix/reproducibility.tex`, các bảng benchmark và script sinh bảng. Báo cáo hiện tại có 51 trang PDF; đây là mốc hiện trạng, không phải số trang phải giữ sau khi điều chỉnh.

**Đặc điểm của mẫu** (số trang dưới đây là vị trí trang trong tệp PDF, tính cả bìa):

| Vị trí trong mẫu | Đặc điểm cần áp dụng |
|---|---|
| Trang 1 | Bìa có khung đôi; tên đại học và trường in hoa, đậm; logo ở giữa; lần lượt là tên báo cáo, bộ môn, chủ đề, lớp, thành viên; địa điểm và năm ở cuối bìa. |
| Trang 2–3 | Mục lục đến cấp ba, tiếp theo là “Danh sách bảng”, rồi “Danh mục hình ảnh”; không bắt buộc mỗi danh mục phải mở một trang riêng. |
| Trang 4–28 | Năm phần: Giới thiệu; Cơ sở lý thuyết; Phương pháp; Kết quả và phân tích; Kết luận và đề xuất hướng phát triển. Các phần chính bắt đầu ở trang mới. |
| Trang 15–16 và 25 | Bảng có đường kẻ dọc/ngang, hàng tiêu đề rõ ràng, chú thích phía trên; bảng nhiều trang lặp lại hàng tiêu đề. |
| Các trang có hình | Hình căn giữa, giữ đúng tỷ lệ; chú thích “Hình n: …” ở dưới; số hình liên tục. |
| Trang 29 | “6 Danh mục tài liệu tham khảo”, các tài liệu mang nhãn số dạng `[1]`, `[2]`, … |
| Trang 30 | “7 Phân công công việc”, gồm mã sinh viên, tên, công việc, phần trăm đóng góp; bảng mẫu có màu xanh nhạt. |
| Toàn bộ phần sau bìa | Chữ serif kiểu Computer Modern, thân bài khoảng 12 pt, giãn dòng đơn; tiêu đề đậm dạng `1`, `1.1`, `1.1.1`; không có đầu trang; số trang Ả Rập ở giữa chân trang, bắt đầu bằng 1 tại mục lục. |

Mẫu nhúng các phông VNR12/VNBX12 của bộ phông tiếng Việt dựa trên Computer Modern. Latin Modern Roman đang dùng là lựa chọn OpenType tương ứng về phong cách cho XeLaTeX; cần đối chiếu thị giác, không coi hai bộ phông là giống hệt nhau. Lề và khoảng cách phải được kiểm tra trên trang PDF A4 thực tế, không suy ra từ ảnh minh họa được phóng/cắt riêng.

**Những phần đã có trong dự án:**

- Bìa khung đôi, logo UET, thông tin Nhóm 20 và dòng lớp `INT3507 1` đã được cập nhật ở các lượt trước.
- Đã dùng `article` 12 pt, XeLaTeX, Latin Modern Roman, giãn dòng đơn, thụt đầu dòng `1.5em`, khoảng cách đoạn `0pt`, kiểu trang `plain`.
- Lề phần nội dung hiện là trái/phải 2,5 cm, trên/dưới 3 cm; bìa có cấu hình lề riêng.
- Tiêu đề đã đánh số ba cấp, hình/bảng đánh số liên tục; mục lục → danh sách bảng → danh mục hình ảnh đã được bố trí đầu báo cáo.
- Vẫn còn 7 phần nội dung chính; tài liệu tham khảo chưa có số phần; chưa có phần phân công công việc.
- Các bảng hiện dùng `booktabs`, gồm bảng viết trực tiếp, macro `\ablationtable`, bốn tệp benchmark và các bảng trong phụ lục.
- `KET_QUA_THUC_HIEN.md` và `data/verification.json` vẫn ghi 55 trang của bản cũ; cần cập nhật theo bản được kiểm tra sau khi triển khai.

### 11.2. Phạm vi và thông tin đã chốt

Mục tiêu là áp dụng cấu trúc và hình thức của mẫu cho nghiên cứu LightWaveDehaze, với đầy đủ nội dung kỹ thuật và bằng chứng của báo cáo hiện có.

Thông tin hành chính dùng khi triển khai:

| Trường thông tin | Nội dung |
|---|---|
| Đại học | ĐẠI HỌC QUỐC GIA HÀ NỘI |
| Trường | TRƯỜNG ĐẠI HỌC CÔNG NGHỆ |
| Nhóm / lớp | Nhóm 20 / INT3507 1 |
| Giảng viên | GS.TS Lê Sỹ Vinh; TS Nghiêm Nguyễn Việt Dũng |
| Thành viên | Lương Duy Quân — 23020140; Nguyễn Khánh Việt — 23020171; Lê Minh Sơn — 23020144 |
| Đề tài | Nghiên cứu và phát triển mô hình khử sương ảnh đơn hiệu suất cao hướng tới ứng dụng trên hệ thống Edge Camera |
| Địa điểm / năm | Hà Nội / 2026, theo thông tin hiện tại của báo cáo |
| Phân công và tỷ lệ | Chờ người dùng cung cấp; chưa gán nhiệm vụ hoặc phần trăm cho từng người. |

### 11.3. Cấu trúc đích và ánh xạ 7 chương hiện tại

Thứ tự tổng thể dự kiến:

1. Trang bìa, không hiển thị số trang.
2. Mục lục → Danh sách bảng → Danh mục hình ảnh, tiếp nối tự nhiên như mẫu.
3. Tóm tắt đề tài và từ khóa; danh mục từ viết tắt, là các phần không đánh số được giữ theo xác nhận của người dùng.
4. Năm phần nội dung chính mang số 1–5.
5. **6 Danh mục tài liệu tham khảo**.
6. **7 Phân công công việc**.
7. Phụ lục A–C hiện có, đặt sau phần phân công.

Đánh số trang Ả Rập liên tục từ mục lục qua toàn bộ phần nội dung và phụ lục. Số trang mở đầu phần Giới thiệu được tính tự động theo độ dài phần đầu; không cố định thành trang 3 như mẫu.

| Nội dung hiện tại | Vị trí mới | Cách chuyển |
|---|---|---|
| Chương 1: Tổng quan và phát biểu bài toán | **1 Giới thiệu** | Giữ bối cảnh, bài toán, thách thức, mục tiêu, phạm vi và đóng góp; điều chỉnh tên phần, lời dẫn và kết luận. |
| Chương 2: Các nghiên cứu liên quan | **2 Cơ sở lý thuyết** | Giữ khảo sát physical prior, CNN, Transformer, depth-guided và Wavelet–SSM; sắp xếp từ kiến thức nền đến so sánh hướng tiếp cận. |
| Chương 3, mục 3.2–3.3: Haar, LL swap và WDMamba | **2 Cơ sở lý thuyết** | Tích hợp phân rã Haar, thí nghiệm kế thừa và mô hình tham chiếu vào phần nền tảng; gộp các đoạn giải thích trùng với chương 2. |
| Chương 3, mục 3.1, 3.4–3.5: trade-off, hạn chế, định hướng | Đầu **3 Phương pháp** | Dùng làm động lực thiết kế và xác định khoảng trống trước khi trình bày LightWaveDehaze. |
| Chương 4: Phương pháp đề xuất | **3 Phương pháp** | Giữ pipeline, LFRN, DEN compact, hai adapters, loss và bảng kế thừa/cải tiến. |
| Chương 5: Triển khai thực nghiệm và kết quả | **4 Kết quả và phân tích** | Sắp xếp môi trường, dữ liệu, huấn luyện, metrics, benchmark, độ phức tạp, trade-off, định tính và hội tụ. |
| Chương 6: Đánh giá thành phần và thảo luận | **4.9 Đánh giá thành phần** và **4.10 Thảo luận tổng hợp** | Giữ đủ tám nhóm ablation, các bảng, biểu đồ, phân tích và giới hạn kết luận. |
| Chương 7: Kết luận và hướng phát triển | **5 Kết luận và đề xuất hướng phát triển** | Giữ đối chiếu mục tiêu, công việc đã triển khai, kết quả, hạn chế và hướng tiếp theo. |
| Tài liệu tham khảo hiện có | **6 Danh mục tài liệu tham khảo** | Đánh số phần tự động, giữ BibTeX và citation số. |
| Chưa có | **7 Phân công công việc** | Thêm bảng LaTeX có thể chỉnh sửa; công việc và tỷ lệ chờ xác nhận. |
| Phụ lục A–C | Phụ lục A–C sau phần 7 | Giữ cấu hình/tái lập, đường cong và đối chiếu nguồn; cập nhật tham chiếu đến các mục mới. |

**Đề cương triển khai chi tiết:**

- **1 Giới thiệu:** 1.1 Bối cảnh và đặt vấn đề; 1.2 Bài toán khử sương ảnh đơn; 1.3 Thách thức; 1.4 Mục tiêu; 1.5 Phạm vi; 1.6 Đóng góp.
- **2 Cơ sở lý thuyết:** 2.1 Phương pháp dựa trên tiên nghiệm vật lý; 2.2 CNN; 2.3 Transformer; 2.4 Thông tin độ sâu; 2.5 Haar Wavelet và các dải tần; 2.6 State Space Model và Mamba; 2.7 WDMamba và cơ sở kế thừa, gồm thí nghiệm LL swap; 2.8 So sánh các hướng tiếp cận.
- **3 Phương pháp:** 3.1 Động lực và định hướng thiết kế; 3.2 Kiến trúc tổng thể; 3.3 LFRN; 3.4 DEN compact; 3.5 FeatureAdapter; 3.6 DetailAdapter; 3.7 Hàm mất mát; 3.8 Tổng hợp kế thừa và cải tiến.
- **4 Kết quả và phân tích:** 4.1 Thiết lập thực nghiệm; 4.2 Chỉ số đánh giá; 4.3 Kết quả sương nhân tạo; 4.4 Kết quả sương thực; 4.5 Độ phức tạp; 4.6 Chất lượng–tốc độ và QSS; 4.7 Kết quả trực quan; 4.8 Quá trình huấn luyện; 4.9 Đánh giá thành phần; 4.10 Thảo luận tổng hợp.
  - 4.1.1 Môi trường; 4.1.2 Bộ dữ liệu; 4.1.3 Cấu hình huấn luyện.
  - 4.9.1 Giai đoạn xử lý; 4.9.2 RGB/LL; 4.9.3 Mamba/MHSA; 4.9.4 Độ sâu LFRN; 4.9.5 Độ sâu DEN; 4.9.6 Adapters; 4.9.7 Fourier; 4.9.8 Loss.
- **5 Kết luận và đề xuất hướng phát triển:** 5.1 Tổng kết công việc và mức độ hoàn thành; 5.2 Kết quả nổi bật; 5.3 Hạn chế; 5.4 Hướng phát triển.
- **6 Danh mục tài liệu tham khảo** và **7 Phân công công việc** theo thứ tự mẫu.

Chỉ dùng ba cấp đánh số. Khi gộp nội dung, các nhánh sâu hơn dùng đoạn văn có nhãn in đậm hoặc `\paragraph*`, tránh phát sinh mục cấp bốn trong mục lục.

### 11.4. Các bước triển khai và tệp tác động

> Các ô kiểm bên dưới lưu trạng thái tại thời điểm lập kế hoạch. Lượt triển khai theo yêu cầu tiếp theo đã hoàn thành; kết quả nghiệm thu và trạng thái hiện tại được ghi tại mục 11.6.

#### Bước 1 — Chốt mốc đối chiếu

- [x] Đọc mẫu và khảo sát cấu trúc LaTeX hiện tại.
- [x] Xác nhận 5 phần chính, giữ phần bổ sung, bảng kẻ ô và phần phân công.
- [x] Xác nhận lớp `INT3507 1`; ghi nhận phân công chưa chốt.
- [ ] Khi bắt đầu triển khai, lưu danh sách các tệp đang có thay đổi và mốc PDF để so sánh nội dung trước/sau.
- [ ] Lập danh sách nhãn `ch:`, `sec:`, `eq:`, `fig:`, `tab:` và vị trí mới trước khi di chuyển nội dung.

#### Bước 2 — Tổ chức nội dung thành 5 phần

- [ ] Tổ chức các tệp nội dung đích: `chapters/chapter01_introduction.tex`, `chapters/chapter02_theoretical_background.tex`, `chapters/chapter03_method.tex`, `chapters/chapter04_results_analysis.tex`, `chapters/chapter05_conclusion.tex`.
- [ ] Chuyển nội dung theo bảng ánh xạ ở mục 11.3; soát đủ công thức, hình, bảng và các đoạn giải thích đi kèm.
- [ ] Tích hợp động lực thiết kế vào phần 3; gom kiến thức Haar/SSM/WDMamba vào phần 2 để tránh giải thích lặp.
- [ ] Tích hợp tám nhóm ablation vào phần 4; các kết luận từng nhóm vẫn gắn với bảng tương ứng.
- [ ] Chỉnh lời dẫn, kết luận và các câu “Chương …”, “mục tiếp theo …” theo cấu trúc mới.
- [ ] Cập nhật các lệnh `\input` trong `bao_cao_nhom20.tex`. Hoàn tất đối chiếu nội dung trước khi dọn các tệp chương cũ đã được thay thế.

#### Bước 3 — Hoàn thiện bìa và định dạng chung

- [ ] Đối chiếu bìa hiện tại với trang 1 của mẫu ở cùng kích thước A4; tinh chỉnh khoảng cách tên trường–logo–báo cáo–bộ môn–chủ đề–lớp–thành viên.
- [ ] Bố trí đầy đủ hai giảng viên và ba thành viên; tên đề tài dài được xuống dòng có chủ ý, toàn bộ bìa nằm trong một trang.
- [ ] Giữ tên học phần theo thông tin của báo cáo; thống nhất biến `\TenMonHoc` với dòng bộ môn đang được viết trực tiếp trên bìa để tránh hai nơi chứa thông tin lệch nhau.
- [ ] Kiểm tra cỡ chữ, độ đậm, lề, giãn dòng, thụt đoạn và khoảng cách tiêu đề dựa trên các trang văn bản của mẫu.
- [ ] Dùng số phần 1–5, không thêm tiền tố “Chương” trên tiêu đề; mở trang mới cho mỗi phần chính, phần 6, phần 7 và mỗi phụ lục.
- [ ] Giữ số trang giữa chân trang; bìa không có số trang, không có đường kẻ hoặc tên báo cáo ở đầu trang nội dung.

Tệp chính: `bao_cao_nhom20.tex`; tệp kiểm tra trực quan: `bao_cao_nhom20.pdf`.

#### Bước 4 — Điều chỉnh phần đầu, tài liệu tham khảo và phụ lục

- [ ] Cập nhật `chapters/frontmatter.tex`: mục lục ba cấp → danh sách bảng → danh mục hình ảnh, sau đó đến tóm tắt/từ khóa và từ viết tắt.
- [ ] Giữ mục lục và các danh mục tự động; không nhập số trang thủ công hoặc ép số trang bằng mẫu.
- [ ] Đặt lại tiêu đề mục 6 bằng cơ chế tiêu đề bibliography của `natbib`, chẳng hạn `\bibsection`, để chỉ có một tiêu đề và một mục trong mục lục.
- [ ] Giữ `references.bib`, citation số và dữ liệu thư mục hiện tại; kiểm tra ngắt dòng URL. Tránh lặp hai tiêu đề tài liệu tham khảo như trong mẫu.
- [ ] Đặt phần phân công trước `\appendix`; giữ A–C và cập nhật các câu dẫn trong `appendix/reproducibility.tex`.
- [ ] Bảng từ viết tắt tiếp tục dùng môi trường không chiếm số bảng (`longtable*` hiện có), dù chuyển sang kẻ ô.

#### Bước 5 — Chuyển toàn bộ bảng báo cáo sang kiểu kẻ ô

- [ ] Quy định thống nhất đường viền ngoài, đường kẻ cột/hàng, tiêu đề đậm, chú thích phía trên và khoảng đệm ô dễ đọc như mẫu.
- [ ] Dùng các cột `p`, `X` hoặc cột căn số phù hợp; điều chỉnh bề rộng và `\arraystretch` trước khi giảm cỡ chữ. Giữ đơn vị, số chữ số thập phân và phần in đậm kết quả tốt nhất.
- [ ] Chuyển macro `\ablationtable` trong `bao_cao_nhom20.tex` sang bảng kẻ ô để áp dụng nhất quán cho các nhóm ablation.
- [ ] Chuyển bảng viết trực tiếp trong các phần nội dung và phụ lục; thay bộ đường kẻ `booktabs` bằng đường kẻ ô nhất quán, tránh trộn hai kiểu trong cùng bảng.
- [ ] Cập nhật bốn bảng `tables/lightwave/sots-its.tex`, `sots-ots.tex`, `i-haze.tex`, `o-haze.tex`.
- [ ] Cập nhật phần sinh bảng trong `scripts/prepare_assets.py` để lần tái tạo sau vẫn xuất kiểu kẻ ô; giữ nguyên dữ liệu và công thức tính QSS.
- [ ] Với `longtable`, lặp hàng tiêu đề và khép đường viền tại vị trí ngắt trang; tránh tách một hàng dữ liệu sang hai trang.
- [ ] Đối chiếu lại 28 hàng benchmark và 23 hàng cấu hình ablation sau khi chuyển định dạng.

#### Bước 6 — Thêm phần phân công công việc

- [ ] Tạo `chapters/work_distribution.tex`, được gọi sau bibliography và trước phụ lục.
- [ ] Thêm tiêu đề đánh số tự động **7 Phân công công việc**, đồng bộ với mục lục.
- [ ] Tạo bảng LaTeX với bốn cột **Mã SV | Họ và tên | Công việc | Tỷ lệ đóng góp**; dùng tiêu đề xanh và nền xanh nhạt gần mẫu, chữ đủ tương phản.
- [ ] Điền đúng họ tên/MSSV của ba thành viên theo mục 11.2.
- [ ] Trong bản nháp, ghi “Chờ xác nhận” ở nhiệm vụ và tỷ lệ; chỉ điền khi có thông tin do người dùng cung cấp. Nếu có tỷ lệ đóng góp, kiểm tra tổng bằng 100%.
- [ ] Bảng phân công được quản lý như một bảng của báo cáo, có caption/label và xuất hiện trong danh sách bảng; không chuyển thành ảnh chụp bảng.

**Thông tin còn chờ:** công việc cụ thể và tỷ lệ đóng góp của từng thành viên. Điểm này chỉ ảnh hưởng việc hoàn thiện nội dung phần 7.

#### Bước 7 — Soát hình, công thức, tham chiếu và phân trang

- [ ] Giữ hình/biểu đồ hiện có, căn giữa, đúng tỷ lệ, caption ở dưới; rà soát chữ nhỏ trong sơ đồ TikZ sau khi đổi bố cục.
- [ ] Giữ nguồn và nội dung giải thích của hình; dùng caption ngắn cho danh mục, caption đầy đủ dưới hình.
- [ ] Giữ đủ tám nhóm ablation, bốn tập dữ liệu, các công thức adapters và loss; hình và bảng đánh số liên tục qua phụ lục.
- [ ] Công thức tiếp tục đánh số theo phần để thuận tiện tham chiếu; mẫu không cung cấp cơ sở để bắt buộc một cách đánh số công thức khác.
- [ ] Giữ nhãn ổn định khi ý nghĩa không đổi. Nhãn đang trỏ đến một chương nhưng chuyển thành mục, như `ch:ablation`, cần chuyển sang nhãn mục phù hợp và cập nhật toàn bộ câu dẫn liên quan.
- [ ] Tìm các số chương/mục/hình/bảng được viết cứng, kể cả trong caption và phụ lục; phân biệt số của báo cáo với số bảng/công thức trong tài liệu nguồn.
- [ ] Kiểm tra ngắt trang, tránh tiêu đề đứng một mình cuối trang, bảng tràn lề, ảnh bị cắt hoặc caption tách khỏi hình.

#### Bước 8 — Biên dịch, nghiệm thu và cập nhật tài liệu

- [ ] Chạy từ thư mục dự án:

  ```bash
  latexmk -xelatex -interaction=nonstopmode -halt-on-error bao_cao_nhom20.tex
  ```

- [ ] Kiểm tra log: lỗi biên dịch, thiếu ký tự, citation/reference chưa giải quyết, nhãn hoặc PDF destination trùng, cảnh báo tràn hộp.
- [ ] Kiểm tra văn bản PDF: lớp, họ tên/MSSV, tiêu đề phần 1–7, phụ lục A–C, không có `??`; số trang, hình và bảng liên tục.
- [ ] Render và so sánh cùng tỷ lệ với mẫu: bìa, mục lục, trang văn bản, hình, bảng kẻ ô, bibliography và phân công; kiểm tra thêm bảng dài và trang chứa nhiều công thức.
- [ ] Đối chiếu số liệu với các CSV và mốc trước khi đổi cấu trúc; thay đổi bố cục không làm thay đổi kết quả thực nghiệm hoặc cách diễn giải giới hạn nguồn.
- [ ] Cập nhật `README.md`, `KET_QUA_THUC_HIEN.md` và `data/verification.json` theo số trang, số bảng/hình và kết quả kiểm tra thực tế; chỉ đánh dấu đạt cho các kiểm tra đã thực hiện.
- [ ] Bàn giao mã nguồn đã tổ chức lại và `bao_cao_nhom20.pdf`; ghi rõ tình trạng phần phân công nếu vẫn thiếu dữ liệu.

### 11.5. Tiêu chí hoàn thành

1. Bìa thể hiện đúng Nhóm 20, lớp `INT3507 1`, hai giảng viên, ba thành viên; hình thức khung/logo/khối chữ bám mẫu và vừa một trang.
2. Báo cáo có đúng **5 phần nội dung chính**, sau đó là phần **6 tài liệu tham khảo**, **7 phân công**, rồi phụ lục A–C; tóm tắt, từ khóa và từ viết tắt vẫn có mặt.
3. Nội dung kỹ thuật được chuyển đủ từ cấu trúc cũ; giữ bốn tập dữ liệu, 28 hàng benchmark, tám nhóm ablation với 23 hàng cấu hình và nguồn dẫn tương ứng.
4. Bảng trong báo cáo, kể cả phụ lục, từ viết tắt và bảng do script sinh, thống nhất kiểu kẻ ô; hình/bảng rõ ràng, nằm trong lề.
5. Mục lục, danh sách bảng, danh mục hình ảnh và tham chiếu được sinh tự động, không trùng tiêu đề hoặc sai cấp mục.
6. PDF biên dịch thành công, các lỗi kỹ thuật được xử lý và bố cục đã được kiểm tra trực quan. Tổng số trang do nội dung quyết định, không ép bằng 30 trang của mẫu.
7. Phần phân công có đúng ba thành viên. Nội dung nhiệm vụ/tỷ lệ được hoàn thiện sau khi người dùng cung cấp; trạng thái chờ phải được ghi rõ nếu chưa đủ thông tin.

### 11.6. Trạng thái sau triển khai — 27/11/2026

- [x] Lưu mốc PDF 51 trang, trạng thái các tệp đang sửa và nguồn chương trước điều chỉnh tại `/tmp/opencode/lightwave-before/`; đối chiếu nhãn trước/sau khi chuyển nội dung.
- [x] Tổ chức thành đúng 5 tệp nội dung đích ở mục 11.4; chuyển Haar/WDMamba về phần 2, động lực về phần 3, đủ tám nhóm ablation về mục 4.9 và thảo luận về 4.10. Dọn sáu tệp chương 2–7 cũ sau khi đối chiếu công thức, hình, citation và số liệu.
- [x] Đồng bộ học phần qua `\TenMonHoc`, xuống dòng chủ ý tên đề tài trên bìa, giữ lớp `INT3507 1`, hai giảng viên và ba thành viên. Giữ số trang liên tục, không đầu trang và mở trang mới cho phần chính/phụ lục.
- [x] Giữ mục lục ba cấp, danh sách bảng, danh mục hình, tóm tắt/từ khóa và từ viết tắt; đánh số bibliography tự động thành phần 6; giữ phụ lục A–C sau phần 7.
- [x] Chuyển các bảng nội dung, bảng từ viết tắt, phụ lục, macro ablation và bốn bảng benchmark sang kẻ ô; cập nhật hàm sinh bảng của `scripts/prepare_assets.py`. Bảng dài có tiêu đề lặp và đường khép mỗi hàng. Hai CSV số liệu không đổi.
- [x] Thêm `chapters/work_distribution.tex`: phần 7 và bảng nền xanh nhạt với đúng họ tên/MSSV, có caption/label và mục trong danh sách bảng. **Nhiệm vụ và tỷ lệ đóng góp đang chờ xác nhận**, được ghi rõ trong bản PDF và comment TODO.
- [x] Giữ đủ 24 khối `equation`/`align`, hình và citation nội dung. Đổi nhãn cấp phần cũ sang `sec:motivation`, `sec:ablation` và cập nhật câu dẫn; không có nhãn trùng hay tham chiếu chưa giải quyết.
- [x] Biên dịch bằng lệnh tại mục 11.4: **51 trang, 24 bảng, 13 hình, 15 tài liệu tham khảo**; log cuối không warning, `Overfull`, `Underfull`, thiếu ký tự hay lỗi citation/reference. Kiểm tra bbox văn bản không có tràn lề ngang; số trang 1–50 sau bìa, bảng 1–24 và hình 1–13 liên tục.
- [x] Đối chiếu lại **28 hàng benchmark và 23 hàng ablation** với bài báo, kiểm tra bảng LaTeX với CSV và tính lại QSS. Tệp nguồn hiện tại `/home/viet/Downloads/main.pdf` có SHA-256 trùng bản `main (1).pdf` đã ghi nhận; slide cũng khớp hash nguồn cũ.
- [x] Render toàn bộ PDF thành contact sheet và kiểm tra chi tiết bìa, mục lục/danh mục, trang văn bản, kiến trúc, bảng benchmark/ablation, bảng dài, bibliography và phân công. Cập nhật `README.md`, `KET_QUA_THUC_HIEN.md`, `data/verification.json` theo bản cuối.

**Bàn giao:** `bao_cao_nhom20.tex`, các tệp nội dung mới và `bao_cao_nhom20.pdf` đã biên dịch. Các giới hạn dữ liệu thực nghiệm nguồn tiếp tục được ghi ở Phụ lục C; thông tin hành chính còn thiếu duy nhất là nhiệm vụ và tỷ lệ đóng góp của từng thành viên.
- **Chờ bổ sung từ người dùng:** nhiệm vụ và tỷ lệ đóng góp của Lương Duy Quân, Nguyễn Khánh Việt, Lê Minh Sơn.
