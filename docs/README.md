# Sổ Chợ - SenaHiHi

## Trải nghiệm Sổ Chợ 1.3

- [Tải APK Android](https://github.com/justhoadoan/UIUX/raw/refs/heads/main/android-demo/dist/SoCho-Demo.apk)
- [Tải HTML để mở trong trình duyệt ngoại tuyến](https://github.com/justhoadoan/UIUX/raw/refs/heads/main/android-demo/dist/SoCho-Demo.html)
- [Hướng dẫn cài và dùng bản demo](../android-demo/)

Bản 1.3 mở thẳng vào sổ của chị Thảo. Để thử lại từ đầu, vào **Thêm → Dữ liệu mẫu → Nạp lại sổ ban đầu**. Cùng menu đó có mục **Giả lập mất mạng**.

| Luồng | Thao tác trên bản 1.3 |
|---|---|
| Nhắc nợ (UF08 / J08) | Vào **Thêm → Nhắc khách trả nợ**, tìm và chọn khách còn nợ để mở W14. Dùng **Đổi khách** để chọn lại. Khi có mạng mô phỏng, xem trước nội dung ở W22. Khi ngoại tuyến, lưu bản nháp riêng cho khách ở W15. |
| Đồng bộ và phục hồi (UF07, UF10 / J07, J10) | Vào **Thêm → Đồng bộ và sao lưu** (W17) để thử đồng bộ hai máy, xem lịch 23:00 hằng ngày, thời hạn giữ 30 ngày và ba bản sao mẫu. Để chuyển sổ bằng tệp JSON, dùng **Tải bản sao về máy**, sau đó dùng **Khôi phục từ tệp JSON** (W18) ở máy nhận. |

Ứng dụng lưu sổ và đọc, ghi JSON trên thiết bị. Gửi tin nhắn, đồng bộ qua máy chủ, sao lưu theo lịch và khôi phục từ lịch sử đều là mô phỏng. Kết quả kiểm tra trên trình duyệt và máy ảo Android 15 có trong [báo cáo Evaluation](03-evaluation/Evaluation.pdf).

## Bài nộp

| Bài tập | Tài liệu | Xem | Chỉnh sửa |
|---|---|---|---|
| 1. Prototyping | 6. Sitemap | [PDF](01-prototyping/6-Sitemap.pdf) | [Word](01-prototyping/6-Sitemap.docx) |
| 1. Prototyping | 7. Wireframe | [PDF](01-prototyping/7-Wireframe.pdf) | [Word](01-prototyping/7-Wireframe.docx) |
| 2. UX Design | 8. Storyboard | [PDF](02-ux-design/8-Storyboard.pdf) | [Word](02-ux-design/8-Storyboard.docx) |
| 2. UX Design | 9. User Journey Scenarios | [PDF](02-ux-design/9-User-Journey-Scenarios.pdf) | [Word](02-ux-design/9-User-Journey-Scenarios.docx) |
| 3. Evaluation | Báo cáo đánh giá | [PDF](03-evaluation/Evaluation.pdf) | [Word](03-evaluation/Evaluation.docx) |

## Tài liệu nhóm

- [Hồ sơ người dùng, bản đồ đồng cảm và yêu cầu](research/Supporting_Documents.docx)
- [Phỏng vấn mô phỏng D2](research/SenaHiHi-D2-Phong-van.pdf)
- [Phân công 6 thành viên](team/SenaHiHi-UIUX-6.xlsx) và [đề cương vấn đáp](team/SenaHiHi-UIUX-6.pdf)
- [Nhận xét và đối chiếu yêu cầu](review/)
- [Mẫu bài tập và tư liệu sơ đồ](references/)

## Thuyết trình

[Thư mục Final-5](../slides/SoCho-UIUX/Final-5/) gồm slide, lời thoại, video demo và bản HTML.

## Đối chiếu yêu cầu ghi chi tiết hàng

Ngày 18/12/2026, prototype bổ sung cách xem lại tên hàng và số lượng đã lưu ở W05, W02, W08 và W16. Chi tiết vẫn là tùy chọn khi ghi ở W04. Cách tính nợ, các tác vụ và điều hướng chính giữ nguyên.

| Tài liệu, yêu cầu | Áp dụng trong prototype v3.2 |
|---|---|
| D2 Q1.2, FR-02, US-02, T02 / UF02 / J02 | Nhập chi tiết khi cần, lưu cùng khoản nợ và hiện lại trên phiếu và sổ khách. |
| D2 Q4.3, FR-05, US-10, T04 / UF04 / J04 | Xem tên hàng và số lượng của từng lần mua khi đối chiếu đúng tài khoản. Số tiền trong sổ khách được ẩn theo thiết lập riêng tư. |
| D2 Q6.1, FR-07, US-11, T09 / UF09 / J09 | Mở danh sách giao dịch gốc trong ngày để đối chiếu số liệu; hiển thị chi tiết nếu từng khoản có ghi. |
| Evaluation, U02/U04/U09 | Trong lần đánh giá tiếp theo, thử ghi chi tiết, tìm lại đúng hàng và giải thích giao dịch. Đo nhánh ghi chi tiết riêng với phép thử thời gian ghi nhanh U02. Thử cả khoản trả nợ. |

Khi trình bày chức năng xem chi tiết hàng, dùng [prototype 1.3](../senahihi-html/prototype.html) và [bộ màn hình](../senahihi-html/figma-all.html). Evaluation có mục **Prototype v3.2 follow-up** ghi lần kiểm tra ban đầu của chức năng này. [Nhật ký QA](../senahihi-html/QA.md) lưu chi tiết kiểm tra hồi quy. Storyboard, hành trình và luồng người dùng mô tả thiết kế theo yêu cầu của đồ án. Các phép thử với người dùng và đánh giá sản phẩm hoàn chỉnh vẫn chờ thực hiện.
