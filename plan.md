# Nhiệm vụ: Xây dựng báo cáo nghiên cứu cuối kỳ bằng LaTeX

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
