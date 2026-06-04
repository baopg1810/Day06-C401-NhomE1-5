

---

## 🌟 Danh sách thành viên
- Phùng Gia Bảo - 2A202600579
- Mạc Văn Thanh - 2A202600638
- Hoàng Thanh Chiến - 2A202600861

---

## 📂 Cấu trúc thư mục

```text
├── app.py                  # Giao diện chính Streamlit và quản lý luồng UI
├── main.py                 # Hàm gọi Gemini API (Sử dụng Google GenAI SDK)
├── prompts.py              # Định nghĩa Hệ thống prompt (System Instruction)
├── requirements.txt        # Các thư viện phụ thuộc của dự án
├── .env.example            # Tệp tin cấu hình biến môi trường mẫu
└── logs/                   # Thư mục chứa lịch sử phiên chat (dạng JSON)
```

---

## 🛠️ Hướng dẫn Cài đặt & Chạy ứng dụng

### Bước 1: Chuẩn bị mã nguồn
Mở terminal tại thư mục dự án của bạn (`Day06-AI Product Hackathon`).

### Bước 2: Tạo và kích hoạt môi trường ảo (Khuyến nghị)
Sử dụng môi trường ảo giúp tránh xung đột thư viện:

* **Trên Windows (Command Prompt / PowerShell):**
  ```bash
  python -m venv venv
  .\venv\Scripts\activate
  ```
* **Trên macOS / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### Bước 3: Cài đặt các thư viện phụ thuộc
Cài đặt Streamlit và Google GenAI SDK qua tệp `requirements.txt`:
```bash
pip install -r requirements.txt
```

### Bước 4: Thiết lập API Key
1. Copy tệp `.env.example` thành `.env`:
   ```bash
   cp .env.example .env
   ```
2. Mở tệp `.env` mới tạo và thay thế `YOUR_GEMINI_API_KEY` bằng mã khóa Gemini API thực tế của bạn:
   ```env
   GEMINI_API_KEY=AIzaSy...your_actual_key...
   ```

### Bước 5: Chạy ứng dụng
Khởi chạy máy chủ Streamlit local:
```bash
streamlit run app.py
```

Sau khi chạy lệnh, Streamlit sẽ khởi tạo một máy chủ cục bộ và tự động mở trình duyệt tại địa chỉ:
* **Local URL:** [http://localhost:8501](http://localhost:8501)


---

## 🧪 Kịch bản kiểm thử nhanh (Presets)
Thanh bên (sidebar) của ứng dụng có tích hợp sẵn 6 nút kịch bản để bạn dễ dàng nhấn và kiểm tra phản hồi của AI:
1. 🟢 **Happy — Rõ ràng:** Đau họng, ho, sốt nhẹ... (Gợi ý Tai Mũi Họng)
2. 🟡 **Low-conf — Mơ hồ:** Mệt mỏi chung chung... (Yêu cầu trả lời câu hỏi làm rõ)
3. 🔴 **Red Flag — Cấp cứu:** Đau thắt ngực dữ dội... (Cảnh báo đi cấp cứu)
4. 🔵 **Correction (2 bước):** Đau bụng ➡️ Đau bụng dữ dội kèm buồn nôn (Trải nghiệm tính năng cập nhật thông tin)
5. ⚫ **Out of Scope:** Yêu cầu viết code QuickSort (Từ chối khéo léo)

---

## ⚕️ Tuyên bố miễn trừ trách nhiệm (Disclaimer)
*Hệ thống MedGuide AI chỉ đóng vai trò định hướng chuyên khoa tham khảo dựa trên mô tả triệu chứng và tuyệt đối không thay thế cho các chẩn đoán, kê đơn hay tư vấn chuyên môn từ bác sĩ chuyên khoa hoặc các cơ sở y tế chính thống.*
