# Sổ Chợ 1.3 trên Android

[Tải APK](https://github.com/justhoadoan/UIUX/raw/refs/heads/main/android-demo/dist/SoCho-Demo.apk) · [Tải HTML để mở trong trình duyệt](https://github.com/justhoadoan/UIUX/raw/refs/heads/main/android-demo/dist/SoCho-Demo.html)

Mở tệp APK trên điện thoại Android 8.0 trở lên và chọn **Cài đặt**. Mở **Sổ Chợ 1.3** để vào danh sách khách. Ứng dụng và bản HTML sử dụng cùng giao diện, mỗi bên có vùng lưu dữ liệu riêng.

## Dùng thử trên một sổ

| Mục | Cách thử |
| --- | --- |
| Chọn đúng khách | Gõ “Giỏ đỏ” để tìm Bà Tư. Trong sổ ban đầu, khách này còn nợ 250.000 ₫. Người cùng tên có ghi chú “Bán ở sạp 12”. |
| Nhắc trả nợ | Chọn **Thêm → Nhắc khách trả nợ**. Gõ “áo xanh”, chọn Chị Hai và kiểm tra số dư 150.000 ₫. Bấm **Đổi khách** để quay lại danh sách người còn nợ. |
| Giữ nháp | Vào **Thêm → Dữ liệu mẫu → Giả lập mất mạng**. Chọn người nhận, soạn tin và bấm **Lưu để gửi sau**. Nháp được giữ riêng theo khách và số dư. Bật mạng lại rồi chọn cùng khách để xem lại. |
| Đồng bộ mẫu | Vào **Thêm → Đồng bộ và sao lưu**. Bấm **Đồng bộ ngay** để xem trạng thái gộp sổ của hai thiết bị. Có thể bật hoặc tắt tự đồng bộ và lịch 23:00. |
| Xem lịch sử | Chọn **Lịch sử sao lưu** để xem ba bản mẫu gần nhất trong khoảng 30 ngày. Bấm **Khôi phục thử** để xem phản hồi. Dữ liệu trên máy vẫn được giữ. |

Chủ sạp có PIN thử `2468`, người phụ bán dùng `1234`. Đổi người ghi trong **Thêm**. Gửi tin, đồng bộ, sao lưu theo lịch và xác thực đều là mô phỏng. Để bắt đầu lại, chọn **Thêm → Dữ liệu mẫu → Nạp lại sổ ban đầu**. Khi xác nhận, app sẽ thay các khoản đang có bằng dữ liệu mẫu.

## Chuyển sổ bằng JSON

Bản 1.3 dùng mã ứng dụng `vn.senahihi.socho.updated`, cài song song với bản cũ. Muốn mang theo các khoản đã ghi, hãy xuất sổ từ bản cũ trước khi chuyển.

1. Trên máy nguồn, chọn **Thêm → Đồng bộ và sao lưu → Tải bản sao về máy**. Bản cũ có thể ghi **Sao lưu và lấy lại sổ → Tạo bản sao**.
2. Chuyển tệp JSON đến thiết bị đích. Mở đúng sạp trong Sổ Chợ 1.3.
3. Chọn **Thêm → Đồng bộ và sao lưu → Khôi phục từ tệp JSON → Chọn bản sao**. Kiểm tra sạp và ngày lưu, đánh dấu xác nhận rồi chọn **Khôi phục**.
4. Kiểm tra lại sổ khách và các giao dịch. Khôi phục JSON thay thế sổ hiện tại bằng dữ liệu trong tệp.

## Tệp và cách dựng

- [APK 1.3](dist/SoCho-Demo.apk) là gói cài đặt đã ký. [HTML](dist/SoCho-Demo.html) trùng với `assets/index.html` bên trong APK. [Mã nguồn giao diện](../senahihi-html/) gồm các mẫu màn hình, CSS và logic JavaScript.
- Chạy `python -X utf8 senahihi-html/build.py` từ thư mục gốc để dựng lại giao diện. Chạy `android-demo\build-demo.cmd` trên Windows để đóng gói bản thử trong `android-demo/build/outputs/`.
- Công cụ đóng gói cần Python 3, JDK và Android SDK Build Tools 35.0.0. Đặt `ANDROID_HOME` tới SDK và dùng khóa debug cục bộ trong `ANDROID_USER_HOME` hoặc `~/.android`. Gói thử dùng lại mã Android đã biên dịch, biểu tượng và manifest trong APK 1.3. Chữ ký của bản dựng phụ thuộc vào khóa trên máy.
- Để thử luồng Android trong Chrome, chạy `node android-demo/tests/check-app.cjs` với `playwright-core` và Chrome. Bài kiểm tra mô phỏng cầu nối lưu sổ và hộp chọn tệp.
- Trên Windows, có thể chạy `Gui-sang-dien-thoai.cmd` để chuyển các tệp trong `dist/` bằng mã QR qua cùng Wi-Fi. Cần Python 3 với Tk và Segno. Cửa sổ chia sẻ tự đóng sau 10 phút.
