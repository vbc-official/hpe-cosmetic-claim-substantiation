# Kiểm chứng bằng chứng khoa học cho tuyên bố công dụng mỹ phẩm (Claims)

> **Nhóm chuyên môn:** Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục | **Kho độc lập:** `vbc-official/hpe-cosmetic-claim-substantiation` | **Giấy phép:** MIT

Thẩm định tính hợp pháp và bằng chứng khoa học cho các tuyên bố công dụng mỹ phẩm (Cosmetic Claims) như 'giảm nếp nhăn 30%', 'chống nắng SPF 50+', 'dịu nhẹ cho da nhạy cảm' trước khi đưa lên bao bì và truyền thông.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kiểm chứng bằng chứng khoa học cho tuyên bố công dụng mỹ phẩm (Claims)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Thương hiệu mỹ phẩm hoặc đội ngũ R&D/Marketing muốn đưa các con số, hiệu quả cụ thể lên bao bì sản phẩm hoặc chiến dịch quảng cáo.
- Cần kiểm tra bộ hồ sơ bằng chứng (Claim Substantiation) trong Hồ sơ thông tin sản phẩm (PIF) để tránh bị cơ quan quản lý xử phạt quảng cáo sai sự thật.
- Cần lựa chọn đúng phương pháp thử nghiệm (In-vitro, In-vivo, Clinical Grading, Consumer Test) tương ứng với từng loại tuyên bố.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hpe-cosmetic-claim-substantiation` để thực hiện: Kiểm chứng bằng chứng khoa học cho tuyên bố công dụng mỹ phẩm (Claims)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kiểm chứng bằng chứng khoa học cho tuyên bố công dụng mỹ phẩm (Claims)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kiểm chứng bằng chứng khoa học cho tuyên bố công dụng mỹ phẩm (Claims)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Hướng dẫn Tuyên bố công dụng sản phẩm mỹ phẩm ASEAN (ASEAN Guidelines for Cosmetic Product Claim) kèm Phụ lục 6 tiêu chí chung (Common Criteria).
- Thông tư 06/2011/TT-BYT (Phụ lục yêu cầu tài liệu chứng minh công dụng trong Phần 4 của Hồ sơ thông tin sản phẩm PIF).
- Nghị định 38/2021/NĐ-CP và Luật Bảo vệ quyền lợi người tiêu dùng về tính trung thực của thông tin quảng cáo sản phẩm.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Danh sách Claims dự kiến** | Toàn bộ câu chữ tuyên bố công dụng định in trên bao bì, website, video quảng cáo (ví dụ: 'dưỡng ẩm 24h', 'giảm mụn sau 7 ngày'). |
| **Công thức & Tài liệu từ nhà máy** | Bảng thành phần INCI, nồng độ hoạt chất và dữ liệu thử nghiệm từ nhà cung cấp nguyên liệu hoặc nhà máy gia công. |
| **Kết quả thử nghiệm thành phẩm** | Các báo cáo test lâm sàng (Clinical test), test kích ứng (Patch test), test chỉ số chống nắng (SPF/PA) hoặc khảo sát người dùng (nếu có). |
| **Nhóm đối tượng khách hàng** | Sản phẩm dành cho da thường, da nhạy cảm, phụ nữ mang thai hay trẻ em (yêu cầu mức độ bằng chứng an toàn cao hơn). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Danh sách Claims dự kiến": "<Toàn bộ câu chữ tuyên bố công dụng định in trên >",
  "Công thức & Tài liệu từ nhà máy": "<Bảng thành phần INCI, nồng độ hoạt chất và dữ li>",
  "Kết quả thử nghiệm thành phẩm": "<Các báo cáo test lâm sàng (Clinical test), test >",
  "Nhóm đối tượng khách hàng": "<Sản phẩm dành cho da thường, da nhạy cảm, phụ nữ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Sàng lọc Claims theo 6 Tiêu chí chung ASEAN (Common Criteria)
  - Kiểm tra từng tuyên bố qua 6 bộ lọc: Tuân thủ pháp luật (không nhận là thuốc); Trung thực; Có bằng chứng chứng minh; Thành thật (không bóp méo số liệu); Công bằng (không hạ thấp đối thủ); Giúp người tiêu dùng lựa chọn đúng.
  - Loại bỏ ngay các tuyên bố vi phạm ranh giới thuốc (ví dụ: 'trị viêm da cơ địa', 'tiêu diệt 100% vi khuẩn gây bệnh', 'kích thích mọc tóc từ nang tóc chết').

### Bước 2: Phân loại mức độ bằng chứng cần có cho từng loại Claim
  - Claims cảm quan / chủ quan (mềm mịn, thơm mát, thẩm thấu nhanh): có thể chứng minh bằng Khảo sát người dùng (Consumer Perception Test) với cỡ mẫu hợp lý (thường >= 30 người).
  - Claims định lượng / sinh học / thời gian ('dưỡng ẩm 48h', 'giảm nếp nhăn 20%', 'SPF 50+ PA++++', 'không gây dị ứng'): BẮT BUỘC phải có báo cáo thử nghiệm máy móc/lâm sàng (Instrumental / In-vivo / Clinical Test) trên chính công thức thành phẩm.

### Bước 3: Kiểm tra tính hợp lệ của Báo cáo thử nghiệm (Test Report)
  - Xác minh dữ liệu thử nghiệm phải thực hiện trên chính công thức thành phẩm bán ra thị trường (không được lấy kết quả thử nghiệm riêng lẻ của 1 nhà cung cấp nguyên liệu để gán cho toàn bộ sản phẩm nếu nồng độ/nền khác nhau).
  - Kiểm tra chuẩn phương pháp test (ví dụ ISO 24444 cho In-vivo SPF, Corneometer cho độ ẩm, Patch test cho Hypoallergenic/Sensitive skin).

### Bước 4: Chuẩn hóa câu chữ Disclaimer (Chú thích đi kèm) trên bao bì/quảng cáo
  - Nếu nêu số liệu phần trăm ('90% người dùng thấy da sáng hơn'), bắt buộc ghi chú thích rõ nguồn khảo sát (ví dụ: '*Dựa trên kết quả khảo sát tự đánh giá của 50 người dùng sau 4 tuần sử dụng').
  - Với tuyên bố 'Không chứa...' (Free-from, ví dụ Paraben-free, Sulfate-free), kiểm tra công thức 100% không có chất đó và không dùng cách nói gây hiểu nhầm rằng các chất được phép dùng hợp pháp là độc hại.

### Bước 5: Đóng gói hồ sơ Claim Substantiation vào Phần 4 của PIF
  - Tổng hợp toàn bộ báo cáo thử nghiệm, tài liệu khoa học và bản phê duyệt nội bộ lưu vào Phần 4 của Hồ sơ thông tin sản phẩm (PIF).
  - Thiết lập quy trình chặn xuất bản: Team Marketing chỉ được phép đưa lên bao bì/quảng cáo các Claim đã có mã xác nhận từ bộ phận R&D/Pháp chế.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc Thành phẩm vs Nguyên liệu: Dữ liệu hiệu quả của hoạt chất đơn lẻ từ nhà cung cấp KHÔNG tự động chứng minh cho thành phẩm cuối cùng, trừ khi thành phẩm dùng đúng nồng độ đó và có luận giải tương thích nền.
- Quy tắc Chú thích số liệu (Statistical Transparency): Mọi con số % hoặc mốc thời gian ('sau 7 ngày', 'dưỡng ẩm 24h') đều phải gắn kèm cỡ mẫu (n) và phương pháp đo.
- Quy tắc SPF/PA: Chỉ số chống nắng SPF/PA in trên nhãn bắt buộc phải có kết quả đo chuẩn ISO 24444 / ISO 24442 (hoặc tương đương được công nhận).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Lấy kết quả test 'giảm thâm nám 50%' của một hoạt chất ở nồng độ 5% từ brochure nhà cung cấp, trong khi sản phẩm thực tế chỉ cho 0.5% hoạt chất đó.
- [!] Tuyên bố 'An toàn tuyệt đối cho bà bầu và trẻ sơ sinh' hoặc 'Không gây kích ứng 100%' mà không có thử nghiệm lâm sàng chuyên biệt.
- [!] In hàng loạt bao bì với các con số ấn tượng trước khi có báo cáo test từ phòng Lab, dẫn đến khi hậu kiểm không xuất trình được bằng chứng trong PIF.

### Checklist đầu ra bắt buộc
- [ ] Bảng Ma trận thẩm định Claims (Claim Substantiation Matrix) đối chiếu từng câu chữ với bằng chứng tương ứng.
- [ ] Danh mục loại hình thử nghiệm cần đặt hàng phòng Lab (SPF, Patch test, Corneometer, Consumer test) cho từng dòng sản phẩm.
- [ ] Bộ quy chuẩn viết chú thích (Disclaimer) hợp lệ cho bao bì và nội dung quảng cáo.
- [ ] Hồ sơ bằng chứng công dụng hoàn chỉnh sẵn sàng lưu trữ trong Phần 4 của PIF.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hpe-cosmetic-claim-substantiation.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hpe-cosmetic-claim-substantiation` (Windows) hoặc `~/.gemini/config/plugins/hpe-cosmetic-claim-substantiation` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hpe-cosmetic-claim-substantiation/` vào `.agents/skills/hpe-cosmetic-claim-substantiation` hoặc `.claude/skills/hpe-cosmetic-claim-substantiation`.

### Cấu trúc tệp trong Repository
```text
hpe-cosmetic-claim-substantiation/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hpe-cosmetic-claim-substantiation/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
