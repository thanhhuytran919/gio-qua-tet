# -*- coding: utf-8 -*-
"""Sinh index.html cho catalogue Giỏ quà Tết 2027 - Đôra Shop.
Sửa dữ liệu bên dưới rồi chạy:  python3 build.py
"""
import html, json, os

SITE = "https://thanhhuytran919.github.io/gio-qua-tet/"
BRAND = "Đôra Shop"
HOTLINE = "0879765399"
HOTLINE_FMT = "0879 765 399"
EMAIL = "hanhdungntez@gmail.com"
FANPAGE = "Đôra Shop"
YEAR = "2027"

def e(s): return html.escape(s, quote=True)
def price(n):
    return f"{n:,}".replace(",", ".") + "đ"

# ------------------------------------------------------------------ dữ liệu
# Mỗi phân khúc: id, kicker, tên, giá hiển thị, số món, mô tả (list đoạn), sản phẩm
P = []  # all products for quick reference

def prod(code, pr, items=None, note=None, img=None, alts=0, name=None, pmin=None, pmax=None, unit=None):
    return dict(code=code, price=pr, items=items or [], note=note, img=img or code, alts=alts,
                name=name, pmin=pmin if pmin is not None else pr, pmax=pmax, unit=unit)

SEGMENTS = [
 dict(id="tieu-chuan", kicker="Phân khúc tiêu chuẩn", name="Giỏ quà Tết tiêu chuẩn", pricetag="250.000đ", mon="10 món", theme="light",
  desc=["Sản phẩm phù hợp cho tất cả khách hàng với sản phẩm chất lượng vừa túi tiền không kém phần sang trọng.",
        "Trao gửi yêu thương, gắn kết tình thân trong dịp Tết đến Xuân về với Giỏ Quà Tết An Khang. Được tuyển chọn từ những sản phẩm bánh, kẹo và nước giải khát chất lượng, giỏ quà mang đến sự đầy đủ, tinh tế và ý nghĩa, là món quà phù hợp dành tặng người thân, bạn bè. Với thiết kế sang trọng, tông đỏ – vàng may mắn cùng cách bài trí hài hòa, giỏ quà không chỉ thể hiện sự trân trọng mà giá thành còn tiết kiệm, phù hợp với mọi gia đình ngày Tết."],
  products=[
   prod("001",250000,["Bánh quy bơ Atela Butter Cookies","Bánh Hura Layer Cake","Bánh gạo sữa Milk Classic Rice Snack","Bánh que Choco Chocky","Pepsi phiên bản đặc biệt","Bánh trứng Tipo Hữu Nghị","Cùng nhiều loại bánh kẹo hấp dẫn khác"]),
   prod("002",250000,["Bánh quy bơ Atela Butter Cookies","Bánh Cosy sữa mini","Bánh Socola Sapie","Bánh que Choco Chocky","Mirinda phiên bản Tết","Bánh Socola Sapie vị chuối"]),
   prod("003",250000), prod("004",250000), prod("005",250000), prod("006",250000),
  ]),
 dict(id="hao-hang", kicker="Phân khúc hảo hạng", name="Giỏ quà Tết hảo hạng", pricetag="390.000đ", mon="12–14 món", theme="light",
  desc=["Sản phẩm được lựa chọn kĩ càng với nhiều thương hiệu bánh chất lượng, gần gũi, phù hợp biếu tặng gia đình, thăm hỏi bạn bè.",
        "Đây là sản phẩm giỏ quà Tết tinh tế với giá thành hợp lý kèm thiết kế sang trọng, phù hợp dùng biếu tặng hay trang trí trong nhà, chưng trên bàn thờ đều rất sang trọng. Với nhiều tông màu nổi bật và những dòng bánh chất lượng, hứa hẹn sẽ mang sự hài lòng cho mọi khách hàng dù là khách hàng khó tính nhất."],
  products=[
   prod("007",390000,["Bánh quy mè Goute Orion","Bánh Hura Layer Cake","Bánh quế Rolls","Bánh khoai tây Lays Stax","Coca-Cola phiên bản đặc biệt","Trà Nouva Tea","Bánh quy sữa Cosy Marie mini","Kẹo Chocolate Allisa"]),
   prod("008",390000,["Bánh quy bơ Rich Golden","Bánh quy que Ticky","Hộp táo tàu sấy khô cao cấp","Hộp nho khô cao cấp","Pepsi phiên bản đặc biệt","Bánh quy bơ English","Cùng nhiều loại bánh kẹo hấp dẫn khác"]),
   prod("009",390000), prod("010",390000), prod("011",390000), prod("012",390000),
   prod("013",390000), prod("014",390000), prod("015",390000), prod("016",390000),
  ]),
 dict(id="sang-trong", kicker="Phân khúc sang trọng", name="Giỏ quà Tết sang trọng", pricetag="490.000đ", mon="16–18 món", theme="light",
  desc=["Sản phẩm được kết hợp đầy đủ, đa dạng các loại bánh kẹo, trà, nước; với sự lựa chọn tỉ mỉ, kết hợp hài hòa, mẫu mã đa dạng mang đến sự lựa chọn phù hợp cho mọi khách hàng.",
        "Được tuyển chọn từ những sản phẩm bánh kẹo và nước giải khát chất lượng, kết hợp cùng thiết kế sang trọng, tạo nên món quà ý nghĩa thay cho lời chúc An Khang – Thịnh Vượng – Tài Lộc – Bình An trong năm mới. Với đa dạng cách phối màu rực rỡ, điểm nhấn là những chi tiết trang trí tinh tế, giỏ quà không chỉ đẹp mắt mà còn thể hiện sự trân trọng và thành ý của người trao tặng."],
  products=[
   prod("017",490000,["Bánh quy bơ Atela Butter Cookies","Bánh quy bơ Cookies Rich Gold","Bánh quy que Choco Chocky","Bánh bông lan Hura","Nước yến sào cao cấp","Trà Lotus","Bánh quy bơ nhập khẩu GPR","Kẹo Chocolate Allisa","Cùng các loại kẹo và quà bánh khác"]),
   prod("018",490000,["Bánh quy bơ Danisa Butter Cookies","Bánh quy bơ Cookies Rich Gold","Bánh cá Marriboin Orion","Bánh Socola Oreo","Rượu vang Đà Lạt","Trà Lotus","Bánh quế Oreo","Kẹo Chocolate Allisa","Bánh hạt dinh dưỡng Goody Chip","Cùng các loại kẹo và quà bánh khác"]),
   prod("019",490000), prod("020",490000), prod("021",490000), prod("022",490000), prod("023",490000),
   prod("024",490000), prod("025",490000), prod("026",490000), prod("027",490000),
  ]),
 dict(id="cao-cap", kicker="Phân khúc cao cấp", name="Giỏ quà Tết cao cấp", pricetag="600.000đ – 690.000đ", short="từ 600.000đ", mon="14–18 món", theme="light",
  desc=["Sản phẩm giỏ quà chú trọng sức khỏe, được kết hợp từ những loại trà hảo hạng, bánh kẹo cao cấp sang trọng, kèm thêm yến sào cao cấp. Là lựa chọn phù hợp cho món quà sức khỏe."],
  products=[
   prod("028",600000,["Bánh trứng Tipo Hữu Nghị","Bánh quy bơ Cookies Rich Gold","Bánh dinh dưỡng AFC","Bánh bông lan Socola Sapie","Yến chưng cao cấp Win'nest","Trà Lotus cao cấp","Trà đen cao cấp Lotte","Rượu vang trắng Đà Lạt","Cùng các loại kẹo và quà bánh khác"]),
   prod("029",690000,["Bánh quy bơ Atela Butter Cookies","Bánh quy bơ Cookies Rich Gold","Bánh quy que Choco Chocky","Bánh bông lan Hura","Nước yến sào cao cấp","Trà tim sen Blendy","Yến chưng cao cấp Win'nest","Kẹo Chocolate Allisa","Rượu vang Đà Lạt","Bánh quy MaKist","Bánh Socola Sapie"]),
   prod("030",600000,["Bánh trứng Tipo Hữu Nghị","Bánh quy bơ Cookies Rich Gold","Bánh cá Mariboin Orion","Bánh bông lan Hura","Yến chưng cao cấp Win'nest","Socola Allisa","Bánh quy sữa Cosy Marie","Rượu vang Đà Lạt cao cấp","Cùng các loại kẹo và bánh khác"]),
   prod("031",600000,["Nước yến cao cấp","Bánh quy bơ Cookies Rich Gold","Bánh quy bơ nhập khẩu GPR","Trà Lotus cao cấp","Hộp táo tàu sấy cao cấp","Trà đào cam sả Blendy","Yến sào cao cấp Win'nest","Bánh quy que Choco Chocky","Bánh quy sữa Cosy Marie","Rượu vang Đà Lạt cao cấp","Cùng các loại kẹo và bánh khác"]),
   prod("032",600000,["Bánh trứng Tipo Hữu Nghị","Bánh quy bơ Cookies Rich Gold","Bánh quy que Choco Chocky","Bánh bông lan Hura","Yến sào cao cấp Win'nest","Socola Allisa","Rượu Champagne cao cấp"]),
   prod("033",600000,["Bánh quy bơ Atela Butter Cookies","Bánh Socola Sapie chuối","Chocolate Allisa","Bánh quy que Choco Chocky","Bánh bông lan Hura","Nước yến sào cao cấp","Trà Lotus cao cấp","Rượu Champagne cao cấp","Bánh quy bơ nhập khẩu GPR","Hộp táo tàu sấy khô cao cấp","Cùng các loại kẹo và quà bánh khác"]),
   prod("034",600000,["Bánh trứng Tipo Hữu Nghị","Bánh quy bơ Cookies Rich Gold","Bánh dinh dưỡng AFC","Bánh bông lan Socola Sapie","Yến chưng cao cấp Win'nest","Trà Lotus cao cấp","Trà đen cao cấp Lotte","Rượu vang đỏ Đà Lạt","Cùng các loại kẹo và quà bánh khác"]),
   prod("035",600000,["Bánh bông lan kem Solite","Bánh Socola Sapie chuối","Bánh xốp Chocolate KitKat","Bánh quy que Choco Chocky","Bánh cá Marineboin","Yến chưng cao cấp","Bánh quế Oreo","Nước ngọt Pepsi phiên bản Tết","Bánh quy bơ nhập khẩu GPR","Bánh quy hạt Socola Danisa","Cùng các loại kẹo và quà bánh khác"]),
  ]),
 dict(id="thuong-hang", kicker="Phân khúc thượng hạng", name="Giỏ quà Tết thượng hạng", pricetag="1.600.000đ", mon="16–20 món", theme="light",
  desc=["Đây là sản phẩm giỏ quà cao cấp với đặc trưng các sản phẩm như yến sào, lạp xưởng, hạt điều và các dòng bánh kẹo nhập khẩu giá trị cao. Sản phẩm phù hợp biếu tặng cấp trên, những người quan trọng, thể hiện thành ý và giá trị của món quà cao cấp.",
        "Thiết kế giỏ gỗ CNC độc quyền, thắt nơ lụa sang trọng, tôn lên nét quý phái ngay từ cái nhìn đầu tiên. Món quà là lời khẳng định vị thế, thắt chặt tình thâm giao với đối tác và khách hàng VIP. Được chọn lọc từ các sản phẩm đặc biệt cao cấp, chất lượng cùng thương hiệu uy tín và thiết kế phối hợp bắt mắt, tin tưởng sẽ mang đến cho khách hàng sự hài lòng tuyệt đối."],
  products=[
   prod("036",1600000,["6 lọ yến sào Khánh Hòa cao cấp","Bánh quy bơ Cookies Richy Gold","Bánh quy bơ Richy Butter","6 lọ yến sào cao cấp Win'nest","Hạt điều rang muối cao cấp 500gr","Lạp xưởng cao cấp Mai Quế Lộ","Rượu vang Đà Lạt","Butter Chocolate Toffee","Bánh quy bơ nhập khẩu GPR","Kẹo trái cây Bonnat"],alts=1),
   prod("037",1600000,["6 lọ yến sào Khánh Hòa cao cấp","Bánh quy bơ Cookies Richy Gold","Bánh quy bơ Richy Butter","6 lọ yến sào cao cấp Win'nest","Hạt điều rang muối cao cấp 500gr","Butter Chocolate Toffee","Rượu vang Đà Lạt","Bánh quy bơ nhập khẩu GPR","Kẹo trái cây Bonnat","Cùng các loại kẹo và bánh khác"],alts=1),
   prod("038",1600000,["Bánh quy Cosy Kinh Đô phiên bản Tết","Bánh kẹp kem cao cấp Tortita","Bánh cá Marineboin","6 lọ yến sào cao cấp Win'nest","Hạt điều rang muối cao cấp 500gr","Bánh quy que Choco Chocky","Rượu vang Đà Lạt","Bánh quy bơ nhập khẩu GPR","Kẹo trái cây Bonnat","Cùng các loại kẹo và bánh khác"],alts=1),
  ]),
 dict(id="gia-vi", kicker="Giỏ quà gia vị đặc biệt", name="Giỏ quà Tết gia vị", pricetag="từ 200.000đ", mon="6–12 món", theme="light", collage="giavi",
  desc=["Thiết thực – ý nghĩa cho mọi gia đình. Là sản phẩm thiết kế đặc biệt được tuyển chọn từ những sản phẩm quen thuộc trong mỗi căn bếp Việt. Sản phẩm phù hợp biếu tặng người thân, bạn bè và phúc lợi doanh nghiệp.",
        "Giỏ quà Tết gia vị không chỉ đơn thuần là các món đồ nấu ăn, mà được định vị là “Giỏ Quà Giữ Lửa Tổ Ấm” hoặc “Gói Trọn Vị Tết”. Gia vị là biểu tượng của sự đậm đà, gắn kết. Tặng gia vị ngày Tết mang hàm ý chúc cho gia đình người nhận luôn hòa thuận, yêu thương, và cuộc sống năm mới luôn “đủ vị” hạnh phúc, may mắn, hanh thông.",
        "Thay vì các chai nhựa thông thường, gia vị cao cấp được đóng vào chai thủy tinh vuông, hũ thủy tinh nắp gỗ sang trọng, xếp gọn gàng trong giỏ tre đan mộc mạc hoặc hộp gỗ CNC cao cấp, thắt nơ đỏ mang đậm không khí Tết."],
  products=[
   prod("042",200000,unit="6 món"),
   prod("039",250000,["Nước mắm Nam Ngư cao cấp","Bánh kẹp kem Franzzi","Nước tương Maggi đậm đặc","Hạt nêm Aji-ngon","Bánh bông lan kem Peppie","Mì tươi trứng Safood","Dầu ăn Tường An Cooking Oil"]),
   prod("050",490000,["Lạp xưởng Mai Quế Lộ cao cấp","Hạt nêm Meizan 1kg","Dầu hào Maggi đậm đặc","Đường mía cao cấp 500gr","Dầu ăn Cái Lân Cooking Oil 1L","Tương ớt Chin-su","Bơ Tường An Margarine 500gr"]),
   prod("040",490000,unit="10 món"), prod("041",490000,unit="10 món"), prod("043",799000,unit="12 món"),
  ]),
 dict(id="hop-qua", kicker="Hộp quà Tết tinh tế – sang trọng", name="Hộp quà Tết", pricetag="từ 390.000đ", mon="", theme="light",
  desc=["Cao cấp – sang trọng, tinh tế, trao gửi thành ý. Thiết kế hộp quà cứng cáp, phối cùng hoa trang trí tinh tế và cách sắp xếp hài hòa giúp tổng thể nổi bật, thích hợp làm quà biếu đối tác, khách hàng, cấp trên, người thân và bạn bè."],
  products=[
   prod("047",390000,["Yến sào cao cấp","Bánh quy Goute","Kẹo chocolate Faris","Bánh quy LU Choco Lava","Cùng các loại bánh kẹo khác"]),
   prod("045",490000,["Rượu vang cao cấp","Nescafé sữa đá","Trà Nouvar","Bánh quy bơ French Biscuit","Kẹo chocolate Ferrero Rocher","Cùng các loại bánh kẹo khác"]),
   prod("046",490000,["Táo đỏ sấy cao cấp","Cà phê Jardin","Dâu sấy HYPN","Bánh quy bơ GPR nhập khẩu","Kẹo chocolate Anternor","Cùng các loại bánh kẹo khác"]),
   prod("044",690000,["Rượu vang cao cấp nhập khẩu","Yến sào cao cấp","Trà Nouvar","Bánh quy bơ Pineapple","Kẹo chocolate Nurello","Bánh quy bơ Richy Gold","Cùng các loại bánh kẹo khác"]),
   prod("048",2100000,["Táo đỏ sấy cao cấp","Hạt điều rang muối","Nho khô cao cấp","Rượu Chivas 12 cao cấp","Bánh quy George Karellias","Kẹo chocolate Ferrero Rocher","Kẹo Assorted chocolate","Cùng các loại bánh kẹo khác"]),
  ]),
 dict(id="luxury", kicker="Hộp quà Luxury", name="Hộp quà Luxury", pricetag="từ 2.500.000đ", mon="", theme="dark",
  desc=["Bộ sưu tập hộp quà rượu ngoại, yến sào, trà và chocolate nhập khẩu dành cho đối tác, khách hàng VIP và cấp trên. Thành phần trong mỗi set có thể thay đổi theo ngân sách của quý khách."],
  products=[
   prod("HLXR003",2500000,["Rượu vang Canonico","01 hộp yến sào tinh chế cao cấp 10gr","01 hộp trà Ô Long thượng hạng","01 hộp dâu sấy cao cấp","01 hộp hạt dinh dưỡng hạnh nhân cao cấp","01 hộp mứt chà là sấy nhập khẩu"]),
   prod("HLXR004",2500000),
   prod("HLXR002",3500000,["01 chai Whisky Chivas 18 Regal 750ml","01 cà phê Tchibo Family 200g","01 hộp trà xanh Ceylon The Island of Tea 100g","01 hộp kẹo Đức Tropical Fruit Cavendish & Harvey 200g","01 hộp chocolate Steenland 180g","01 hũ hạt dẻ cười rang 200g","01 kẹo Walker's Assorted Toffees Anh Quốc 125g","01 hộp bánh Millefoglie D'Italia Vicenzi thượng hạng 375g"]),
   prod("HLXR006",3500000,["Rượu Macallan 12 năm","Yến sào tinh chế cao cấp","Nhân sâm Hàn Quốc","Hạt dinh dưỡng Mix","Trà TWG Black Tea","Socola Lindt Lindor"]),
   prod("HLXR009",4600000,pmax=5000000,note="Theo thời giá",items=["Rượu Chivas Regal 21 (700ml)","Chocolate Lindt Swiss Luxury Selection","Trà Basilur Gold","Hạt Macadamia Úc","Chocolate Valrhona Cocoa Truffles","Cà phê Moccona Classic"]),
   prod("HLXR010",4600000,pmax=5000000,note="Theo thời giá",items=["Rượu Chivas Regal 21 (700ml)","Premium Mixed Nuts","Yến sào cao cấp","Yến sào thượng hạng","Chocolate Lindt Excellence 70%"]),
   prod("HLXR011",4600000,pmax=5000000,note="Theo thời giá",items=["Rượu Chivas Regal 21 (700ml)","Chocolate Lindt Excellence 70%","Trà Basilur","Bánh quy Biscuits Luxury Assorted","Premium Mixed Nuts"]),
   prod("HLXR001",5000000,["01 chai vang De Paskia Le.Vin.Sud Srl Ý 750ml","01 hộp yến sào tinh chế thượng hạng 50gr","01 hũ nho Mỹ sấy khô 300gr","01 hũ mứt gừng 300gr","01 hộp trà sâm Wongin-T Ginseng Tea 200g","01 hộp trà đen Richard Royal Tea HT 80g","01 hộp kẹo Chocolate Mira Extra Cocoa 180g","01 hộp Chocolate Steenland 180g","01 hộp bánh quy bơ Majestic 320g","01 hũ cà phê Davidoff Rich Aroma 100g"]),
   prod("HLXR005",6000000,["Rượu Chivas 21","Hạt điều Bazan","Kẹo CH Mixed lọ thủy tinh","Mật ong Manuka 10+","Chocolate Ferrero Rocher 30 viên","Bánh quy hỗn hợp Luckysun","Bộ trà Anh Quốc nhập khẩu","Kẹo mềm Fruit Plus nhập khẩu Malaysia"],alts=1),
   prod("HLXR008",7000000,pmax=9000000,note="Theo thời giá",items=["Chivas Regal 25 Year Old 700ml","Hạt dinh dưỡng cao cấp 250g","Yến sào thượng hạng 100g","Chocolate Lindt Swiss Premium 184g","Trà TWG Luxury Tea 1837 Black Tea 100g","Hộp quà cao cấp – túi xách – thiệp chúc Tết"]),
   prod("HLXR007",8000000,pmax=10000000,note="Theo thời giá",items=["Chivas Regal 25 Year Old 700ml – Scotland","Hạt dinh dưỡng cao cấp 250g (macca, hạnh nhân, óc chó, hạt điều)","Yến sào thượng hạng 100g","Trà TWG Luxury Tea 1837 Black Tea 100g","Chocolate Lindt Swiss Luxury Selection 184g","Bánh quy bơ Danisa Premium 454g","Hộp quà cao cấp – túi xách – thiệp chúc Tết"]),
  ]),
]

ALTERNATIVES = ["01 hộp táo đỏ sấy khô Hàn Quốc cao cấp 500gr","01 hộp hạt hạnh nhân nhập khẩu Fonut","01 hộp hạt điều thượng hạng Gold Cashew 500gr","01 hộp hạt Macca Úc cao cấp nhập khẩu","01 hộp bột ca cao Hershey's cao cấp từ Mỹ","01 hộp hạt dẻ cười nhập khẩu","01 hộp hạt óc chó thượng hạng","01 hộp yến sào tinh chế 50gr","Rượu Chivas Regal 12 – 16 – 18 – 21"]
ALT_NOTE = "Sản phẩm thay thế khi lựa chọn có thể ảnh hưởng trực tiếp, thay đổi giá thành của set quà trước đó."

COLLECTIONS = [
 dict(id="lux34", img="lux34", title="Hộp quà Tết cao cấp 3 – 4 triệu", sub="Sang trọng – Đẳng cấp – Ý nghĩa", items=[
   ("01","Martell Cordon Bleu",3350000,["Martell Cordon Bleu 700ml","Yến sào thượng hạng 100g","Hạt dinh dưỡng cao cấp 150g","Chocolate Lindt Lindor Assorted 200g","Hộp quà cao cấp + túi xách"]),
   ("02","The Macallan 12",3450000,["The Macallan 12 Double Cask 700ml","Yến sào thượng hạng 100g","Hạt dinh dưỡng cao cấp 150g","Chocolate Lindt Excellence 85% 100g","Hộp quà cao cấp + túi xách"]),
   ("03","The Glenlivet 15",3250000,["The Glenlivet 15 Single Malt 700ml","Yến sào cao cấp 100g","Hạt dinh dưỡng cao cấp 150g","Chocolate Lindt Swiss Luxury Selection 145g","Hộp quà cao cấp + túi xách"]),
   ("04","Johnnie Walker Black Label 12",3050000,["Johnnie Walker Black Label 12 700ml","Yến sào thượng hạng 100g","Hạt dinh dưỡng cao cấp 150g","Chocolate Lindt Excellence 70% 100g","Hộp quà cao cấp + túi xách"]),
 ]),
 dict(id="lux810", img="lux810", title="Hộp quà Tết cao cấp 8 – 10 triệu", sub="Sang trọng – Tinh tế – Đẳng cấp", items=[
   ("01","Chivas Regal 25",8300000,["Chivas Regal 25 Year Old 700ml","Hạt dinh dưỡng cao cấp 250g","Yến sào thượng hạng 100g","Trà TWG 1837 Black Tea 100g","Chocolate Lindt Swiss Luxury 184g","Hộp quà cao cấp – túi xách – thiệp chúc Tết"]),
   ("02","The Macallan 18 Sherry Oak",9200000,["The Macallan 18 Sherry Oak 700ml","Hạt dinh dưỡng cao cấp 250g","Yến sào thượng hạng 100g","Trà TWG 1837 Black Tea 100g","Chocolate Lindt Excellence 85% 100g","Hộp quà cao cấp – túi xách – thiệp chúc Tết"]),
   ("03","The Glenlivet 18",8600000,["The Glenlivet 18 Single Malt 700ml","Hạt dinh dưỡng Macadamia 250g","Yến sào thượng hạng 100g","Trà TWG Silver Moon Tea 100g","Chocolate Lindt Swiss Luxury 184g","Hộp quà cao cấp – túi xách – thiệp chúc Tết"]),
   ("04","Martell XO Cognac",8800000,["Martell XO Cognac 700ml","Hạt dinh dưỡng cao cấp 250g","Yến sào thượng hạng 100g","Trà TWG 1837 Black Tea 100g","Chocolate Lindt Excellence 70% 100g","Hộp quà cao cấp – túi xách – thiệp chúc Tết"]),
   ("05","Royal Salute 21",9500000,["Royal Salute 21 Year Old 700ml","Hạt dinh dưỡng cao cấp 250g","Yến sào thượng hạng 100g","Trà TWG 1837 Black Tea 100g","Chocolate Lindt Swiss Luxury 184g","Hộp quà cao cấp – túi xách – thiệp chúc Tết"]),
   ("06","Hennessy XO Cognac",9800000,["Hennessy XO Cognac 700ml","Hạt dinh dưỡng cao cấp 250g","Yến sào thượng hạng 100g","Trà TWG 1837 Black Tea 100g","Chocolate Lindt Excellence 85% 100g","Hộp quà cao cấp – túi xách – thiệp chúc Tết"]),
 ]),
 dict(id="lux13", img="lux13", title="Bộ sưu tập hộp quà rượu cao cấp", sub="Tinh hoa quà Tết – Gửi trọn tâm giao", items=[
   ("01","Chivas Regal 21",6500000,[]),("02","Chivas Regal 21",7200000,[]),("03","Chivas Regal 21",8500000,[]),("04","Chivas Regal 21",9500000,[]),
   ("05","Macallan 12",3990000,[]),("06","Glenlivet 15",4200000,[]),("07","Johnnie Walker Blue Label",9800000,[]),("08","Hennessy X.O",10500000,[]),
   ("09","Chivas Regal 18",4500000,[]),("10","Ballantine's 21",6200000,[]),("11","Royal Salute 21",8900000,[]),("12","Hộp quà vang cao cấp",3500000,[]),("13","Quà Tết thượng hạng",9900000,[]),
 ]),
 dict(id="chivas21", img="chivas21", title="Gói quà Chivas 21 – Yến – Đông trùng – Nhân sâm", sub="Sang trọng – Đẳng cấp – Tinh tế", items=[
   ("01","Thịnh Vượng",3980000,["Rượu Chivas Regal 21 (700ml)","Yến sào cao cấp (100g)","Đông trùng hạ thảo (10g)","Nhân sâm Hàn Quốc (1 củ)","Hộp quà cao cấp Chúc Tết thịnh vượng"]),
   ("02","Phú Quý",4280000,["Rượu Chivas Regal 21 (700ml)","Yến sào cao cấp (100g)","Đông trùng hạ thảo (10g)","Nhân sâm Hàn Quốc (1 củ)","Hộp gỗ cao cấp thiết kế sang trọng"]),
   ("03","An Khang",4680000,["Rượu Chivas Regal 21 (700ml)","Yến sào cao cấp (100g)","Đông trùng hạ thảo (10g)","Nhân sâm Hàn Quốc (1 củ)","Hộp da cao cấp an khang thịnh vượng"]),
   ("04","Tài Lộc",4980000,["Rượu Chivas Regal 21 (700ml)","Yến sào cao cấp (100g)","Đông trùng hạ thảo (10g)","Nhân sâm Hàn Quốc (1 củ)","Hộp gỗ sơn mài cao cấp"]),
   ("05","Hoàng Gia",5380000,["Rượu Chivas Regal 21 (700ml)","Yến sào cao cấp (100g)","Đông trùng hạ thảo (10g)","Nhân sâm Hàn Quốc (2 củ)","Hộp gỗ cao cấp khắc laser"]),
   ("06","Đại Cát",5980000,["Rượu Chivas Regal 21 (700ml)","Yến sào cao cấp (120g)","Đông trùng hạ thảo (15g)","Nhân sâm Hàn Quốc (2 củ)","Hộp quà cao cấp đại cát"]),
   ("07","Thượng Phẩm",6880000,["Rượu Chivas Regal 21 (700ml)","Yến sào thượng hạng (150g)","Đông trùng hạ thảo (15g)","Nhân sâm Hàn Quốc (2 củ)","Hộp gỗ cao cấp – phiên bản giới hạn"]),
   ("08","V.I.P",7880000,["Rượu Chivas Regal 21 (700ml)","Yến sào thượng hạng (150g)","Đông trùng hạ thảo (20g)","Nhân sâm Hàn Quốc (2 củ)","Hộp da cao cấp VIP"]),
 ]),
]

COMMITS = [
 ("gift","Đa dạng giỏ quà","Nhiều mẫu mã, phù hợp mọi nhu cầu và ngân sách."),
 ("badge","Sản phẩm chất lượng","Cam kết hàng chính hãng, nguồn gốc rõ ràng, đảm bảo an toàn."),
 ("truck","Giao hàng toàn quốc","Đóng gói cẩn thận, đúng hẹn, đảm bảo nguyên vẹn."),
 ("hands","Hỗ trợ tận tâm","Tư vấn chu đáo, hỗ trợ thiết kế theo yêu cầu, hỗ trợ nhanh chóng."),
 ("tag","Ưu đãi hấp dẫn","Chiết khấu cao cho đơn hàng số lượng lớn và đại lý."),
]
ICONS = {
 "gift":'<path d="M20 12v9H4v-9"/><path d="M2 7h20v5H2z"/><path d="M12 22V7"/><path d="M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7z"/><path d="M12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"/>',
 "badge":'<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 8 5-3 5 3-1.5-8"/>',
 "truck":'<path d="M1 7h13v10H1z"/><path d="M14 10h4l3 3v4h-7z"/><circle cx="5.5" cy="17.5" r="2"/><circle cx="17.5" cy="17.5" r="2"/>',
 "hands":'<path d="M11 14l-3-3a2 2 0 0 0-3 3l5 5 6-6"/><path d="M13 10l3-3a2 2 0 0 1 3 3l-5 5"/>',
 "tag":'<path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/>',
 "phone":'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6.2 6.2l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "chat":'<path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.4A8.5 8.5 0 1 1 21 12z"/>',
 "mail":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "fb":'<path d="M14 9h3V5h-3a4 4 0 0 0-4 4v2H7v4h3v7h4v-7h3l1-4h-4V9z"/>',
 "zoom":'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4M11 8v6M8 11h6"/>',
 "x":'<path d="M6 6l12 12M18 6 6 18"/>',
 "copy":'<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/>',
 "sms":'<rect x="3" y="4" width="18" height="14" rx="3"/><path d="M8 20h8M8 10h8M8 13h5"/>',
 "check":'<path d="m5 12 5 5L20 7"/>',
 "vat":'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
 "box":'<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
}
def ic(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

BADGES = [("badge","Sản phẩm chính hãng"),("box","Đóng gói sang trọng"),("truck","Giao hàng toàn quốc"),("hands","Tư vấn tận tâm"),("vat","Xuất hóa đơn VAT")]

INFO = json.load(open(os.path.join(os.path.dirname(__file__),"img","_info.json")))

# ------------------------------------------------------------------ render
def pricetxt(p):
    if p["pmax"]: return f'{price(p["pmin"])} – {price(p["pmax"])}'
    return price(p["price"])

def card(seg, p):
    code = p["code"]; img = p["img"]; info = INFO.get(img, {"small":[720,720]})
    w,h = info["small"]
    codetxt = f"Mã {code}" if not code.startswith("HLXR") else f"Mã {code}"
    name = p["name"] or seg["name"]
    sub = p["unit"] or (seg["mon"] if seg["mon"] else "")
    items = ""
    if p["items"]:
        items = '<details class="items"><summary>Thành phần nổi bật</summary><ul>' + "".join(f"<li>{e(i)}</li>" for i in p["items"]) + "</ul></details>"
    note = f'<span class="note">{e(p["note"])}</span>' if p["note"] else ""
    alt = ""
    if p["alts"]:
        alt = f'<button class="alt" type="button" data-zoom="img/{img}-2.webp" data-cap="{e(codetxt)} · góc chụp khác" aria-label="Xem thêm ảnh">+1 ảnh</button>'
    return f'''<article class="card" data-price="{p["pmin"]}" id="ma-{code}">
  <div class="ph">
    <button class="zm" type="button" data-zoom="img/{img}.webp" data-cap="{e(codetxt)} · {e(pricetxt(p))}" aria-label="Phóng to ảnh {e(codetxt)}"><img src="img/{img}-s.webp" width="{w}" height="{h}" alt="{e(name)} {e(codetxt)}" loading="lazy" decoding="async"></button>
    {alt}
  </div>
  <div class="bd">
    <div class="row"><span class="code">{e(codetxt)}</span><span class="price">{e(pricetxt(p))}</span></div>
    <div class="nm">{e(name)}{(" · " + e(sub)) if sub else ""}</div>
    {note}{items}
    <button class="order" type="button" data-code="{e(code)}" data-name="{e(name)}" data-price="{e(pricetxt(p))}">Đặt mã {e(code)}</button>
  </div>
</article>'''

def section(seg):
    n = len(seg["products"])
    head = f'''<div class="sec-head">
  <p class="kicker">{e(seg["kicker"])}</p>
  <h2>{e(seg["name"])}</h2>
  <div class="meta"><span class="chip price">{e(seg["pricetag"])}</span>{f'<span class="chip">{e(seg["mon"])}</span>' if seg["mon"] else ""}<span class="chip">{n} mẫu</span></div>
  {"".join(f"<p>{e(d)}</p>" for d in seg["desc"])}
</div>'''
    collage = ""
    if seg.get("collage"):
        ci = INFO[seg["collage"]]["small"]
        collage = f'''<button class="collage" type="button" data-zoom="img/{seg["collage"]}.webp" data-cap="Giỏ quà gia vị · hình ảnh mang tính chất minh họa"><img src="img/{seg["collage"]}-s.webp" width="{ci[0]}" height="{ci[1]}" alt="Bộ sưu tập giỏ quà Tết gia vị" loading="lazy"><span>Hình ảnh mang tính chất minh họa · bấm để phóng to</span></button>'''
    grid = '<div class="grid">' + "".join(card(seg, p) for p in seg["products"]) + "</div>"
    extra = ""
    if seg["id"] == "luxury":
        extra = f'''<div class="altbox">
  <h3>Các sản phẩm có thể lựa chọn thay thế</h3>
  <ul>{"".join(f"<li>{e(a)}</li>" for a in ALTERNATIVES)}</ul>
  <p class="small">* {e(ALT_NOTE)}</p>
</div>''' + "".join(collection(c) for c in COLLECTIONS)
    return f'<section class="sec {seg["theme"]}" id="{seg["id"]}" data-sec><div class="wrap">{head}{collage}{grid}{extra}</div></section>'

def collection(c):
    ci = INFO[c["img"]]["small"]
    rows = ""
    for num, name, pr, items in c["items"]:
        li = ("<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>") if items else ""
        rows += f'''<article class="set" data-price="{pr}"><div class="row"><span class="code">Mẫu {num}</span><span class="price">{price(pr)}</span></div><div class="nm">{e(name)}</div>{li}<button class="order" type="button" data-code="{e(c['title'])} – mẫu {num}" data-name="{e(name)}" data-price="{price(pr)}">Đặt mẫu {num}</button></article>'''
    return f'''<div class="coll" id="{c["id"]}">
  <div class="sec-head"><p class="kicker">{e(c["sub"])}</p><h3>{e(c["title"])}</h3></div>
  <button class="collage" type="button" data-zoom="img/{c["img"]}.webp" data-cap="{e(c["title"])}"><img src="img/{c["img"]}-s.webp" width="{ci[0]}" height="{ci[1]}" alt="{e(c["title"])}" loading="lazy"><span>Bấm để phóng to</span></button>
  <div class="sets">{rows}</div>
</div>'''

def tiers():
    out = ""
    for s in SEGMENTS:
        p0 = s["products"][0]["img"]; w,h = INFO[p0]["small"]
        out += f'''<a class="tier" href="#{s["id"]}"><img src="img/{p0}-s.webp" width="{w}" height="{h}" alt="" loading="lazy"><span class="tx"><span class="t">{e(s["name"])}</span><span class="p">{e(s.get("short",s["pricetag"]))}</span></span></a>'''
    return out

total = sum(len(s["products"]) for s in SEGMENTS)
total_all = total + sum(len(c["items"]) for c in COLLECTIONS)

CSS = r"""
@font-face{font-family:'Playfair Display';font-weight:600;font-display:swap;src:url(fonts/playfair-display-vietnamese-600-normal.woff2) format('woff2');unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB}
@font-face{font-family:'Playfair Display';font-weight:600;font-display:swap;src:url(fonts/playfair-display-latin-ext-600-normal.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:'Playfair Display';font-weight:600;font-display:swap;src:url(fonts/playfair-display-latin-600-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Playfair Display';font-weight:700;font-display:swap;src:url(fonts/playfair-display-vietnamese-700-normal.woff2) format('woff2');unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB}
@font-face{font-family:'Playfair Display';font-weight:700;font-display:swap;src:url(fonts/playfair-display-latin-ext-700-normal.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:'Playfair Display';font-weight:700;font-display:swap;src:url(fonts/playfair-display-latin-700-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Playfair Display';font-weight:500;font-style:italic;font-display:swap;src:url(fonts/playfair-display-vietnamese-500-italic.woff2) format('woff2');unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB}
@font-face{font-family:'Playfair Display';font-weight:500;font-style:italic;font-display:swap;src:url(fonts/playfair-display-latin-ext-500-italic.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:'Playfair Display';font-weight:500;font-style:italic;font-display:swap;src:url(fonts/playfair-display-latin-500-italic.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
""" + "".join(f"""@font-face{{font-family:'Be Vietnam Pro';font-weight:{w};font-display:swap;src:url(fonts/be-vietnam-pro-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}
""" for w in (400,500,600,700) for s,r in (("vietnamese","U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB"),("latin-ext","U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"),("latin","U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"))) + r"""
:root{--son:#9a1b1f;--son2:#bf2a2f;--vang:#c6a04b;--vang2:#e9cb7d;--kem:#fbf6ec;--kem2:#f4ecdc;--giay:#fff;--muc:#241b17;--muc2:#4f433c;--xam:#7b6c61;--den:#150f0e;--den2:#221917;--line:#e7dcc6;--line2:rgba(233,203,125,.22);--r:14px;--ease:cubic-bezier(.2,.7,.2,1);
 --serif:'Playfair Display',Georgia,'Times New Roman',serif;--sans:'Be Vietnam Pro',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%;scroll-padding-top:124px}
body{font-family:var(--sans);color:var(--muc);background:var(--kem);line-height:1.6;font-size:16px;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}
a{color:inherit}
button{font-family:inherit;color:inherit;cursor:pointer}
:focus-visible{outline:2px solid var(--son2);outline-offset:3px}
.wrap{max-width:1200px;margin:0 auto;padding:0 18px}
.ic{width:20px;height:20px;stroke:currentColor;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;flex:none}
h1,h2,h3{font-family:var(--serif);font-weight:700;line-height:1.15;letter-spacing:-.005em}
.kicker{font-family:var(--serif);font-style:italic;font-weight:500;color:var(--son2);font-size:18px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:9px;min-height:48px;padding:0 20px;border-radius:12px;border:1px solid transparent;background:var(--son);color:#fff;font:600 15px/1.2 var(--sans);text-decoration:none;transition:transform .15s var(--ease),background .15s,border-color .15s;-webkit-tap-highlight-color:transparent;white-space:nowrap}
.btn:hover{background:var(--son2)}.btn:active{transform:scale(.97)}
.btn.o{background:transparent;color:var(--son);border-color:rgba(154,27,31,.35)}.btn.o:hover{background:rgba(154,27,31,.06)}
.btn.g{background:var(--vang);color:#2a1d10}.btn.g:hover{background:var(--vang2)}
.btn.sm{min-height:40px;padding:0 14px;font-size:14px;border-radius:10px}

/* header */
.hd{position:sticky;top:0;z-index:50;background:rgba(251,246,236,.9);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.hd .wrap{display:flex;align-items:center;gap:16px;min-height:64px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;margin-right:auto}
.brand .lg{width:38px;height:38px;border-radius:10px;background:var(--son);color:var(--vang2);display:grid;place-items:center;font:700 19px var(--serif)}
.brand b{display:block;font:700 18px/1.1 var(--serif);white-space:nowrap}
.brand small{display:block;font-size:12px;color:var(--xam);white-space:nowrap}
.nav{display:none;gap:4px}
.nav a{padding:8px 10px;border-radius:9px;font-size:14px;font-weight:500;text-decoration:none;color:var(--muc2);white-space:nowrap}
.nav a:hover{background:rgba(154,27,31,.07);color:var(--son)}
.hd .call{min-height:42px;padding:0 14px;border-radius:10px}
.hd .call span{display:none}
.subnav{display:flex;gap:8px;overflow-x:auto;padding:10px 18px;scrollbar-width:none;border-bottom:1px solid var(--line);background:var(--kem)}
.subnav::-webkit-scrollbar{display:none}
.subnav a{flex:none;font-size:13px;font-weight:500;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:#fff;text-decoration:none;color:var(--muc2)}

/* hero */
.hero{position:relative;overflow:hidden;background:linear-gradient(180deg,#fff8ec 0%,var(--kem) 100%)}
.hero::before{content:"";position:absolute;inset:0;background:radial-gradient(60% 50% at 85% 20%,rgba(198,160,75,.22),transparent 70%),radial-gradient(40% 40% at 10% 90%,rgba(154,27,31,.08),transparent 70%);pointer-events:none}
.hero .wrap{position:relative;display:grid;gap:28px;padding-top:36px;padding-bottom:36px}
.hero .kicker{font-size:17px}
.hero h1{font-size:clamp(34px,7vw,58px);margin-top:6px;max-width:14ch}
.hero h1 em{font-style:italic;font-weight:500;color:var(--son)}
.hero .lead{margin-top:16px;color:var(--muc2);max-width:52ch;font-size:17px}
.hero .cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.badges{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:22px}
.badges li{list-style:none;display:inline-flex;align-items:center;gap:7px;font-size:13.5px;font-weight:500;color:var(--muc2)}
.badges .ic{width:18px;height:18px;color:var(--son)}
.hero .art{position:relative;max-width:420px;width:100%;justify-self:center}
.hero .art img{border-radius:18px;border:1px solid rgba(198,160,75,.6);box-shadow:0 30px 60px -30px rgba(80,20,10,.5),0 0 0 6px #fff}
.hero .art .seal{position:absolute;left:-10px;bottom:28px;background:var(--son);color:var(--vang2);border:2px solid var(--vang2);border-radius:14px;padding:10px 14px;font:700 14px/1.2 var(--serif);box-shadow:0 10px 24px -10px rgba(0,0,0,.5)}
.hero .art .seal small{display:block;font:500 12px var(--sans);color:#fff;opacity:.9}

/* tiers */
.tiers-sec{padding:34px 0 10px}
.tiers-sec h2{font-size:26px}
.tiers-sec p{color:var(--xam);margin-top:4px}
.tiers{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:18px}
.tier{display:flex;align-items:center;gap:12px;padding:10px;min-width:0;border-radius:14px;background:#fff;border:1px solid var(--line);text-decoration:none;transition:transform .15s var(--ease),box-shadow .15s}
.tier:hover{transform:translateY(-2px);box-shadow:0 14px 30px -18px rgba(80,20,10,.45)}
.tier img{width:56px;height:56px;object-fit:cover;object-position:center 30%;border-radius:10px;background:#fff;flex:none}
.tier .tx{min-width:0}.tier .t{display:block;font-weight:600;font-size:14px;line-height:1.3}
.tier .p{display:block;color:var(--son2);font-weight:700;font-size:13.5px;margin-top:2px;white-space:nowrap}

/* filter */
.filter{position:sticky;top:64px;z-index:40;background:rgba(251,246,236,.94);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:22px}
.filter .wrap{display:flex;align-items:center;gap:8px;padding-top:10px;padding-bottom:10px;overflow-x:auto;scrollbar-width:none}
.filter .wrap::-webkit-scrollbar{display:none}
.filter .lb{font-size:13px;color:var(--xam);flex:none;margin-right:4px}
.fchip{flex:none;border:1px solid var(--line);background:#fff;border-radius:999px;padding:7px 13px;font:500 13.5px var(--sans);color:var(--muc2);-webkit-tap-highlight-color:transparent}
.fchip[aria-pressed="true"]{background:var(--son);border-color:var(--son);color:#fff}
.fcount{flex:none;font-size:13px;color:var(--xam);margin-left:auto;padding-left:8px}

/* sections */
.sec{padding:52px 0 40px}
.sec-head{max-width:780px}
.sec-head h2{font-size:clamp(28px,4.5vw,40px);margin-top:4px}
.sec-head h3{font-size:clamp(24px,3.6vw,32px);margin-top:4px}
.sec-head p{color:var(--muc2);margin-top:12px}
.meta{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.chip{display:inline-flex;align-items:center;min-height:32px;padding:0 12px;border-radius:999px;border:1px solid var(--line);background:#fff;font-size:13.5px;font-weight:600;color:var(--muc2)}
.chip.price{background:var(--son);border-color:var(--son);color:#fff}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:26px}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;transition:transform .15s var(--ease),box-shadow .15s}
.card:hover{transform:translateY(-2px);box-shadow:0 18px 34px -22px rgba(80,20,10,.5)}
.ph{position:relative;display:block;width:100%;height:0;padding:0 0 100%;background:#fff;overflow:hidden}
.zm{position:absolute;inset:0;width:100%;height:100%;border:0;background:#fff;padding:10px;cursor:zoom-in}
.zm img{width:100%;height:100%;object-fit:contain}
.ph .alt{position:absolute;right:8px;bottom:8px;z-index:2;cursor:zoom-in;font:600 11px var(--sans);padding:4px 8px;border-radius:999px;background:rgba(36,27,23,.75);color:#fff;border:0}
.bd{padding:10px 12px 12px;display:flex;flex-direction:column;gap:5px;flex:1;border-top:1px solid var(--line)}
.row{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:2px 8px}
.code{font-size:12.5px;font-weight:600;color:var(--xam);letter-spacing:.01em}
.price{font-size:15.5px;font-weight:700;color:var(--son2);line-height:1.25}
.nm{font-size:13.5px;font-weight:500;color:var(--muc2);line-height:1.4}
.note{font-size:12px;color:var(--xam);font-style:italic}
.items{font-size:13px;color:var(--muc2)}
.items summary{cursor:pointer;color:var(--son);font-weight:600;list-style:none;display:flex;align-items:center;gap:6px;padding:2px 0}
.items summary::-webkit-details-marker{display:none}
.items summary::before{content:"";width:7px;height:7px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:rotate(-45deg);transition:transform .2s;margin-left:2px}
.items[open] summary::before{transform:rotate(45deg)}
.items ul{padding:4px 0 2px 16px;line-height:1.5}
.order{margin-top:auto;align-self:flex-start;min-height:36px;padding:0 12px;border-radius:9px;border:1px solid rgba(154,27,31,.35);background:transparent;color:var(--son);font:600 13px var(--sans);margin-top:8px;transition:background .15s}
.order:hover{background:rgba(154,27,31,.07)}
.collage{display:block;width:100%;max-width:960px;margin-top:26px;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;background:#fff;padding:0;cursor:zoom-in;text-align:left}
.collage img{width:100%}
.collage span{display:block;padding:10px 14px;font-size:13px;color:var(--xam);border-top:1px solid var(--line)}

/* dark (luxury) */
.sec.dark{background:var(--den);color:#f3e9d8;border-top:1px solid var(--line2)}
.sec.dark .kicker{color:var(--vang2)}
.sec.dark .sec-head p{color:#cdbfae}
.sec.dark .chip{background:transparent;border-color:var(--line2);color:#e9dcc7}
.sec.dark .chip.price{background:var(--vang);border-color:var(--vang);color:#231a10}
.sec.dark .card{background:var(--den2);border-color:var(--line2)}
.sec.dark .card:hover{box-shadow:0 20px 40px -22px rgba(0,0,0,.9)}
.sec.dark .ph,.sec.dark .zm{background:#0e0a09}
.sec.dark .bd{border-color:var(--line2)}
.sec.dark .code{color:#b7a690}.sec.dark .price{color:var(--vang2)}.sec.dark .nm{color:#d9ccb8}.sec.dark .items{color:#d2c4ae}.sec.dark .items summary{color:var(--vang2)}.sec.dark .note{color:#b7a690}
.sec.dark .order{border-color:rgba(233,203,125,.4);color:var(--vang2)}.sec.dark .order:hover{background:rgba(233,203,125,.1)}
.sec.dark .collage{background:#0e0a09;border-color:var(--line2)}.sec.dark .collage span{color:#b7a690;border-color:var(--line2)}
.altbox{margin-top:30px;padding:20px 20px 16px;border:1px solid var(--line2);border-radius:var(--r);background:var(--den2);max-width:760px}
.altbox h3{font-size:20px;color:var(--vang2)}
.altbox ul{columns:2;column-gap:24px;padding-left:18px;margin-top:10px;font-size:14px;color:#d9ccb8}
.altbox .small{font-size:12.5px;color:#b7a690;margin-top:12px}
.coll{margin-top:56px;padding-top:40px;border-top:1px solid var(--line2)}
.sets{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:22px}
.set{background:var(--den2);border:1px solid var(--line2);border-radius:var(--r);padding:12px 14px 14px;display:flex;flex-direction:column;gap:4px}
.set ul{padding-left:16px;font-size:13px;color:#d2c4ae;line-height:1.5;margin-top:4px}
.set .order{margin-top:10px}

/* commitments */
.cam{padding:56px 0}
.cam h2{font-size:clamp(28px,4.5vw,40px)}
.cams{display:grid;grid-template-columns:1fr;gap:12px;margin-top:24px}
.cams li{list-style:none;display:flex;gap:14px;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:16px}
.cams .ico{width:44px;height:44px;border-radius:12px;background:var(--son);color:var(--vang2);display:grid;place-items:center;flex:none}
.cams b{display:block;font-size:15.5px}
.cams span{display:block;font-size:14px;color:var(--muc2);margin-top:2px}
.custom{margin-top:16px;display:grid;gap:12px}
.custom div{background:var(--son);color:#fff;border-radius:var(--r);padding:18px 20px;position:relative;overflow:hidden}
.custom div::after{content:"";position:absolute;right:-30px;top:-30px;width:140px;height:140px;border-radius:50%;background:rgba(233,203,125,.14)}
.custom b{display:block;font:700 20px var(--serif);color:var(--vang2)}
.custom span{display:block;margin-top:4px;font-size:14.5px;opacity:.95}

/* contact */
.contact{padding:56px 0 64px;background:var(--kem2);border-top:1px solid var(--line)}
.contact .wrap{display:grid;gap:28px}
.contact h2{font-size:clamp(28px,4.5vw,40px)}
.contact .thanks{color:var(--muc2);margin-top:12px;max-width:60ch}
.contact .thanks b{display:block;margin-top:10px;color:var(--son);font-family:var(--serif);font-weight:600;font-size:17px}
.clist{display:grid;gap:10px}
.clist>a,.clist>div:not(.cta){display:flex;align-items:center;gap:14px;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:14px 16px;text-decoration:none}
.clist .ico{width:42px;height:42px;border-radius:12px;background:rgba(154,27,31,.08);color:var(--son);display:grid;place-items:center;flex:none}
.clist small{display:block;font-size:12.5px;color:var(--xam)}
.clist b{display:block;font-size:17px;font-weight:600}
.clist .hot b{font-size:22px;color:var(--son)}
.contact .cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:8px}
.ft{background:var(--den);color:#b7a690;padding:28px 0 calc(28px + 64px + env(safe-area-inset-bottom));font-size:13px}
.ft .wrap{display:flex;flex-wrap:wrap;gap:8px 24px;justify-content:space-between}
.ft b{color:var(--vang2);font-family:var(--serif);font-weight:600}

/* mobile bar */
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:45;display:flex;gap:10px;padding:10px 14px calc(10px + env(safe-area-inset-bottom));background:rgba(255,255,255,.96);border-top:1px solid var(--line);transform:translateY(110%);transition:transform .35s var(--ease)}
.mbar.on{transform:none}
.mbar .btn{flex:1}

/* lightbox */
.lb{position:fixed;inset:0;z-index:80;background:rgba(10,6,5,.92);display:none;align-items:center;justify-content:center;padding:14px}
.lb.on{display:flex}
.lb img{max-width:100%;max-height:calc(100vh - 90px);object-fit:contain;border-radius:8px}
.lb .cap{position:absolute;left:0;right:0;bottom:calc(14px + env(safe-area-inset-bottom));text-align:center;color:#e9dcc7;font-size:14px;padding:0 60px}
.lb .x{position:absolute;top:14px;right:14px;width:42px;height:42px;border-radius:50%;border:1px solid rgba(255,255,255,.25);background:rgba(0,0,0,.4);color:#fff;display:grid;place-items:center}

/* order sheet */
.ov{position:fixed;inset:0;z-index:60;background:rgba(20,12,10,.55);opacity:0;pointer-events:none;transition:opacity .25s}
.ov.on{opacity:1;pointer-events:auto}
.sheet{position:fixed;left:0;right:0;bottom:0;z-index:61;max-width:540px;margin:0 auto;background:#fff;border-radius:22px 22px 0 0;padding:12px 18px calc(18px + env(safe-area-inset-bottom));transform:translateY(105%);transition:transform .4s var(--ease);visibility:hidden;box-shadow:0 -20px 60px -20px rgba(0,0,0,.4)}
.sheet.on{transform:none;visibility:visible}
.sheet .grab{width:40px;height:4px;border-radius:2px;background:var(--line);margin:0 auto 14px}
.sheet h3{font-size:24px}
.sheet .pr{color:var(--muc2);font-size:14px;margin-top:4px}
.sheet .pr b{color:var(--son2)}
.opts{display:grid;gap:8px;margin-top:16px}
.opt{display:flex;align-items:center;gap:12px;padding:12px;border-radius:12px;border:1px solid var(--line);background:#fff;text-decoration:none;text-align:left;font-family:var(--sans)}
.opt:hover{background:var(--kem)}
.opt .ico{width:40px;height:40px;border-radius:10px;background:rgba(154,27,31,.08);color:var(--son);display:grid;place-items:center;flex:none}
.opt b{display:block;font-size:15px;font-weight:600}.opt small{display:block;font-size:12.5px;color:var(--xam)}
.sheet .nt{font-size:12.5px;color:var(--xam);margin-top:12px}
.sheet .x{position:absolute;top:12px;right:12px;width:36px;height:36px;border-radius:50%;border:0;background:var(--kem2);display:grid;place-items:center}
.toast{position:fixed;left:50%;bottom:calc(84px + env(safe-area-inset-bottom));transform:translate(-50%,10px);opacity:0;z-index:90;background:var(--muc);color:#fff;padding:11px 16px;border-radius:12px;font-size:14px;transition:.3s var(--ease);pointer-events:none;max-width:calc(100% - 32px);text-align:center}
.toast.on{opacity:1;transform:translate(-50%,0)}
.hide{display:none!important}
.totop{position:fixed;right:14px;bottom:calc(76px + env(safe-area-inset-bottom));z-index:44;width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:#fff;display:grid;place-items:center;opacity:0;pointer-events:none;transition:opacity .3s;box-shadow:0 8px 20px -10px rgba(0,0,0,.4)}
.totop.on{opacity:1;pointer-events:auto}
.totop .ic{width:18px;height:18px}

@media (min-width:640px){.grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.tiers{grid-template-columns:repeat(4,minmax(0,1fr))}.cams{grid-template-columns:repeat(2,1fr)}.custom{grid-template-columns:1fr 1fr}.sets{grid-template-columns:repeat(3,1fr)}}
@media (min-width:880px){
  .wrap{padding:0 32px}
  .nav{display:flex}.hd .call span{display:inline}.subnav{display:none}
  .hero .wrap{grid-template-columns:1.1fr .9fr;align-items:center;padding-top:56px;padding-bottom:56px;gap:48px}
  .hero .art{justify-self:end;max-width:460px}
  .filter{top:64px}
  .grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
  .tiers{grid-template-columns:repeat(4,minmax(0,1fr))}
  .cams{grid-template-columns:repeat(5,1fr)}.cams li{flex-direction:column;gap:10px}
  .contact .wrap{grid-template-columns:1.1fr .9fr;gap:48px;align-items:start}
  .mbar,.totop{display:none}
  .ft{padding-bottom:28px}
  .sheet{bottom:auto;top:50%;border-radius:22px;transform:translateY(-44%);opacity:0;transition:transform .3s var(--ease),opacity .3s;padding-bottom:20px}
  .sheet.on{transform:translateY(-50%);opacity:1}
  .sheet .grab{display:none}
  .sets{grid-template-columns:repeat(4,1fr)}
}
@media (min-width:1100px){.sec{padding:72px 0 56px}.sets{grid-template-columns:repeat(4,1fr)}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

JS = r"""
(function(){
  'use strict';
  var $=function(s,c){return (c||document).querySelector(s)}, $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
  var HOT='__HOT__', MAIL='__MAIL__';
  var toastEl=$('#toast'),tt; function toast(m){toastEl.textContent=m;toastEl.classList.add('on');clearTimeout(tt);tt=setTimeout(function(){toastEl.classList.remove('on')},2400)}
  function copy(t){ if(navigator.clipboard&&navigator.clipboard.writeText) return navigator.clipboard.writeText(t); return new Promise(function(res,rej){try{var a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();document.execCommand('copy')?res():rej();a.remove()}catch(e){rej(e)}}) }

  /* lightbox */
  var lb=$('#lb'),lbImg=$('#lb img'),lbCap=$('#lb .cap');
  document.addEventListener('click',function(ev){
    var z=ev.target.closest('[data-zoom]'); if(!z) return;
    ev.preventDefault(); ev.stopPropagation();
    lbImg.src=z.getAttribute('data-zoom'); lbImg.alt=z.getAttribute('data-cap')||''; lbCap.textContent=z.getAttribute('data-cap')||'';
    lb.classList.add('on'); document.body.style.overflow='hidden';
  });
  function closeLb(){lb.classList.remove('on');lbImg.src='';document.body.style.overflow=''}
  lb.addEventListener('click',closeLb);
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){closeLb();closeSheet()}});

  /* order sheet */
  var ov=$('#ov'),sheet=$('#sheet'),last=null;
  function openSheet(code,name,pr){
    $('#sh-code').textContent=code.indexOf('Mẫu')===0||code.indexOf(' – mẫu')>0?code:('Mã '+code);
    $('#sh-name').textContent=name; $('#sh-price').textContent=pr;
    var body='Chào Đôra Shop, tôi muốn đặt '+(code.indexOf(' – mẫu')>0?code:('giỏ quà Tết mã '+code))+' ('+name+', '+pr+').\nSố lượng: \nĐịa chỉ giao: \nSố điện thoại: ';
    $('#sh-mail').href='mailto:'+MAIL+'?subject='+encodeURIComponent('Đặt quà Tết: '+(code.indexOf(' – mẫu')>0?code:'mã '+code))+'&body='+encodeURIComponent(body);
    $('#sh-sms').href='sms:'+HOT+'?&body='+encodeURIComponent(body);
    $('#sh-copy').onclick=function(){copy(code.indexOf(' – mẫu')>0?code:('Mã '+code+' – '+name+' – '+pr)).then(function(){toast('Đã sao chép mã sản phẩm')},function(){toast('Không sao chép được')})};
    last=document.activeElement; ov.classList.add('on'); sheet.classList.add('on'); sheet.setAttribute('aria-hidden','false'); document.body.style.overflow='hidden';
  }
  function closeSheet(){ov.classList.remove('on');sheet.classList.remove('on');sheet.setAttribute('aria-hidden','true');document.body.style.overflow='';last&&last.focus&&last.focus()}
  document.addEventListener('click',function(ev){var b=ev.target.closest('.order'); if(!b) return; openSheet(b.getAttribute('data-code'),b.getAttribute('data-name'),b.getAttribute('data-price'))});
  ov.addEventListener('click',closeSheet); $('#sh-x').addEventListener('click',closeSheet);

  /* filter by budget */
  var cards=$$('.card[data-price],.set[data-price]'); var count=$('#fcount');
  var R={all:[0,1e12],a:[0,300000],b:[300001,500000],c:[500001,1000000],d:[1000001,3000000],e:[3000001,1e12]};
  $$('.fchip').forEach(function(ch){ch.addEventListener('click',function(){
    $$('.fchip').forEach(function(c){c.setAttribute('aria-pressed','false')}); ch.setAttribute('aria-pressed','true');
    var r=R[ch.getAttribute('data-f')], n=0;
    cards.forEach(function(c){var p=+c.getAttribute('data-price'); var ok=p>=r[0]&&p<=r[1]; c.classList.toggle('hide',!ok); if(ok) n++});
    $$('[data-sec]').forEach(function(s){var vis=$$('.card:not(.hide),.set:not(.hide)',s).length; s.classList.toggle('hide',!vis)});
    $$('.coll').forEach(function(s){var vis=$$('.set:not(.hide)',s).length; s.classList.toggle('hide',!vis)});
    count.textContent=n+' mẫu';
    if(ch.getAttribute('data-f')!=='all'){ var first=$('[data-sec]:not(.hide)'); if(first&&window.scrollY>first.offsetTop) first.scrollIntoView({block:'start'}); }
  })});
  count.textContent=cards.length+' mẫu';

  /* mobile bar + to top */
  var mbar=$('#mbar'),totop=$('#totop'),hero=$('.hero');
  function onScroll(){var y=window.scrollY; var past=y>hero.offsetHeight-80; mbar.classList.toggle('on',past); totop.classList.toggle('on',y>900)}
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
  totop.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'})});
})();
"""

def build():
    secs = "".join(section(s) for s in SEGMENTS)
    cover = INFO["cover"]["big"]
    nav = [("tieu-chuan","Tiêu chuẩn"),("hao-hang","Hảo hạng"),("sang-trong","Sang trọng"),("cao-cap","Cao cấp"),("thuong-hang","Thượng hạng"),("gia-vi","Gia vị"),("hop-qua","Hộp quà"),("luxury","Luxury"),("lien-he","Liên hệ")]
    navhtml = "".join(f'<a href="#{i}">{e(t)}</a>' for i,t in nav)
    html_out = f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="format-detection" content="telephone=no">
<title>Giỏ quà Tết {YEAR} – {BRAND} | Catalogue giỏ quà & hộp quà Tết</title>
<meta name="description" content="Catalogue giỏ quà Tết {YEAR} của {BRAND}: hơn {total_all//10*10} mẫu giỏ quà, hộp quà, giỏ gia vị và hộp quà Luxury từ 200.000đ đến 10 triệu. Giao hàng toàn quốc, nhận thiết kế theo ngân sách, in logo doanh nghiệp.">
<meta name="theme-color" content="#9a1b1f">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:locale" content="vi_VN">
<meta property="og:title" content="Giỏ quà Tết {YEAR} – {BRAND}">
<meta property="og:description" content="Hơn {total_all//10*10} mẫu giỏ quà, hộp quà Tết từ 200.000đ đến 10 triệu. Giao hàng toàn quốc, thiết kế theo ngân sách, in logo doanh nghiệp. Hotline {HOTLINE_FMT}.">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="fonts/playfair-display-vietnamese-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/playfair-display-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/be-vietnam-pro-vietnamese-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/be-vietnam-pro-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<header class="hd">
  <div class="wrap">
    <a class="brand" href="#top"><span class="lg" aria-hidden="true">Đ</span><span><b>{e(BRAND)}</b><small>Giỏ quà Tết {YEAR}</small></span></a>
    <nav class="nav" aria-label="Danh mục">{navhtml}</nav>
    <a class="btn call" href="tel:{HOTLINE}">{ic("phone")}<span>{HOTLINE_FMT}</span></a>
  </div>
</header>
<nav class="subnav" aria-label="Danh mục">{navhtml}</nav>

<section class="hero" id="top">
  <div class="wrap">
    <div>
      <p class="kicker">Catalogue {YEAR}</p>
      <h1>Giỏ quà Tết <em>trao trọn thành ý, gắn kết yêu thương</em></h1>
      <p class="lead">Hơn {total_all//10*10} mẫu giỏ quà, hộp quà, giỏ gia vị và hộp quà Luxury từ 200.000đ đến 10 triệu đồng. Giao hàng toàn quốc, nhận thiết kế theo ngân sách, in logo doanh nghiệp, chiết khấu cho đơn số lượng lớn.</p>
      <div class="cta">
        <a class="btn" href="#tieu-chuan">Xem catalogue</a>
        <a class="btn o" href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener">{ic("chat")}Tư vấn qua Zalo</a>
      </div>
      <ul class="badges">{"".join(f"<li>{ic(i)}{e(t)}</li>" for i,t in BADGES)}</ul>
    </div>
    <div class="art">
      <img src="img/cover.webp" width="{cover[0]}" height="{cover[1]}" alt="Bìa catalogue giỏ quà Tết {YEAR}" fetchpriority="high">
      <div class="seal">Từ 200.000đ<small>đến 10.000.000đ</small></div>
    </div>
  </div>
</section>

<section class="tiers-sec">
  <div class="wrap">
    <h2>Chọn theo ngân sách</h2>
    <p>Bấm vào một phân khúc để xem tất cả mẫu trong phân khúc đó.</p>
    <div class="tiers">{tiers()}</div>
  </div>
</section>

<div class="filter" role="group" aria-label="Lọc theo giá">
  <div class="wrap">
    <span class="lb">Lọc giá</span>
    <button class="fchip" type="button" data-f="all" aria-pressed="true">Tất cả</button>
    <button class="fchip" type="button" data-f="a" aria-pressed="false">Dưới 300k</button>
    <button class="fchip" type="button" data-f="b" aria-pressed="false">300k – 500k</button>
    <button class="fchip" type="button" data-f="c" aria-pressed="false">500k – 1 triệu</button>
    <button class="fchip" type="button" data-f="d" aria-pressed="false">1 – 3 triệu</button>
    <button class="fchip" type="button" data-f="e" aria-pressed="false">Trên 3 triệu</button>
    <span class="fcount" id="fcount"></span>
  </div>
</div>

<main>
{secs}
<section class="cam" id="cam-ket">
  <div class="wrap">
    <p class="kicker">Chúng tôi cam kết</p>
    <h2>Mua quà Tết yên tâm</h2>
    <ul class="cams">{"".join(f'<li><span class="ico">{ic(i)}</span><div><b>{e(t)}</b><span>{e(d)}</span></div></li>' for i,t,d in COMMITS)}</ul>
    <div class="custom">
      <div><b>Nhận đặt giỏ quà theo ngân sách</b><span>Thiết kế riêng – In logo – Thiệp chúc tặng</span></div>
      <div><b>Giao hàng toàn quốc</b><span>Nhanh chóng – An toàn – Đúng hẹn</span></div>
    </div>
  </div>
</section>

<section class="contact" id="lien-he">
  <div class="wrap">
    <div>
      <p class="kicker">Liên hệ đặt hàng</p>
      <h2>Cảm ơn quý khách hàng đã tin tưởng và đồng hành cùng chúng tôi</h2>
      <p class="thanks">Sự ủng hộ của Quý khách là động lực để chúng tôi không ngừng hoàn thiện và mang đến những giỏ quà chất lượng, ý nghĩa và tinh tế nhất.<b>Kính chúc Quý khách và gia đình năm mới An Khang – Thịnh Vượng – Vạn Sự Như Ý!</b></p>
    </div>
    <div class="clist">
      <a class="hot" href="tel:{HOTLINE}"><span class="ico">{ic("phone")}</span><span><small>Hotline</small><b>{HOTLINE_FMT}</b></span></a>
      <a href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener"><span class="ico">{ic("chat")}</span><span><small>Zalo</small><b>{HOTLINE_FMT}</b></span></a>
      <a href="mailto:{EMAIL}"><span class="ico">{ic("mail")}</span><span><small>Email</small><b>{EMAIL}</b></span></a>
      <div><span class="ico">{ic("fb")}</span><span><small>Fanpage</small><b>{e(FANPAGE)}</b></span></div>
      <div class="cta"><a class="btn" href="tel:{HOTLINE}">{ic("phone")}Gọi đặt hàng</a><a class="btn o" href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener">{ic("chat")}Nhắn Zalo</a></div>
    </div>
  </div>
</section>
</main>

<footer class="ft"><div class="wrap"><span><b>{e(BRAND)}</b> · Giỏ quà Tết {YEAR}</span><span>Giá có thể thay đổi theo thời điểm, vui lòng liên hệ để được báo giá chính xác.</span></div></footer>

<div class="mbar" id="mbar"><a class="btn" href="tel:{HOTLINE}">{ic("phone")}Gọi {HOTLINE_FMT}</a><a class="btn g" href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener">{ic("chat")}Zalo</a></div>
<button class="totop" id="totop" type="button" aria-label="Lên đầu trang"><svg class="ic" viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button>

<div class="lb" id="lb" role="dialog" aria-label="Xem ảnh"><img src="" alt=""><p class="cap"></p><button class="x" type="button" aria-label="Đóng">{ic("x")}</button></div>

<div class="ov" id="ov"></div>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="sh-code" aria-hidden="true">
  <div class="grab" aria-hidden="true"></div>
  <button class="x" type="button" id="sh-x" aria-label="Đóng">{ic("x")}</button>
  <h3 id="sh-code">Mã 001</h3>
  <p class="pr"><span id="sh-name"></span> · <b id="sh-price"></b></p>
  <div class="opts">
    <a class="opt" href="tel:{HOTLINE}"><span class="ico">{ic("phone")}</span><span><b>Gọi {HOTLINE_FMT}</b><small>Tư vấn và chốt đơn nhanh nhất</small></span></a>
    <a class="opt" href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener"><span class="ico">{ic("chat")}</span><span><b>Nhắn Zalo</b><small>Gửi mã sản phẩm, số lượng và địa chỉ giao</small></span></a>
    <a class="opt" id="sh-sms" href="#"><span class="ico">{ic("sms")}</span><span><b>Nhắn tin SMS</b><small>Nội dung đặt hàng đã điền sẵn</small></span></a>
    <a class="opt" id="sh-mail" href="#"><span class="ico">{ic("mail")}</span><span><b>Gửi email</b><small>{EMAIL}</small></span></a>
    <button class="opt" id="sh-copy" type="button"><span class="ico">{ic("copy")}</span><span><b>Sao chép mã sản phẩm</b><small>Để dán vào tin nhắn</small></span></button>
  </div>
  <p class="nt">Giá có thể thay đổi theo thời điểm và theo thành phần thay thế. Vui lòng liên hệ để xác nhận giá và thời gian giao.</p>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>{JS.replace("__HOT__",HOTLINE).replace("__MAIL__",EMAIL)}</script>
</body>
</html>
'''
    out = os.path.join(os.path.dirname(__file__), "index.html")
    open(out, "w", encoding="utf-8").write(html_out)
    print("wrote", out, len(html_out), "bytes;", total, "products")

if __name__ == "__main__":
    build()
