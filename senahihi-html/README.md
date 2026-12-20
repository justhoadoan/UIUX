# Sổ Chợ · Nhóm SenaHiHi

[Bản tương tác Sổ Chợ 1.3](prototype.html) mở thẳng danh sách khách của sạp chị Thảo. Tệp HTML này dùng cùng giao diện và logic với [ứng dụng Android](../android-demo/). Bộ thiết kế gồm 22 khung tiếng Việt, mỗi khung có kích thước 390 × 844 px.

Trong [bản tương tác](prototype.html), nhập tên hàng và số lượng ở W04 rồi lưu. Xem lại trên phiếu W05, trong sổ khách W02, khi đối chiếu W08 hoặc mở **Xem từng khoản hôm nay** ở W16. Khi ẩn tiền trong sổ khách, tên hàng và số lượng vẫn hiện.

## Phim giới thiệu Sổ Chợ

Phim ghi lại phiên bản trước. Khi trình bày bước chọn khách và màn đồng bộ mới, hãy mở [bản tương tác](prototype.html).

[Mở trình phát](demo-video/index.html) để xem một buổi sáng ở sạp, từ lúc tìm đúng khách đến khi xem số tiền đã thu. Phim dài 90 giây, có nhạc và chú thích tiếng Anh. Tải [bản ngang dùng khi thuyết trình](demo-video/launch/SoCho-Launch-90s-wide.mp4), [bản dọc](demo-video/launch/SoCho-Launch-90s-vertical.mp4) hoặc [bản vuông](demo-video/launch/SoCho-Launch-90s-square.mp4).

[Xem riêng phần nhận tiền và đối chiếu](demo-video/launch/SoCho-Launch-90s-payment.mp4). Phiếu đã lưu xuất hiện từ giây 46 đến giây 52 của phim.

## Video demo cũ

[Xem bản demo cũ](demo-video/SoCho-Demo-90s-English.mp4). Video dài 90 giây, 1080p, 30 fps. Màn hình ở giữa, chú thích tiếng Anh ở dưới, có nhạc nền và hiệu ứng. Phần tổng kết ngày bắt đầu ở giây 72. Video được quay từ prototype HTML với dữ liệu mẫu. Kết quả kiểm tra nằm trong [video-qa-socho.json](demo-video/video-qa-socho.json).

## Mở tệp nào?

| Tệp | Dùng để |
| --- | --- |
| `index.html` | Xem bộ thiết kế theo nhóm nghiệp vụ và các thành phần giao diện. |
| `figma-all.html` | Bảng 22 màn để xem tổng thể; không Present cả bảng trong khung điện thoại. |
| `screens/W01.html` … `screens/W22.html` | Nhập từng màn hình riêng. Mỗi tệp chứa sẵn CSS, font và SVG. |
| `prototype.html` | Ghi nợ, nhận tiền, nhắc khách và sao lưu trên cùng một sổ. |
| `NOI-NUT-FIGMA.html` | Chép mã nhỏ để nối tiếp 114 nút trên bộ 22 màn v3.3 đã dựng trong Figma. |
| `SUA-FIGMA.html` | Chép mã v3.3 chạy trong Scripter để dựng lại nội dung 22 frame Figma và nối 114 nút chuyển màn. |
| `HUONG-DAN.html` | Hướng dẫn đưa HTML vào công cụ HTML → Figma. |
| `screen-manifest.json` | Danh sách mã màn hình và liên hệ với task/scenario/flow. |
| `DESIGN-NOTES.md` | Cơ sở thiết kế và những điểm chưa được tài liệu xác nhận. |
| `QA.md` | Kết quả kiểm tra và giới hạn của bản mẫu. |

Mở trực tiếp các tệp HTML trong Chrome được. Nếu công cụ nhập Figma yêu cầu URL hoặc tiện ích trình duyệt cần một trang được phục vụ qua HTTP:

```bash
cd senahihi-html
python3 -m http.server 4173 --bind 127.0.0.1
```

Truy cập `http://127.0.0.1:4173/figma-all.html` hoặc `http://127.0.0.1:4173/screens/W03.html`. Một số công cụ không truy cập được localhost; khi đó dùng cách dán mã HTML hoặc tải tệp lên mà công cụ đó hỗ trợ.

## Nhập Figma

1. Mở [SUA-FIGMA.html](SUA-FIGMA.html), chọn **Sao chép mã nhập Figma**.
2. Trong Figma, mở trang muốn nhập và chạy Scripter. Dán thay toàn bộ mã cũ rồi bấm **Run**.
3. Khi mã chọn W01, đóng Scripter rồi bấm **Present**. Lần đầu, mã tạo section **Sổ Chợ · 22 màn · v3.3** và giữ bản cũ. Nếu chạy lại trên cùng trang, mã nhận diện v3.3 và có thể nối tiếp khi bị gián đoạn.

Mã đã qua kiểm tra bằng mô phỏng API. Bản Figma có 114 liên kết chuyển màn và dữ liệu cố định. Mở [prototype.html](prototype.html) để nhập số, tính tiền, thử tìm kiếm hoặc lưu. Các tệp HTML trong thư mục screens dùng khi cần nhập từng màn riêng.

## Thử trên sổ ban đầu

1. Tìm “Giỏ đỏ” để mở đúng sổ Bà Tư. Chọn **Hiện** để kiểm tra số dư 250.000 ₫. Mục **Hôm nay** tính từ giao dịch trong sổ đang mở.
2. Vào **Thêm → Nhắc khách trả nợ**. Tìm “áo xanh”, chọn Chị Hai và kiểm tra 150.000 ₫. Dùng **Đổi khách** để chọn lại. Chọn **Soạn tin nhắn → Tiếp tục** để xem trước. Khi mất mạng, có thể lưu nháp riêng cho từng khách.
3. Vào **Thêm → Đồng bộ và sao lưu**. Thử công tắc tự đồng bộ, lịch 23:00 và ba bản gần nhất trong lịch sử 30 ngày. Việc gộp sổ, khôi phục từ lịch sử và gửi tin đều được mô phỏng.
4. Để lưu và chuyển dữ liệu thật của bản mẫu, chọn **Tải bản sao về máy** rồi **Khôi phục từ tệp JSON**. Bản HTML lưu riêng trong trình duyệt, bản Android lưu riêng trên thiết bị.

**Thêm → Dữ liệu mẫu** cho phép giả lập mất mạng, nạp lại sổ ban đầu hoặc thử xử lý khoản trùng. Nạp lại thay dữ liệu đang có sau khi xác nhận. PIN thử của chủ sạp là `2468`, của người phụ bán là `1234`.

## Chỉnh và dựng lại

Chỉnh `styles.css`, `prototype.js` hoặc dữ liệu màn trong `build.py`, sau đó chạy:

```bash
python3 build.py
```

Không cần npm, bundler hoặc framework để dùng hay dựng lại. Python chỉ dùng thư viện chuẩn.

## Skill và tài nguyên

Đã cài và áp dụng [taste-skill / design-taste-frontend](https://github.com/Leonxlnx/taste-skill), bản 2.5.1: palette `teal-on-paper`, thang khoảng cách và bo góc thống nhất, công cụ lấy Lucide SVG, motion CSS nguyên bản và công cụ kiểm tra/chụp Chrome.

Các quy tắc dành cho landing page được điều chỉnh cho đầu ra là bộ màn hình ứng dụng và HTML nhập Figma. Be Vietnam Pro thay cặp Funnel vì bộ Funnel được cấp không có đầy đủ glyph tiếng Việt. Chi tiết và trạng thái gate được ghi trong `QA.md`.

Font Be Vietnam Pro theo SIL Open Font License, kèm `assets/fonts/OFL.txt`. Icon giao diện là Lucide qua bộ giải quyết icon của skill; nguồn và giấy phép trong `assets/icons/icons-credits.json`. Không dùng ảnh stock hoặc ảnh dựng thay cho giao diện.
