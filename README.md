# Quy trình nhận hàng thực phẩm tươi sống, kiểm tra cảm quan và hóa đơn đầu vào

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Kho độc lập:** `vbc-official/fnb-supplier-fresh-produce-qc` | **Giấy phép:** MIT

Thiết lập quy trình kiểm soát đầu vào (Receiving SOP) tại cửa kho bếp nhà hàng: kiểm tra nhiệt độ xe lạnh, đánh giá cảm quan thực phẩm tươi sống (thịt, cá, hải sản, rau củ), kiểm cân định lượng (trừ bì, trừ nước/mạ băng) và đối chiếu hóa đơn chứng từ hợp lệ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quy trình nhận hàng thực phẩm tươi sống, kiểm tra cảm quan và hóa đơn đầu vào** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Chuẩn hóa quy trình nhận hàng buổi sáng cho thủ kho, bếp phó hoặc nhân viên tiếp nhận hàng hóa.
- Nhà hàng thường xuyên bị giao thiếu cân (do đá tan, mạ băng dày, bì carton ướt), hàng lẫn loại 2 hoặc thực phẩm có dấu hiệu ôi thiu nhưng vẫn lọt vào kho.
- Cần chuẩn hóa bộ chứng từ đầu vào (hóa đơn GTGT, bảng kê 01/TNDN, giấy kiểm dịch) phục vụ kiểm tra ATTP và quyết toán thuế.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `fnb-supplier-fresh-produce-qc` để thực hiện: Quy trình nhận hàng thực phẩm tươi sống, kiểm tra cảm quan và hóa đơn đầu vào."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quy trình nhận hàng thực phẩm tươi sống, kiểm tra cảm quan và hóa đơn đầu vào."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quy trình nhận hàng thực phẩm tươi sống, kiểm tra cảm quan và hóa đơn đầu vào."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Quyết định 1246/QĐ-BYT (Bước 1 Kiểm thực ba bước: Kiểm tra nguồn gốc và cảm quan nguyên liệu trước khi nhập kho/chế biến).
- Thông tư 78/2014/TT-BTC (Bảng kê thu mua hàng hóa, dịch vụ mua vào không có hóa đơn mẫu 01/TNDN đối với nông thủy sản mua trực tiếp từ người nông dân/ngư dân).
- Chuẩn mực kiểm soát chuỗi lạnh (Cold Chain Receiving) và quy trình đối soát 3 chiều (3-Way Matching: PO - Phiếu giao hàng - Hóa đơn).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Danh mục nguyên liệu tươi sống** | Các nhóm hàng nhập hằng ngày: thịt gia súc/gia cầm, thủy hải sản, rau củ quả, trứng, sữa và hàng khô. |
| **Tiêu chuẩn kỹ thuật (Spec Sheet)** | Yêu cầu kích cỡ (size con/kg), độ tươi, tỷ lệ mạ băng tối đa cho phép và bao bì của từng mặt hàng. |
| **Dụng cụ kiểm tra tại khu nhận hàng** | Cân điện tử đã hiệu chuẩn, nhiệt kế đầu dò (Probe Thermometer), khay/rổ ráo nước và khu vực nhận hàng có mái che sạch sẽ. |
| **Đơn đặt hàng (PO) đã duyệt** | Số lượng và đơn giá đã chốt trước với nhà cung cấp để đối chiếu khi nhận. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Danh mục nguyên liệu tươi sống": "<Các nhóm hàng nhập hằng ngày: thịt gia súc/gia c>",
  "Tiêu chuẩn kỹ thuật (Spec Sheet)": "<Yêu cầu kích cỡ (size con/kg), độ tươi, tỷ lệ mạ>",
  "Dụng cụ kiểm tra tại khu nhận hàng": "<Cân điện tử đã hiệu chuẩn, nhiệt kế đầu dò (Prob>",
  "Đơn đặt hàng (PO) đã duyệt": "<Số lượng và đơn giá đã chốt trước với nhà cung c>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Chuẩn bị khu vực nhận hàng và đối chiếu Đơn đặt hàng (PO)
  - Đảm bảo khu vực nhận hàng sạch sẽ, có cân điện tử đặt trên mặt phẳng và rổ nhựa sạch; không đặt thực phẩm trực tiếp xuống nền đất.
  - Kiểm tra Phiếu giao hàng của nhà cung cấp khớp với Đơn đặt hàng (PO) về tên hàng, quy cách và khung giờ giao hàng.

### Bước 2: Kiểm tra nhiệt độ bảo quản và điều kiện vệ sinh vận chuyển
  - Đo nhiệt độ tâm sản phẩm hoặc thùng xe bảo ôn bằng nhiệt kế: Hàng mát (thịt tươi, sữa, rau cắt sẵn) phải <= 5 độ C; Hàng đông lạnh phải <= -18 độ C (không có dấu hiệu rã đông rồi cấp đông lại như đá cục đóng tảng dưới đáy túi).
  - Từ chối nhận ngay nếu xe vận chuyển chở chung thực phẩm sống với hóa chất tẩy rửa hoặc hàng hóa có mùi lạ.

### Bước 3: Đánh giá cảm quan từng nhóm thực phẩm tươi sống
  - Thịt: màu sắc tự nhiên, bề mặt khô ráo không nhớt, độ đàn hồi tốt khi ấn tay, không mùi ôi/hóa chất; có dấu kiểm dịch thú y (nếu là thịt heo/bò mảnh).
  - Cá & Hải sản: mắt trong không đục, mang đỏ tươi không nhớt, vảy bám chắc, thịt săn chắc; Rau củ: tươi xanh, không dập nát úa vàng, không có mùi thuốc bảo vệ thực vật nồng.

### Bước 4: Cân kiểm tra trọng lượng tịnh (Net Weight) và trừ bì/đá
  - Lấy hàng ra khỏi thùng xốp/túi đá, để ráo nước trước khi cân (đối với hải sản/thịt ngâm nước); trừ chính xác trọng lượng rổ đựng (Tare Weight).
  - Kiểm tra tỷ lệ mạ băng (Glazing) với hàng đông lạnh nếu nghi ngờ: chỉ thanh toán theo trọng lượng thực tế nhận được hoặc lập biên bản trả hàng ngay.

### Bước 5: Kiểm tra chứng từ pháp lý, ghi Sổ kiểm thực và đưa ngay vào kho
  - Kiểm tra hạn sử dụng (tối thiểu còn 2/3 hạn dùng đối với hàng đóng gói), hóa đơn điện tử/phiếu giao hàng và giấy chứng nhận kiểm dịch/ATTP (nếu có).
  - Ký xác nhận vào Phiếu nhập kho, ghi chép Bước 1 Sổ kiểm thực 3 bước và chuyển hàng vào tủ mát/đông theo quy tắc FIFO trong vòng 15 phút.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Trọng lượng thanh toán thực tế (Net Weight) = Tổng trọng lượng cân được (Gross) - Trọng lượng bao bì/rổ đựng (Tare) - Trọng lượng đá/nước thừa.
- Ngưỡng nhiệt độ nhận hàng an toàn: Hàng tươi sống bảo quản mát từ 0 đến 4 độ C (tối đa 5 độ C); Hàng đông lạnh <= -18 độ C (từ chối nếu trên -12 độ C hoặc bị mềm bề mặt).
- Quy tắc 'Không có PO - Không nhận hàng' và 'Không ký nhận khi chưa cân kiểm tra'.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Ký nhận hàng theo trọng lượng ghi sẵn trên phiếu giao hàng của tài xế mà không cân lại, dẫn đến mất 5-10% trọng lượng do cân thiếu hoặc ngậm nước.
- [!] Để hàng tươi sống (đặc biệt là sữa, thịt, hải sản) nằm chờ ở khu vực bếp nóng 1-2 tiếng sau khi nhận mới cất vào tủ lạnh.
- [!] Mua hàng trôi nổi ngoài chợ không có hóa đơn cũng không lập Bảng kê 01/TNDN và thông tin người bán, dẫn đến vừa vi phạm ATTP vừa bị loại chi phí khi quyết toán thuế TNDN.

### Checklist đầu ra bắt buộc
- [ ] Tài liệu SOP Quy trình nhận hàng 5 bước cho Thủ kho và Bếp.
- [ ] Bảng tiêu chuẩn cảm quan và nhiệt độ nhận hàng (Receiving Quality Chart) cho 6 nhóm thực phẩm.
- [ ] Mẫu Biên bản từ chối nhận hàng / Ghi nhận thiếu cân trả hàng (Credit Memo Request).
- [ ] Checklist chứng từ đầu vào hợp lệ (Hóa đơn GTGT, Kiểm dịch, Bảng kê 01/TNDN).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/fnb-supplier-fresh-produce-qc.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\fnb-supplier-fresh-produce-qc` (Windows) hoặc `~/.gemini/config/plugins/fnb-supplier-fresh-produce-qc` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/fnb-supplier-fresh-produce-qc/` vào `.agents/skills/fnb-supplier-fresh-produce-qc` hoặc `.claude/skills/fnb-supplier-fresh-produce-qc`.

### Cấu trúc tệp trong Repository
```text
fnb-supplier-fresh-produce-qc/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/fnb-supplier-fresh-produce-qc/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
