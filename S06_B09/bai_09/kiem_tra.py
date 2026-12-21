"""Bài thực hành về nhà Session 07 - kiểm dự án "Áo Tốt Nghiệp Hoa Phượng" (index.html, css/style.css).
    python kiem_tra.py                        kiểm starter/index.html và starter/css/style.css
    python kiem_tra.py duong/dan/index.html   kiểm dự án khác
"""
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / ("tools" if (GOC / "tools").is_dir() else "cong_cu")))
try:
    from kiem_css import BaiKiemCss, BoGoc, DanhSachPhong, Dem, Vien
except ImportError:
    sys.exit("Không thấy tools/kiem_css.py và kiem_html.py. Giữ nguyên thư mục tools nằm cạnh thư mục bài.")

NEN, CHU, DO, TRANG, HONG, VANG, CHU_VANG, NEN_TRICH, CHU_PHU = (
    "#fffaf5", "#2b2220", "#9e2a2b", "#ffffff", "#fbe3e3", "#f4c95d", "#3a1f12", "#fbeee6", "#6b5a55")
THAN = DanhSachPhong("Open Sans", "sans-serif")
TIEU_DE = DanhSachPhong("Alegreya", "serif")
TIEU_DE_LON = "Thuê trọn bộ áo cử nhân cho ngày tốt nghiệp"
k = BaiKiemCss(__file__, "Bài thực hành về nhà Session 07")

k.nhom("Dự án, phần đầu trang, phông")
k.co_tep("css/style.css", "Có thư mục css chứa tệp style.css")
k.ten_tep_du_an()
k.bo_khung(tieu_de="Áo Tốt Nghiệp Hoa Phượng - Thuê áo cử nhân")
k.lien_ket_css()
k.google_fonts({"Alegreya": [700], "Open Sans": [400, 700]}, "Nhúng Google Fonts: Alegreya 700; Open Sans 400, 700; có kết nối trước", preconnect=True)
k.thu_tu_link("https://fonts.googleapis.com/css2", "css/style.css", "Thẻ link nhúng phông đứng trước thẻ link nối css/style.css")

k.nhom("Khung trang và nội dung")
k.vung("header", "Phần đầu trang (header) ngay trong body, chứa thanh điều hướng", chua=("nav",))
k.nav_co_lien_ket("Thanh điều hướng có 3 liên kết tới các mục", so_it_nhat=3,
                  cac_lien_ket=[("Bảng giá", "#bang-gia"), ("Đặt lịch thử áo", "#dat-lich"), ("Cảm nhận", "#cam-nhan")])
k.mot_main()
k.vung("footer", "Chân trang (footer) ngay trong body")
k.thu_tu_vung(["header", "main", "footer"], "Các vùng theo thứ tự: header, main, footer")
DAN_Y = [(1, TIEU_DE_LON), (2, "Bảng giá thuê"), (2, "Đặt lịch thử áo"), (2, "Cảm nhận của khóa trước")]
# phần mở rộng (tùy chọn): mục "Lưu ý khi trả áo" đứng ngay sau mục Cảm nhận
if any(n.chu() == "Lưu ý khi trả áo" for n in k.trang.tim("h2")):
    DAN_Y.append((2, "Lưu ý khi trả áo"))
k.dan_y(DAN_Y)
k.bang("Bảng giá thuê", dau=[["#Gói thuê", "#Gồm", "#Giá 3 ngày"]],
       than=[["Gói cơ bản", "Áo và mũ", "120.000 đồng"], ["Gói đủ bộ", "Áo, mũ, khăn màu khoa", "160.000 đồng"],
             ["Gói nhóm 5 bạn", "5 bộ đủ, giảm 10%", "720.000 đồng"]],
       chan=[["Đặt cọc 200.000 đồng mỗi bộ, trả lại khi trả áo.", "<", "<"]])
k.thuoc_muc("Bảng giá thuê", "table", "Bảng giá nằm trong mục Bảng giá thuê")
k.bieu_mau("Biểu mẫu gửi tới /dat-lich-thu bằng post", action="/dat-lich-thu", method="post")
k.thuoc_muc("Đặt lịch thử áo", "form", "Biểu mẫu nằm trong mục Đặt lịch thử áo")
k.o_nhap("ho_ten", "Ô Họ tên: chữ, có nhãn, bắt buộc", kieu="text", nhan="Họ tên", bat_buoc=True)
k.o_nhap("so_dien_thoai", "Ô Số điện thoại: bắt buộc, chữ gợi ý, mẫu 10 chữ số bắt đầu bằng 0", kieu="tel", nhan="Số điện thoại",
         bat_buoc=True, co_goi_y=True, khop_mau=(["0912345678"], ["091234567", "1912345678"]))
k.o_nhap("ngay_thu", "Ô Ngày thử áo: chọn trên lịch, có nhãn, bắt buộc", kieu="date", nhan="Ngày thử áo", bat_buoc=True)
k.danh_sach_chon("co_ao", "Cỡ áo: danh sách thả xuống S, M, L, XL", [("s", "S"), ("m", "M"), ("l", "L"), ("xl", "XL")], nhan="Cỡ áo")
k.nut("submit", "Gửi lịch hẹn", "Nút Gửi lịch hẹn gửi biểu mẫu")
k.o_trong_bieu_mau()
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()

k.nhom("Lớp của các thành phần")
k.co_lop("site-name", "Tên tiệm là đoạn văn mang lớp site-name", the="p", chua_chu="Áo Tốt Nghiệp Hoa Phượng")
k.co_lop("hero", "Khối tiêu đề lớn là section mang lớp hero", the="section")
k.co_lop("hero-title", "Tiêu đề lớn là h1 mang lớp hero-title", the="h1")
k.co_lop("hero-subtitle", "Câu dẫn mang lớp hero-subtitle", the="p", chua_chu="Áo, mũ, khăn theo màu khoa")
k.bien_the("btn", ["btn-primary", "btn-secondary"], "Ba nút: mỗi nút mang lớp btn và đúng một biến thể (2 nút chính, 1 nút phụ)",
           so_it_nhat={"btn-primary": 2, "btn-secondary": 1})
k.co_phan_tu(".hero a.btn", 2, "Hai nút liên kết nằm trong khối tiêu đề lớn")
k.co_phan_tu("form button.btn-primary", 1, "Nút gửi biểu mẫu là nút chính (button mang lớp btn btn-primary)")
k.co_lop("price-table", "Bảng giá mang lớp price-table", the="table")
k.co_lop("price", "Ba ô giá mang lớp price", the="td", so=3)
k.co_lop("quote-card", "Câu trích là blockquote mang lớp quote-card", the="blockquote")
k.co_lop("quote-author", "Dòng tác giả là đoạn văn mang lớp quote-author", the="p")
k.khong_nam_trong("quote-author", "blockquote", "Dòng tác giả đứng ngoài blockquote", "phần ghi nguồn đặt bên ngoài câu trích.")
k.ten_lop_quy_uoc()

k.nhom("Các quy tắc theo bản thiết kế")
k.quy_tac("body", {"font-family": THAN, "font-size": "16px", "line-height": "1.6", "color": CHU, "background-color": NEN},
          "Thân trang: Open Sans 16px, dòng cao 1.6, chữ chính, nền trang")
k.quy_tac(".site-name", {"font-family": TIEU_DE, "font-size": "24px", "font-weight": "700", "color": DO}, "Tên tiệm: Alegreya 24px, 700, đỏ phượng")
k.quy_tac("nav a", {"font-weight": "700", "text-decoration": "none", "color": DO}, "Liên kết điều hướng: 700, bỏ gạch chân, đỏ phượng")
k.quy_tac("h2", {"font-family": TIEU_DE, "font-size": "26px", "color": DO}, "Tiêu đề mục: Alegreya 26px, đỏ phượng")
k.quy_tac("label", {"font-weight": "700"}, "Nhãn của biểu mẫu: 700")
k.quy_tac(("footer", "footer p"), {"font-size": "14px", "color": CHU_PHU}, "Chân trang: 14px, chữ phụ")
k.quy_tac(".hero", {"padding": Dem("36px 20px"), "border-radius": BoGoc("14px"), "text-align": "center", "background-color": DO},
          "Khối tiêu đề lớn: đệm 36px 20px, bo góc 14px, căn giữa, nền đỏ phượng")
k.quy_tac(".hero-title", {"font-family": TIEU_DE, "font-size": "34px", "line-height": "1.2", "color": TRANG}, "Tiêu đề lớn: Alegreya 34px, dòng cao 1.2, trắng")
k.quy_tac(".hero-subtitle", {"font-size": "18px", "color": HONG}, "Câu dẫn: 18px, hồng nhạt")
k.quy_tac(".btn", {"padding": Dem("10px 20px"), "border-radius": BoGoc("22px"), "font-family": THAN, "font-size": "16px", "font-weight": "700",
                   "text-decoration": "none"}, "Nút (phần chung): đệm 10px 20px, bo góc 22px, Open Sans 16px, 700, bỏ gạch chân")
k.quy_tac(".btn-primary", {"border": Vien("2px solid #f4c95d"), "color": CHU_VANG, "background-color": VANG}, "Nút chính: viền 2px liền vàng, chữ nâu, nền vàng")
k.quy_tac(".btn-secondary", {"border": Vien("2px solid #9e2a2b"), "color": DO, "background-color": TRANG}, "Nút phụ: viền 2px liền đỏ phượng, chữ đỏ phượng, nền trắng")
k.quy_tac(".price-table th", {"padding": Dem("10px 14px"), "text-align": "left", "color": TRANG, "background-color": DO},
          "Ô tiêu đề bảng giá: đệm 10px 14px, căn trái, chữ trắng, nền đỏ phượng")
k.quy_tac(".price-table td", {"padding": Dem("10px 14px"), "background-color": TRANG}, "Ô dữ liệu bảng giá: đệm 10px 14px, nền trắng")
k.quy_tac(".price", {"font-weight": "700", "color": DO}, "Ô giá: 700, đỏ phượng")
k.quy_tac(".quote-card", {"padding": Dem("18px 24px"), "border-left": Vien("5px solid #9e2a2b"), "border-radius": BoGoc("10px"), "font-size": "18px",
                          "background-color": NEN_TRICH}, "Khối trích dẫn: đệm 18px 24px, viền trái 5px liền đỏ phượng, bo góc 10px, 18px, nền trích dẫn")
k.quy_tac(".quote-author", {"padding": Dem("0 40px"), "font-size": "15px", "font-weight": "700", "text-align": "right", "color": CHU_PHU},
          "Dòng tác giả: đệm 0 40px, 15px, 700, căn phải, chữ phụ")

k.nhom("Quy tắc chung")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.khong_css_trong_trang()
k.head_dung_cho()
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.moi_anh_va_lien_ket()
k.moi_bang()
k.kiem_tep_css_s06()
k.mau_hex()
k.phong_dung_ma_nhung()
k.phong_co_du_phong()
k.ket_luan()
