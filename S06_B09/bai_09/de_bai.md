# S06-B09 [Xuất sắc] Trang thuê áo cử nhân Áo Tốt Nghiệp Hoa Phượng

- Mức độ: Xuất sắc (EXCELLENT) · Thời gian dự kiến: 120 phút (phần chính; phần mở rộng làm thêm) · Mức AI: phần chính AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi); phần mở rộng AI-2 kèm nhật ký
- Kiến thức: Session 02 (bảng, trích dẫn), Session 04 (thẻ ngữ nghĩa, biểu mẫu), Session 06 (màu, chữ, bộ chọn, độ ưu tiên, Google Fonts) và `padding`, `border`, `border-left`, `border-radius` dạng đơn giản

Tệp phát: `S06_B09.zip`, giải nén rồi mở thư mục `S06_B09/bai_09` (link tải gắn trên LMS)

## 1. Mục tiêu

- Dựng một trang hoàn chỉnh từ bản bàn giao thiết kế: khung ngữ nghĩa, bảng giá, biểu mẫu, và ba thành phần (khối tiêu đề lớn, nút hai biến thể, khối trích dẫn).
- Dùng lại một thành phần ở hai loại phần tử khác nhau: nút là liên kết `a` và nút gửi biểu mẫu `button` cùng mang `btn btn-primary`, trông giống hệt nhau.
- Viết một tệp CSS không xung đột độ ưu tiên, đúng con số của bản thiết kế, mọi chữ đạt tương phản từ 4,5 : 1.
- Tự kiểm bằng script, trình kiểm W3C và DevTools.

## 2. Bối cảnh

Tiệm Áo Tốt Nghiệp Hoa Phượng cho sinh viên thuê áo cử nhân trong mùa lễ tốt nghiệp. Năm ngoái tiệm nhận đặt qua tin nhắn, nhiều bạn tới thử không đúng ngày, tiệm không kịp chuẩn bị cỡ áo. Năm nay tiệm muốn một trang có bảng giá, phiếu đặt lịch thử áo và lời cảm ơn của khóa trước. Người thiết kế đã bàn giao bảng màu, phông và kích thước ở mục 4. Tiệm và mọi tên trong bài là hư cấu.

## 3. Yêu cầu

Dựng trang chứa đủ nội dung của `starter/noi_dung.txt`, không đổi câu chữ, theo đúng thứ tự trong tệp. Tên trang trên tab ghi ở dòng đầu của `noi_dung.txt`. Dự án gồm `index.html`, `css/style.css`.

1. Phần đầu trang: tên tiệm (đoạn văn), rồi thanh điều hướng có ba liên kết: Bảng giá (`#bang-gia`), Đặt lịch thử áo (`#dat-lich`), Cảm nhận (`#cam-nhan`).
2. Nội dung chính, theo thứ tự:
   - khối tiêu đề lớn (`section`): tiêu đề của trang, câu dẫn, rồi một đoạn văn chứa nút chính "Đặt lịch thử áo" (tới `#dat-lich`) và nút phụ "Xem bảng giá" (tới `#bang-gia`);
   - mục "Bảng giá thuê" (`id="bang-gia"`): bảng ba cột có đầu bảng, thân bảng, chân bảng; ghi chú đặt cọc là một ô rộng cả ba cột trong chân bảng;
   - mục "Đặt lịch thử áo" (`id="dat-lich"`): câu dẫn, rồi biểu mẫu theo bảng ở mục 4;
   - mục "Cảm nhận của khóa trước" (`id="cam-nhan"`): câu trích (thẻ trích dẫn chứa một đoạn văn), rồi dòng tác giả đặt ngay sau, bên ngoài thẻ trích dẫn.
3. Chân trang: một câu.
4. Tên lớp lấy từ bản thiết kế (cột đầu của bảng thành phần), đổi theo quy ước: viết thường, khoảng trắng và dấu `/` thành gạch ngang. Ba ô giá mang lớp của thành phần Price.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu, 1280 px](mau/mau_1280.png)

## 4. Đầu vào và đầu ra

**Đầu vào.** `starter/index.html` (bộ khung tối thiểu), `starter/noi_dung.txt`, và bản bàn giao dưới đây.

Bảng màu (đã tính tương phản theo W3C):

| Tên màu | Mã | Dùng cho | Tương phản |
|---|---|---|---|
| Nền trang | `#fffaf5` | nền cả trang | |
| Chữ chính | `#2b2220` | chữ thân bài | 14,97 : 1 trên nền trang |
| Đỏ phượng (màu chính) | `#9e2a2b` | tên tiệm, liên kết điều hướng, tiêu đề mục, nền khối tiêu đề lớn, nền ô tiêu đề bảng, chữ ô giá, chữ và viền nút phụ, viền trái khối trích dẫn | 7,18 : 1 trên nền trang; 7,45 : 1 trên trắng |
| Trắng | `#ffffff` | chữ tiêu đề lớn, chữ ô tiêu đề bảng, nền nút phụ, nền ô dữ liệu bảng | 7,45 : 1 trên đỏ phượng |
| Hồng nhạt | `#fbe3e3` | câu dẫn | 6,10 : 1 trên đỏ phượng |
| Vàng | `#f4c95d` | nền và viền nút chính | |
| Chữ trên nền vàng | `#3a1f12` | chữ nút chính | 9,65 : 1 trên vàng |
| Nền trích dẫn | `#fbeee6` | nền khối trích dẫn | chữ chính 13,66 : 1 |
| Chữ phụ | `#6b5a55` | dòng tác giả, chân trang | 6,29 : 1 trên nền trang |

Phông (Google Fonts, có bộ ký tự tiếng Việt; nhúng đúng ba kiểu chữ):

| Họ phông | Độ đậm | Dùng cho | Danh sách phông dự phòng |
|---|---|---|---|
| Alegreya | 700 | tên tiệm, tiêu đề lớn, tiêu đề mục | `Alegreya, Georgia, serif` |
| Open Sans | 400, 700 | mọi chữ còn lại, kể cả nút | `'Open Sans', Arial, sans-serif` |

Các thành phần (ô trống: giữ kiểu kế thừa hoặc kiểu của trình duyệt):

| Tên lớp (layer) | Đặt cho | Chữ | Màu chữ | Nền | Đệm | Viền | Bo góc | Căn chữ |
|---|---|---|---|---|---|---|---|---|
| (thân trang) | `body` | Open Sans 16px, dòng cao 1.6 | Chữ chính | Nền trang | | | | |
| Site Name | tên tiệm | Alegreya 24px, 700 | Đỏ phượng | | | | | |
| (liên kết điều hướng) | `nav a` | 700, bỏ gạch chân | Đỏ phượng | | | | | |
| (tiêu đề mục) | `h2` | Alegreya 26px | Đỏ phượng | | | | | |
| (nhãn biểu mẫu) | `label` | 700 | | | | | | |
| (chân trang) | `footer` | 14px | Chữ phụ | | | | | |
| Hero | khối tiêu đề lớn | | | Đỏ phượng | 36px trên dưới, 20px trái phải | | 14px | giữa |
| Hero / Title | tiêu đề lớn | Alegreya 34px, dòng cao 1.2 | Trắng | | | | | |
| Hero / Subtitle | câu dẫn | 18px | Hồng nhạt | | | | | |
| Btn | mọi nút | Open Sans 16px, 700, bỏ gạch chân | | | 10px trên dưới, 20px trái phải | | 22px | |
| Btn / Primary | nút chính | | Chữ trên nền vàng | Vàng | | 2px, nét liền, vàng | | |
| Btn / Secondary | nút phụ | | Đỏ phượng | Trắng | | 2px, nét liền, đỏ phượng | | |
| Price Table | bảng giá | | | | | | | |
| (ô tiêu đề của Price Table) | `th` | | Trắng | Đỏ phượng | 10px trên dưới, 14px trái phải | | | trái |
| (ô dữ liệu của Price Table) | `td` | | | Trắng | 10px trên dưới, 14px trái phải | | | |
| Price | ô giá | 700 | Đỏ phượng | | | | | |
| Quote Card | khối trích dẫn | 18px | | Nền trích dẫn | 18px trên dưới, 24px trái phải | chỉ cạnh trái: 5px, nét liền, đỏ phượng | 10px | |
| Quote Author | dòng tác giả | 15px, 700 | Chữ phụ | | 0 trên dưới, 40px trái phải | | | phải |

Biểu mẫu của mục "Đặt lịch thử áo": gửi tới địa chỉ nhận `/dat-lich-thu`, thông tin cá nhân không được hiện trên thanh địa chỉ. Mỗi cặp nhãn và ô nằm trong một đoạn văn.

| Nhãn | Ô | `id` | `name` | Quy định |
|---|---|---|---|---|
| Họ tên | chữ | `ho-ten` | `ho_ten` | Bắt buộc |
| Số điện thoại | số điện thoại | `so-dien-thoai` | `so_dien_thoai` | Bắt buộc; đúng 10 chữ số, chữ số đầu là 0; chữ gợi ý `0912345678` |
| Ngày thử áo | chọn trên lịch | `ngay-thu` | `ngay_thu` | Bắt buộc |
| Cỡ áo | danh sách thả xuống | `co-ao` | `co_ao` | Bốn lựa chọn S, M, L, XL; giá trị gửi đi `s`, `m`, `l`, `xl` |

Cuối biểu mẫu: nút "Gửi lịch hẹn" gửi biểu mẫu, mang lớp của nút chính.

**Đầu ra.** Thư mục dự án. Ví dụ để tự soát (người soạn đo trên lời giải mẫu, trình duyệt nhân Chromium 157):

| Điều cần soát | Kết quả đúng |
|---|---|
| Đọc riêng các tiêu đề | Thuê trọn bộ áo cử nhân cho ngày tốt nghiệp; Bảng giá thuê; Đặt lịch thử áo; Cảm nhận của khóa trước |
| Ngăn Computed của nút "Gửi lịch hẹn" và nút "Đặt lịch thử áo" | Cùng `font-family`, `font-size` 16px, `font-weight` 700, màu chữ, màu nền, đệm, bo góc |
| Rendered Fonts của nút "Gửi lịch hẹn" | Open Sans, phông tải từ mạng |
| Ô giá "160.000 đồng", ngăn Computed | `color` rgb(158, 42, 43), `font-weight` 700 |
| Câu trích, ngăn Computed | `font-size` 18px; khối trích dẫn chỉ có viền trái 5px |
| Chế độ thiết bị 390 px | Không cuộn ngang; mỗi nút nằm trọn một dòng |
| Gửi thử biểu mẫu để trống Họ tên | Bị chặn ở ô Họ tên |

## 5. Quy định kỹ thuật và tự kiểm

- Chỉ dùng kiến thức Session 02, 04, 06 và `padding` một hoặc hai giá trị px, `border` và `border-left` (độ dày px, `solid`, màu), `border-radius` một giá trị px. Không `margin`, `width`, `height`, `display`, `position`, Flexbox, Grid, media query, lớp giả, bộ chọn thuộc tính, đơn vị tương đối, `!important`, bộ chọn theo `id`, CSS nội tuyến, thẻ `style`, JavaScript, thư viện ngoài (trừ Google Fonts); không `div`, không thẻ và thuộc tính chưa học.
- Quy ước mã của môn: thụt lề 2 khoảng trắng; thẻ không rỗng nào cũng có thẻ đóng; tên tệp viết thường không dấu; tên lớp tiếng Anh viết thường nối bằng gạch ngang; `id` nối bằng gạch ngang, `name` nối bằng gạch dưới; nhãn gắn với ô bằng `for` trùng `id`; một khai báo một dòng có dấu chấm phẩy; màu HEX viết thường.
- Làm ngay trong thư mục `starter`; giữ thư mục `cong_cu` nằm cạnh thư mục `bai_09`.
- Cách chạy script: (1) VS Code, File > Open Folder, chọn thư mục `bai_09`; (2) Terminal > New Terminal; (3) gõ `python kiem_tra.py` rồi Enter. Windows báo không có `python` thì thử `py`, macOS thử `python3`.
- Tự kiểm trước khi nộp:
  1. Script: `python kiem_tra.py`; sửa tới khi mọi mục đạt.
  2. Trình kiểm W3C cho `index.html` (`https://validator.w3.org/nu/`, "file upload"): không lỗi, không cảnh báo; trình kiểm CSS cho `css/style.css` (`https://jigsaw.w3.org/css-validator/`, "by file upload"): không lỗi.
  3. DevTools: các dòng của bảng "Đầu ra"; tương phản bằng ô màu trong ngăn Styles.
  4. Chế độ thiết bị 390 px, rồi 1280 px.

## 6. Phần mở rộng (tùy chọn, Mức AI: AI-2)

Tiệm muốn thêm mục "Lưu ý khi trả áo" đặt ngay sau mục "Cảm nhận của khóa trước": tiêu đề mục, rồi một thẻ lưu ý (thành phần mới, đặt tên lớp `note-card`) chứa ba lưu ý không thứ tự do bạn tự viết (ví dụ hạn trả, giặt hay không, mất mũ thì sao). Thẻ có nền, đệm, viền trái theo bảng màu của tiệm; chữ đạt tương phản từ 4,5 : 1.

- Được nhờ một trợ lý AI viết phần mã của mục này. Bạn chịu trách nhiệm về kết quả: mục mới chỉ được dùng kiến thức của bài, theo quy ước mã của môn, và không làm đổi kiểu của phần đã có.
- Kiểm phần AI viết bằng script, trình kiểm W3C, DevTools, rồi ghi tệp `nhat_ky.md` (đặt cạnh `index.html`), ít nhất 3 dòng, trong đó ít nhất 1 dòng "Sửa" hoặc "Loại bỏ" nếu AI viết điều không hợp phạm vi của bài (ví dụ `margin`, `display`, `!important`, bộ chọn theo `id`, màu ngoài bảng màu):

| Đoạn mã AI viết | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| Quy tắc `.note-card` | Giữ | Tên lớp theo vai trò, chỉ dùng thuộc tính của bài | Script: mục "Chỉ dùng thuộc tính, đơn vị, bộ chọn đã học" đạt |
| ... | Giữ, Sửa hoặc Loại bỏ | ... | Thông báo của công cụ, quy tắc bị gạch ngang trong ngăn Styles, tỷ lệ tương phản |

- Cuối `nhat_ky.md` ghi câu lệnh bạn đã gửi cho AI.
- Script vẫn phải đạt hết khi có mục mới; không làm phần này thì không mất điểm phần chính.

## 7. Chấm điểm

Chấm tự động bằng `kiem_tra.py` có sẵn và một bộ kiểm tra của giảng viên không công bố. Bộ kiểm tra đó kiểm thêm những điều đề đã nêu mà `kiem_tra.py` chưa kiểm: quy tắc nào thật sự thắng ở từng thành phần, nút gửi biểu mẫu có giống nút chính không, tương phản và phông đo bằng trình duyệt, mép dòng tác giả, nút không bị ngắt dòng ở 390 px, câu chữ giữ nguyên. Giảng viên xem thêm kết quả trình kiểm W3C và hiển thị ở 390 px, 1280 px.

## 8. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S06_B09` (ví dụ `CNTT1_IT104_S06_B09`). Gốc kho là các tệp trong `starter`: `index.html`, `css/style.css`, và `nhat_ky.md` nếu có làm phần mở rộng. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
