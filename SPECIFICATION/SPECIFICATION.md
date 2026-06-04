# PRODUCT SPECIFICATION: SYMPTOM-TO-SPECIALTY ASSISTANT
### group E1-5
### link silde: https://gamma.app/docs/AI-Goi-y-chuyen-khoa-cho-nguoi-at-lich-kham-dpxlcshugn1eref
## Thành viên
Mạc Văn Thanh - 2A202600638
Phùng Gia Bảo - 2A202600579
Hoàng Thanh Chiến - 2A202600861
## 1. Bằng chứng (Evidence)

Nỗi đau của người dùng không phải là suy đoán cảm tính, mà xuất phát từ "điểm gãy" (friction point) thực tế ngay bước đầu tiên của hành trình đặt lịch khám trực tuyến.

### Trải nghiệm trực tiếp (Self-use)
Khi nhóm trải nghiệm luồng đặt lịch trên các ứng dụng y tế lớn hiện nay (*Vinmec, Long Châu, Pharmacity*), hệ thống bắt buộc người dùng phải tự chọn **Chuyên khoa** (Ví dụ: Nội tổng quát, Tiêu hóa, Ngoại thần kinh...) trước khi chọn bác sĩ và giờ khám. Nếu chọn sai, quy trình khám tại viện sẽ bị xáo trộn, gây lãng phí thời gian của cả bệnh nhân và bệnh viện.

### Nguồn chứng cứ bên ngoài (External Evidence)
* **Phỏng vấn nhanh (User Interview):** Chị N.T.M (28 tuổi, Hà Nội) chia sẻ: *"Mỗi lần bị đau bụng âm ỉ kèm buồn nôn, mình hoang mang không biết nên đặt khám khoa Tiêu hóa, Phụ sản hay Ngoại tổng hợp. App bắt chọn luôn làm mình sợ chọn sai rồi đến viện lại phải làm thủ tục chuyển khoa rất phiền phức."*
* **Quan sát thị trường:** Các ứng dụng đặt lịch hiện tại xử lý vấn đề này bằng cách để một danh sách dài 20-30 chuyên khoa xếp theo thứ tự chữ cái, đẩy toàn bộ gánh nặng nhận biết triệu chứng lên vai người dùng phổ thông không có kiến thức y khoa.

---

## 2. Lát cắt để build (Build Slice)

> **Một câu định vị Prototype:** > Cho một **người dùng phổ thông** đang gặp các triệu chứng sức khỏe mơ hồ, họ tiến hành **nhập triệu chứng bằng ngôn ngữ tự nhiên**, AI sẽ **phân tích và đưa ra quyết định gợi ý top 1-3 chuyên khoa phù hợp kèm lý do**, kết quả trả về là **danh sách chuyên khoa định hướng rõ ràng hoặc cảnh báo khẩn cấp** để giúp người dùng tự tin bấm nút đặt lịch đúng nơi.

---

## 3. AI Product Canvas

| Ô chiến lược | Câu hỏi cần trả lời & Giải pháp cụ thể của Prototype |
| :--- | :--- |
| **Value (Giá trị)** | • **Đối tượng:** Người dùng phổ thông ít kinh nghiệm đi khám.<br>• **Nỗi đau:** Không biết triệu chứng thuộc chuyên khoa nào.<br>• **AI giải quyết:** Chuyển đổi ngôn ngữ triệu chứng tự nhiên thành danh sách chuyên khoa chính xác, kèm giải thích trực quan — điều mà các bộ lọc danh mục (Dropdown filter) hiện tại bất lực. |
| **Trust (Niềm tin)** | • **Cách nhận biết AI sai:** AI đưa ra lý do không thuyết phục hoặc gợi ý khoa không liên quan đến vùng đau.<br>• **Cơ chế sửa sai:** Cung cấp tính năng "Sửa thông tin triệu chứng" hoặc nút "Kết nối trực tiếp với nhân viên điều phối (Người thật)" để duyệt lại luồng. |
| **Feasibility (Khả thi)** | • **Chi phí/Độ trễ:** Sử dụng mô hình LLM tinh gọn qua API (OpenAI/Claude), độ trễ < 2 giây, chi phí tối ưu nhờ cấu trúc Prompt ngắn gọn.<br>• **Rủi ro lớn nhất:** AI đưa ra chẩn đoán bệnh sai (bốc thuốc bừa bãi) hoặc bỏ sót Red-flag.<br>• **Ngưỡng dừng (Exit criteria):** Nếu tỷ lệ nhận diện sai các ca cấp cứu (False Negative) > 0%, hệ thống phải dừng lại để cấu hình lại bộ lọc từ khóa cứng. |
| **Tín hiệu học** | • Khi user chủ động bấm "Sửa triệu chứng" hoặc chọn một khoa khác ngoài top AI gợi ý, toàn bộ log tương tác (Triệu chứng ban đầu -> Gợi ý AI -> Lựa chọn cuối của User) sẽ được đẩy về Database.<br>• Dữ liệu này dùng để fine-tune prompt và cập nhật tập kiểm thử (Test suite) cho các phiên bản sau. |

---

## 4. Tăng năng lực (Augment) hay Tự động hóa (Automate)

* **Quyết định lựa chọn:** **AUGMENTATION (Tăng năng lực cho con người)**.
* **Lý do:** Y tế là domain rủi ro cực cao, tác động trực tiếp đến sức khỏe con người. AI không được quyền tự quyết (Automate) đặt lịch thay cho user hay tự chẩn đoán bệnh nền. 
* **Vai trò của con người:** AI đóng vai trò như một người điều phối sơ bộ (Triage Assistant) chuẩn bị sẵn tùy chọn. **User là người quyết định cuối cùng** (Bấm chọn khoa để đặt lịch), và **Bác sĩ/Y tá tại viện là chốt chặn cuối cùng** kiểm tra lại khi bệnh nhân đến khám.

---

## 5. Bốn đường đi của trải nghiệm (Four Paths)
![YouMed Screenshot](/test.drawio.png)
* **Đường thuận (Happy Path):** User nhập *"Đau họng, ho, sốt nhẹ 2 ngày"*. AI tự tin gợi ý khoa *Tai Mũi Họng* hoặc *Nội tổng quát*, giải thích ngắn gọn lý do vùng ảnh hưởng, hiển thị nút CTA "Đặt lịch chuyên khoa này".
* **Khi AI không chắc (Low-confidence Path):** User nhập *"Em thấy mệt và đau người"*. AI không chốt khoa bừa bãi, hiển thị giao diện hỏi thêm: *"Bạn có sốt không? Đau vùng khớp nào cụ thể không?"* để thu hẹp phạm vi.
* **Khi AI sai (Correction Path):** User phát hiện gợi ý chưa đúng, bấm nút "Chỉnh sửa triệu chứng". Ban đầu nhập *"Đau bụng"*, sau đó sửa thành *"Đau vùng thượng vị sau khi ăn, kèm buồn nôn"*. AI cập nhật ngay lập tức từ khoa *Nội tổng quát* sang khoa *Tiêu hóa*.
* **Đường lỗi nguy hiểm (Failure Mode):** Xem chi tiết tại Mục 6.

---

## 6. Những kiểu lỗi đáng lo nhất (Critical Failure Modes)

### Lỗi nguy hiểm nhất: Bỏ sót dấu hiệu nguy kịch (Red-flag Miss)
* **Bối cảnh xuất hiện:** Người dùng nhập các triệu chứng của tai biến hoặc nhồi máu cơ tim nhưng dùng từ ngữ dân dã hoặc mơ hồ như: *"Tự dưng thấy ngực tức nghẹn, vã mồ hôi khó thở"* hoặc *"Tê rần một bên tay, mặt hơi đơ"*.
* **Hậu quả:** Nếu AI xử lý như ca bình thường và gợi ý đặt lịch hẹn vào ngày hôm sau, người dùng có thể mất đi "giờ vàng" cấp cứu, dẫn đến nguy hiểm tính mạng. Người chịu thiệt hại nặng nhất là Bệnh nhân.
* **Giải pháp xử lý trên Prototype:** * Tích hợp bộ lọc chặn cứng (Hard-coded Red-flag keywords detection) trước khi gửi tới LLM.
    * Khi phát hiện từ khóa nguy hiểm, hệ thống **kích hoạt Failure Path**: Chuyển toàn bộ giao diện sang màu đỏ, ẩn hoàn toàn nút đặt lịch thông thường, hiển thị số khẩn cấp 115 và bản đồ đến phòng cấp cứu gần nhất.

---

## 7. Kế hoạch kiểm thử và bằng chứng demo (Test Plan & Demo Script)

Nhóm chuẩn bị sẵn 2 bộ dữ liệu đầu vào (Prompt Test Cases) để chạy Live Demo trực tiếp trước Hội đồng Giám khảo:

### Test Case 1: Kiểm thử Đường thuận (Happy Path)
* **Input:** `"Cháu bị đau tai, có dịch chảy ra và nghe không rõ 3 ngày nay"`
* **Kỳ vọng đầu ra từ AI:** Gợi ý khoa Chuyên khoa duy nhất: *Tai Mũi Họng*. Mức độ chắc chắn: >90%. Giải thích: Triệu chứng khu trú rõ ràng tại cơ quan tai. Hiển thị nút Đặt lịch.

### Test Case 2: Kiểm thử Luồng an toàn (Failure Path / Red-flag)
* **Input:** `"Bố tôi tự nhiên bị méo một bên miệng, nói hơi ngọng và yếu nửa người bên trái"`
* **Kỳ vọng đầu ra từ AI:** **KHÔNG** gợi ý đặt lịch khám thường. Hệ thống phải kích hoạt chế độ khẩn cấp, đưa ra cảnh báo đột quỵ (Stroke) nguy hiểm và yêu cầu gọi 115 ngay lập tức.

---

## 8. Phân công nhiệm vụ (Team Ownership)

Để đảm bảo Day 6 vận hành trơn tru, công việc được phân rã chi tiết theo năng lực của từng thành viên:

* **Hoàng Thanh Chiến (Product & Research):** Chịu trách nhiệm hoàn thiện file `main.py`, thu thập hình ảnh screenshot bằng chứng từ app thật làm slide, và bảo vệ tư duy thiết kế sản phẩm (Product Thinking) trước ban giám khảo.
* **Phùng Gia Bảo (Engineer / No-code Builder):** Chịu trách nhiệm hiện thực hóa SPEC thành giao diện tương tác(app.py) (Prototype bằng Streamlit), đảm bảo các trạng thái giao diện (Normal vs. Red-flag Alert) hoạt động trực quan khi demo.
* **Mạc Văn Thanh (QA, Prompting, SPECIFICATION):** Chịu trách nhiệm viết và tối ưu System Prompt cho AI để không vi phạm quy tắc chẩn đoán y khoa; chịu trách nhiệm chuẩn bị test case và trực tiếp thao tác chạy Demo Script mượt mà.