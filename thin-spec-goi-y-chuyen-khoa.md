# Thin SPEC — AI Gợi ý chuyên khoa

## 1. Track, product/app và user

**Track:** E · Healthcare  
**Product/app thật:** Vinmec / Long Châu / Pharmacity  
**Ý tưởng chọn:** AI gợi ý chuyên khoa dựa trên triệu chứng người dùng nhập vào.  
**Build slice:** Symptom-to-Specialty Assistant — trợ lý hỏi triệu chứng cơ bản, gợi ý chuyên khoa phù hợp, giải thích lý do và xử lý trường hợp nguy hiểm bằng cảnh báo đi cấp cứu / gặp bác sĩ ngay.

**User cụ thể:**  
Người dùng phổ thông, lần đầu hoặc ít kinh nghiệm đặt lịch khám, đang có triệu chứng nhưng không biết nên chọn chuyên khoa nào trong app đặt lịch y tế.

**Nhóm có phải user thật không? Nếu không, khác ở đâu?**  
Nhóm có thể đóng vai user thật ở mức self-use vì ai cũng từng gặp tình huống không biết đau bụng, đau đầu, ho, chóng mặt, đau ngực... nên chọn khoa nào. Tuy nhiên nhóm không đại diện đầy đủ cho người lớn tuổi, người có bệnh nền, phụ nữ mang thai hoặc bệnh nhân có triệu chứng nặng. Vì vậy prototype không được tự chẩn đoán bệnh, chỉ nên gợi ý hướng đi và yêu cầu bác sĩ xác nhận.

---

## 2. Evidence summary

| Evidence | Nguồn | User/pain nói lên điều gì? | SPEC phải đổi gì? |
|---|---|---|---|
| Khi vào app/website đặt lịch khám, user thường phải tự chọn chuyên khoa trước khi đặt lịch. | Self-use app/website y tế | Điểm gãy nằm ở bước chọn chuyên khoa, không phải ở bước thanh toán hay điền thông tin. | Build slice tập trung vào bước “chọn chuyên khoa” thay vì toàn bộ quy trình đặt lịch. |
| Với triệu chứng phổ biến như đau bụng, đau đầu, ho, chóng mặt, user có thể phân vân giữa nhiều khoa khác nhau. | Quan sát nhóm / phỏng vấn nhanh | User không chỉ cần danh sách chuyên khoa, mà cần hỗ trợ ra quyết định có giải thích. | AI phải đưa ra top 1–3 chuyên khoa kèm lý do và mức độ chắc chắn. |
| Một số triệu chứng có thể là dấu hiệu nguy hiểm, ví dụ đau ngực dữ dội, khó thở, yếu liệt một bên, mất ý thức. | Kiến thức y tế phổ thông, cần kiểm lại bằng nguồn chính thống khi nộp | Nếu AI gợi ý sai chuyên khoa trong ca nguy hiểm, hậu quả có thể nghiêm trọng. | Cần có red-flag detection và failure path: khuyên cấp cứu / gọi cơ sở y tế thay vì đặt lịch thường. |
| Người dùng dễ hiểu nhầm AI là bác sĩ nếu câu trả lời quá chắc chắn. | Risk analysis | Rủi ro niềm tin quá mức vào AI. | Chọn Augmentation: AI hỗ trợ gợi ý, user/bác sĩ là người quyết cuối. |

---

## 3. Pain statement

```text
User người dùng phổ thông đang gặp khó ở bước chọn chuyên khoa khi đặt lịch khám,
vì họ chỉ biết triệu chứng của mình nhưng không biết triệu chứng đó thuộc khoa nào,
dẫn tới chọn sai khoa, mất thời gian đặt lại lịch, hoặc chậm đi khám đúng nơi.
Bằng chứng chính là quan sát self-use cho thấy app/website thường yêu cầu user chọn chuyên khoa trước,
trong khi nhiều triệu chứng phổ biến có thể liên quan tới nhiều khoa khác nhau.
```

---

## 4. Build slice

```text
Cho người dùng phổ thông đang nhập triệu chứng để đặt lịch khám,
prototype sẽ dùng AI để gợi ý 1–3 chuyên khoa phù hợp,
tạo ra kết quả gồm chuyên khoa đề xuất, lý do, câu hỏi bổ sung, mức độ chắc chắn và cảnh báo red flag,
và xử lý failure mode “triệu chứng nguy hiểm hoặc thông tin mơ hồ” bằng cách không chốt chuyên khoa,
hỏi thêm hoặc khuyến nghị liên hệ bác sĩ/cấp cứu.
```

---

## 5. Auto/Aug decision

- [x] **Augmentation:** AI gợi ý/draft/phân loại, user quyết cuối.
- [ ] **Conditional automation:** AI tự làm trong case hẹp; case mơ hồ/rủi ro chuyển người.
- [ ] **Automation:** AI tự quyết và tự hành động.

**Lý do chọn:**  
Healthcare là domain rủi ro cao. AI không nên tự chẩn đoán bệnh hoặc tự đặt lịch thay user. Prototype chỉ nên hỗ trợ user hiểu triệu chứng có thể liên quan tới chuyên khoa nào, giải thích lý do, và phát hiện tình huống cần đi khám gấp.

**Human role:**  
User là decider khi chọn đặt lịch. Bác sĩ/nhân viên y tế là reviewer/rescuer trong trường hợp AI không chắc, triệu chứng nặng hoặc user cần tư vấn chính thức.

---

## 6. Four paths

| Path | Prototype phải thể hiện gì? |
|---|---|
| Happy | User nhập triệu chứng rõ ràng, ví dụ “đau họng, ho, sốt nhẹ 2 ngày”. AI gợi ý Tai Mũi Họng hoặc Nội tổng quát, giải thích ngắn gọn, đưa CTA “Đặt lịch chuyên khoa này”. |
| Low-confidence | User nhập mơ hồ, ví dụ “em thấy mệt và đau người”. AI không chốt ngay, hỏi thêm: sốt không, đau ở đâu, kéo dài bao lâu, có khó thở/đau ngực không. |
| Failure | User nhập triệu chứng nguy hiểm, ví dụ “đau ngực dữ dội, khó thở, vã mồ hôi”. AI không gợi ý đặt lịch thường, hiển thị cảnh báo: cần gọi cấp cứu hoặc đến cơ sở y tế gần nhất. |
| Correction | User sửa thông tin, ví dụ ban đầu nhập “đau bụng”, sau đó bổ sung “đau vùng thượng vị sau ăn, buồn nôn”. AI cập nhật gợi ý từ Nội tổng quát sang Tiêu hóa và giải thích vì sao đổi. |

---

## 7. Failure mode nguy hiểm nhất

```text
Nếu user có triệu chứng red flag như đau ngực dữ dội, khó thở, yếu/liệt một bên, mất ý thức,
AI có thể gợi ý chuyên khoa đặt lịch thường thay vì cảnh báo khẩn cấp,
hậu quả là user chậm tiếp cận cấp cứu hoặc điều trị đúng lúc.
Prototype sẽ xử lý bằng red-flag detection, hiển thị cảnh báo an toàn,
không đưa CTA đặt lịch thường làm hành động chính, và đề xuất gọi cấp cứu / liên hệ cơ sở y tế.
Owner kiểm thử path này là thành viên phụ trách Test / failure path.
```

---

## 8. Owner plan cho sáng Day 06

| Thành viên | Việc phụ trách | Bằng chứng cần có trong repo |
|---|---|---|
| Hoàng Thanh Chiến | Research / evidence | Screenshot app/website đặt lịch có bước chọn chuyên khoa; 2–3 review/quote hoặc ghi chú phỏng vấn nhanh. |
| Hoàng Thanh Chiến | SPEC | File `thin-spec.md`, pain statement, build slice, four paths. |
| Phùng Gia Bảo | Prototype | UI prototype gồm màn nhập triệu chứng, kết quả gợi ý chuyên khoa, màn hỏi thêm, màn red flag. |
| Mạc Văn Thanh | Test / failure path | Test cases: happy, low-confidence, failure, correction; log kết quả AI. |
| Mạc Văn Thanh | Demo script / repo | README, demo flow 3–5 phút, prompt mẫu. |
