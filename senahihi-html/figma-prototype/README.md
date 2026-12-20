# Sổ Chợ · Mã nhập Figma v3.3

Dùng [SUA-FIGMA.html](../SUA-FIGMA.html) để sao chép mã đầy đủ, hoặc mở trực tiếp [scripter.js](scripter.js). Trong Scripter, bấm + để mở script trống, dán mã và kiểm tra dòng đầu có “So Cho v3.3” rồi bấm Run. Mã tạo section **Sổ Chợ · 22 màn · v3.3** bên cạnh nội dung hiện có. Khi mã chọn W01, đóng plugin và bấm Present.

Mã dựng 22 frame 390 × 844, 520 đoạn chữ và 257 hình vector. Có 114 liên kết giữa các màn. Các nút dẫn về chính màn hiện tại được bỏ qua. Figma dùng dữ liệu cố định. W14 minh họa khách đã chọn. Mở [Sổ Chợ 1.3](../prototype.html) để tìm khách, đổi người nhận, xem lịch sử sao lưu mô phỏng và thử xuất, nhập JSON.

Mã nhận diện riêng bộ v3.3. Nếu đã có đủ các màn nhưng bị ngắt khi nối nút, chạy lại mã trên cùng trang. Mã sẽ tiếp tục từ bộ đã dựng. Mã đã qua kiểm tra mô phỏng trong test-native.cjs và chưa chạy trong file Figma của nhóm.

## Dựng lại từ giao diện

Sau khi chạy `python3 build.py` ở thư mục cha, chạy các lệnh sau trong thư mục này. Dùng Node 22 và đặt PLAYWRIGHT_CORE trỏ tới thư mục cài playwright-core nếu cần.

```bash
node measure.cjs
node capture-native.cjs
python3 build.py
node test-native.cjs
```
