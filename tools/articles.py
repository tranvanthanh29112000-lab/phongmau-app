# Bài viết của A Chề Camera.
# Nội dung gốc lấy từ IG @ache.canonlibrary (A Chề tự soạn), viết lại thành bài web.
# Quy tắc: chỉ ghi điều chắc chắn; không bịa số liệu; mỗi bài có câu trả lời ngắn ở đầu (để Google/AI trích),
# có mục hỏi đáp (FAQ) và link về sản phẩm/chính sách liên quan.
#
# Trường của mỗi bài:
#   slug, title, desc (meta, ~150 ký tự), date (YYYY-MM-DD), ig (link bài IG gốc, nếu có)
#   hero_kw: từ khoá để lấy ảnh sản phẩm thật trong kho làm ảnh đầu bài (lấy món đầu tiên khớp)
#   rel_kw: danh sách từ khoá để gợi ý sản phẩm liên quan
#   answer: đoạn trả lời ngắn 2–3 câu (hiện đầu bài)
#   body: HTML thân bài (h2, p, ul)
#   faq: [(câu hỏi, câu trả lời), ...] — phải khớp nội dung đã viết trong bài

ARTICLES = [
    dict(
        slug='picture-style-canon-la-gi-chinh-the-nao',
        title='Picture Style Canon là gì? Người mới nên chỉnh thế nào?',
        desc='Picture Style trên máy ảnh Canon là gì, có ảnh hưởng ảnh RAW không? Standard, Portrait, Landscape, Neutral, Faithful, Monochrome dùng khi nào. Kinh nghiệm A Chề.',
        date='2026-12-31', ig='https://www.instagram.com/ache.canonlibrary/p/Dc7hXDQD-V3/',
        hero_kw=['canon 60d', 'canon 600d', 'canon 6d'], rel_kw=['canon 60d', 'canon 600d', 'canon 700d', 'canon 6d', 'lens canon ef 50mm f/1.4'],
        answer='<b>Picture Style</b> là bộ thiết lập <b>màu sắc và độ nét</b> mà máy Canon dùng để "xử lý sẵn" ảnh. Nó ảnh hưởng trực tiếp tới <b>ảnh JPEG</b>, còn ảnh <b>RAW</b> thì dữ liệu gốc không đổi. Người mới chụp JPEG nên để <b>Standard</b> hoặc <b>Portrait</b> khi chụp người, chọn <b>Neutral</b> nếu định hậu kỳ, và đừng tăng Sharpness quá tay.',
        body='''
<h2>Picture Style là gì?</h2>
<ul>
<li><b>Picture Style là bộ thiết lập màu sắc và độ nét của ảnh</b> trên máy ảnh Canon.</li>
<li>Ảnh hưởng trực tiếp đến ảnh <b>JPEG</b>, ít ảnh hưởng đến ảnh <b>RAW</b>.</li>
<li>Mỗi profile hợp với một mục đích chụp khác nhau.</li>
<li>Có thể chỉnh từng thông số và <b>tạo Picture Style riêng</b> (mục User Defined).</li>
</ul>
<h2>Các Picture Style phổ biến trên máy Canon</h2>
<ul>
<li><b>Standard:</b> màu và độ nét vừa phải, dùng được cho hầu hết cảnh.</li>
<li><b>Portrait:</b> làm da người mềm và đẹp hơn, hợp chụp chân dung.</li>
<li><b>Landscape:</b> xanh lá, xanh trời đậm và nét hơn, hợp phong cảnh.</li>
<li><b>Neutral:</b> màu nhạt, tương phản thấp, để dành chỗ cho hậu kỳ.</li>
<li><b>Faithful:</b> cố gắng giữ màu gần thật nhất.</li>
<li><b>Monochrome:</b> ảnh trắng đen.</li>
</ul>
<h2>Trong Picture Style chỉnh được những gì?</h2>
<ul>
<li><b>Sharpness:</b> độ nét.</li>
<li><b>Contrast:</b> độ tương phản.</li>
<li><b>Saturation:</b> độ bão hoà màu (đậm hay nhạt).</li>
<li><b>Color tone:</b> tông màu, đặc biệt là màu da.</li>
</ul>
<p>Riêng Monochrome thì không có Saturation và Color tone, thay bằng hiệu ứng kính lọc và tông màu cho ảnh trắng đen.</p>
<h2>Picture Style có ảnh hưởng ảnh RAW không?</h2>
<ul>
<li><b>Picture Style không thay đổi dữ liệu gốc của cảm biến</b>, nhất là khi chụp RAW. Nó chỉ là cách máy "xử lý sẵn" màu sắc và độ nét.</li>
<li>Với ảnh JPEG, Picture Style được "nướng" luôn vào ảnh. Người mới hay bỏ qua phần này nên ảnh JPEG trông nhạt hoặc không đúng ý.</li>
<li>Với ảnh RAW, phần mềm của Canon (Digital Photo Professional) đọc được Picture Style đã chọn; phần mềm khác thì không nhất thiết hiển thị giống hệt trên máy.</li>
</ul>
<p>Chọn đúng Picture Style giúp <b>tiết kiệm thời gian hậu kỳ và định hình phong cách</b> ngay từ lúc chụp. Nhưng nếu phụ thuộc quá nhiều vào nó, người chụp sẽ mất đi sự linh hoạt khi xử lý ảnh sau này.</p>
<h2>Ý kiến của A Chề: người mới nên chỉnh thế nào?</h2>
<ul>
<li><b>Chụp JPEG nên quan tâm Picture Style nhiều hơn chụp RAW.</b></li>
<li>Standard dễ dùng nhưng không phải lúc nào cũng đẹp nhất.</li>
<li>Portrait rất hữu ích khi chụp người vì da mềm hơn.</li>
<li>Neutral hợp với người thích hậu kỳ.</li>
<li>Đừng lạm dụng Sharpness trong máy, dễ làm ảnh bị gắt.</li>
<li>Nên tự chỉnh Custom (User Defined) để tạo màu riêng cho bản thân.</li>
</ul>
<p>Picture Style là một phần của màu ảnh, đọc thêm <a href="/bai-viet/mau-anh-la-gi">màu ảnh là gì</a>. Nếu ảnh chụp xong vẫn chưa ưng màu, thử <a href="/chinh-mau">web chỉnh màu miễn phí</a> của A Chề: tải ảnh lên, chọn tông màu mẫu là xong.</p>
<p>Đang tìm máy Canon cũ để tập chụp? Xem máy đang có ở <a href="/hang-con">Hàng còn</a> hoặc nhờ A Chề chọn giúp qua trang <a href="/tu-van">tư vấn chọn máy</a>. Ghé 65/12 Trần Văn Dư, P.13, Tân Bình để test máy miễn phí; máy mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Picture Style trên máy ảnh Canon là gì?', 'Picture Style là bộ thiết lập màu sắc và độ nét của ảnh trên máy Canon, gồm các profile như Standard, Portrait, Landscape, Neutral, Faithful, Monochrome; mỗi profile chỉnh được Sharpness, Contrast, Saturation và Color tone.'),
            ('Chụp RAW có cần chỉnh Picture Style không?', 'Picture Style không thay đổi dữ liệu gốc của cảm biến khi chụp RAW, nó ảnh hưởng trực tiếp đến ảnh JPEG. Vì vậy chụp JPEG nên quan tâm Picture Style nhiều hơn chụp RAW.'),
            ('Người mới nên chọn Picture Style nào?', 'Standard dễ dùng cho hầu hết cảnh, Portrait hợp chụp người vì da mềm hơn, Neutral hợp người thích hậu kỳ. Không nên tăng Sharpness quá tay vì dễ làm ảnh bị gắt.'),
        ],
    ),
    dict(
        slug='iso-la-gi-chup-thieu-sang',
        title='ISO là gì? Chỉnh ISO bao nhiêu khi chụp thiếu sáng?',
        desc='ISO máy ảnh là gì, ISO cao có làm ảnh nhiễu (noise) không? Cách chọn ISO khi chụp đêm, trong nhà, và cân bằng ISO – tốc độ – khẩu độ cho người mới. A Chề Camera.',
        date='2026-12-31', ig='https://www.instagram.com/ache.canonlibrary/p/Dbao9x9knjr/',
        hero_kw=['canon 6d', 'canon 5d mark iii'], rel_kw=['canon 6d', 'canon 5d mark iii', 'lens canon ef 50mm f/1.4', 'lens sigma 30mm f/1.4'],
        answer='<b>ISO</b> là độ nhạy sáng của cảm biến: tăng ISO thì ảnh sáng hơn nhưng <b>nhiễu (noise)</b> nhiều hơn và mất chi tiết. ISO thấp (100–200) cho ảnh sạch; ISO cao (từ khoảng 1600) sáng hơn nhưng dễ nhiễu. Khi chụp thiếu sáng, A Chề khuyên <b>giữ ISO thấp nhất có thể</b>, mở khẩu lớn và hạ tốc độ trước, chỉ tăng ISO khi cần để ảnh không bị rung, nhoè.',
        body='''
<h2>ISO là gì?</h2>
<ul>
<li><b>ISO là độ nhạy sáng của cảm biến.</b></li>
<li><b>ISO thấp (100–200):</b> ảnh sạch, ít nhiễu.</li>
<li><b>ISO cao (1600 trở lên):</b> ảnh sáng hơn nhưng dễ nhiễu.</li>
<li>Tăng ISO giúp chụp được trong môi trường thiếu sáng.</li>
<li>ISO ảnh hưởng trực tiếp đến <b>độ chi tiết và màu sắc</b> của ảnh.</li>
<li>Mỗi dòng máy có giới hạn ISO "dùng được" khác nhau.</li>
</ul>
<h2>Hiểu sâu về ISO</h2>
<ul>
<li><b>ISO không tạo ra ánh sáng</b>, mà chỉ khuếch đại tín hiệu ánh sáng có sẵn.</li>
<li>Khi tăng ISO, ảnh sáng hơn nhưng đồng thời xuất hiện <b>nhiễu (noise)</b>, làm giảm chi tiết và độ trong của ảnh.</li>
<li>Người mới thường lạm dụng ISO để cứu sáng, khiến <b>ảnh bị bệt và mất chất lượng</b>.</li>
<li>Khả năng chụp thiếu sáng tốt không chỉ đến từ ISO, mà còn phụ thuộc vào <b>khẩu độ, tốc độ màn trập</b> và kỹ năng kiểm soát ánh sáng.</li>
</ul>
<h2>Chụp thiếu sáng nên chỉnh ISO thế nào?</h2>
<ul>
<li><b>Giữ ISO thấp nhất có thể</b> trong từng điều kiện.</li>
<li>Mở khẩu lớn trước: <b>lens khẩu lớn</b> (f/1.4, f/1.8) giúp giảm phụ thuộc vào ISO.</li>
<li>Hạ tốc độ màn trập tới mức tay còn giữ được máy không rung.</li>
<li>Chỉ tăng ISO khi khẩu và tốc độ đã hết đường. <b>Ảnh có chút noise vẫn chấp nhận được, còn hơn ảnh bị rung hoặc out nét.</b></li>
<li>Tập đánh đổi giữa <b>ISO – tốc độ – khẩu độ</b> thay vì chỉ tăng ISO.</li>
</ul>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>ISO là "cứu cánh", không phải lựa chọn ưu tiên đầu tiên.</li>
<li>Nên giữ ISO thấp nhất có thể trong từng điều kiện.</li>
<li>Noise chấp nhận được còn hơn ảnh bị rung hoặc out nét.</li>
<li><b>Hiểu giới hạn ISO của từng máy quan trọng hơn thông số tối đa.</b></li>
<li>Lens khẩu lớn giúp giảm phụ thuộc vào ISO.</li>
<li>Người mới nên tập đánh đổi giữa ISO – tốc độ – khẩu thay vì chỉ tăng ISO.</li>
</ul>
<h2>Giới hạn ISO theo hãng của vài máy Canon</h2>
<ul>
<li><b>Canon 5D (Mark I):</b> ISO 100 – 1600, mở rộng 50 và 3200.</li>
<li><b>Canon 60D:</b> ISO 100 – 6400, mở rộng 12800.</li>
<li><b>Canon 6D:</b> ISO 100 – 25600, mở rộng 50 – 102400.</li>
</ul>
<p>Đây là dải ISO hãng công bố; mức ISO "dùng được" cho ảnh sạch thấp hơn nhiều và tuỳ người chấp nhận noise tới đâu. Muốn biết rõ, cách tốt nhất là ghé A Chề test máy ở ISO cao trước khi mua. Xem thêm <a href="/bai-viet/canon-6d-cu-co-dang-mua-khong">Canon 6D cũ có đáng mua không</a> và <a href="/bai-viet/lens-canon-ef-50mm-f1-4-usm-co-dang-mua">lens 50mm f/1.4 USM</a>.</p>
<p>Xem máy và lens đang có ở <a href="/hang-con">Hàng còn</a>, hoặc nhờ A Chề chọn giúp qua trang <a href="/tu-van">tư vấn chọn máy</a>. Shop ở 65/12 Trần Văn Dư, P.13, Tân Bình; đồ mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('ISO trong máy ảnh là gì?', 'ISO là độ nhạy sáng của cảm biến. ISO không tạo ra ánh sáng mà chỉ khuếch đại tín hiệu ánh sáng có sẵn: tăng ISO thì ảnh sáng hơn nhưng nhiễu (noise) nhiều hơn và giảm chi tiết.'),
            ('Chụp thiếu sáng có nên tăng ISO thật cao không?', 'Không nên lạm dụng. Nên giữ ISO thấp nhất có thể, ưu tiên mở khẩu lớn và hạ tốc độ trước; chỉ tăng ISO khi cần, vì noise chấp nhận được còn hơn ảnh bị rung hoặc out nét.'),
            ('ISO bao nhiêu thì ảnh sạch?', 'ISO thấp (100–200) cho ảnh sạch, ít nhiễu; ISO cao từ khoảng 1600 trở lên sáng hơn nhưng dễ nhiễu. Mỗi dòng máy có giới hạn ISO dùng được khác nhau.'),
        ],
    ),
    dict(
        slug='canon-5d-mark-i-cu-co-dang-mua-khong',
        title='Canon 5D đời đầu (5D Mark I) cũ có đáng mua không?',
        desc='Canon 5D Mark I cũ có đáng mua? Thông số theo Canon: fullframe 12.8MP, ISO 100–1600, 9 điểm nét, 3 ảnh/giây, không quay video. Lỗi hay gặp, so với 5D Mark II.',
        date='2026-12-28', ig='https://www.instagram.com/ache.canonlibrary/p/DWQCOG6j9A2/',
        hero_kw=['canon 5d'], rel_kw=['canon 5d', 'canon 5d mark ii', 'canon 6d', 'lens canon ef 20-35mm', 'lens canon ef 28-105mm', 'lens canon ef 50mm f/1.4'],
        answer='<b>Canon 5D</b> đời đầu (hay gọi <b>5D Mark I</b>, ra mắt 2005) là cách rẻ nhất để có ảnh <b>fullframe</b> ngàm EF: cảm biến <b>Full Frame 12.8MP</b>, màn trập tới <b>1/8000 giây</b>. Đổi lại máy <b>không quay video</b>, <b>không có Live View</b>, ISO chỉ tới <b>1600</b> (mở rộng 3200) và chụp khoảng <b>3 ảnh/giây</b>, hợp người chụp chậm: chân dung, phong cảnh, đường phố ban ngày. Giá body tại A Chề hiện <b>{{GIA:5D:BODY}}</b>.',
        body='''
<h2>Canon 5D Mark I cũ giá bao nhiêu?</h2>
<p>Body Canon 5D đời đầu đang có tại A Chề: <b>{{GIA:5D:BODY}}</b>. Mỗi máy đều có ảnh thật và ghi rõ tình trạng ở trang <a href="/hang-con">Hàng còn</a>.</p>
<h2>Thông số chính của Canon 5D (Mark I)</h2>
<ul>
<li><b>Ra mắt:</b> công bố 22/8/2005, bán từ tháng 9/2005.</li>
<li><b>Cảm biến:</b> CMOS <b>Full Frame</b> 35.8 × 23.9 mm, <b>12.8 MP</b>, ảnh lớn nhất 4368 × 2912. Hệ số crop 1.0x.</li>
<li><b>Chip xử lý:</b> DIGIC II.</li>
<li><b>ISO:</b> 100 – 1600, mở rộng 50 và 3200.</li>
<li><b>Lấy nét:</b> 9 điểm, thêm 6 điểm hỗ trợ (ẩn).</li>
<li><b>Tốc độ màn trập:</b> 30 giây – 1/8000 giây, có Bulb; đồng bộ đèn 1/200 giây.</li>
<li><b>Chụp liên tiếp:</b> tối đa khoảng 3 ảnh/giây.</li>
<li><b>Màn hình:</b> 2.5 inch, khoảng 230.000 điểm, cố định, không cảm ứng. <b>Không có Live View.</b></li>
<li><b>Video:</b> không quay được video.</li>
<li><b>Đèn flash:</b> không có flash trong, gắn đèn ngoài qua hotshoe.</li>
<li><b>Ngàm:</b> Canon EF (không gắn được lens EF-S). <b>Thẻ nhớ:</b> CF (Type I / II).</li>
<li><b>Pin:</b> BP-511A (dùng được cả BP-511, BP-512, BP-514), khoảng 800 ảnh mỗi lần sạc ở 20°C.</li>
<li><b>Kích thước:</b> 152 × 113 × 75 mm; <b>trọng lượng:</b> khoảng 810 g (chỉ thân máy).</li>
<li><b>Kết nối:</b> USB 2.0, cổng remote N3; không HDMI, không cổng mic, không Wi-Fi.</li>
</ul>
<h2>5D đời đầu mạnh ở điểm nào?</h2>
<ul>
<li><b>Fullframe giá thấp nhất:</b> cùng tiêu cự, cùng khẩu độ thì xoá phông mạnh hơn máy crop; lens 20mm là góc rộng thật 20mm.</li>
<li><b>Màn trập 1/8000 giây:</b> mở khẩu lớn ngoài nắng vẫn chụp được, ít phải dùng kính ND.</li>
<li><b>Ngàm EF:</b> gắn được rất nhiều lens Canon EF cũ, từ lens fix 50mm tới lens zoom góc rộng.</li>
<li><b>Pin BP-511A</b> dùng chung với 20D, 30D, 40D, 50D, dễ tìm.</li>
</ul>
<h2>Điểm yếu cần biết trước khi mua</h2>
<ul>
<li><b>Không quay video, không Live View:</b> chỉ chụp ảnh qua kính ngắm.</li>
<li>ISO chỉ tới 1600 (mở rộng 3200): chụp tối trong nhà, tiệc đêm khó hơn các máy đời sau.</li>
<li>9 điểm lấy nét, chụp khoảng 3 ảnh/giây: không hợp thể thao, chủ thể chạy nhanh.</li>
<li>Màn hình 2.5 inch độ phân giải thấp, xem lại ảnh khó soi nét.</li>
<li>Dùng thẻ CF, phải có thẻ và đầu đọc riêng nếu đang dùng thẻ SD.</li>
<li>Chỉ gắn lens EF. Lens EF-S (18-55, 55-250…) của máy crop không gắn được.</li>
</ul>
<h2>5D Mark I hay 5D Mark II?</h2>
<ul>
<li><b>5D Mark I:</b> rẻ hơn, chỉ chụp ảnh, 12.8MP. Hợp người muốn thử fullframe với ngân sách thấp nhất.</li>
<li><b>5D Mark II:</b> 21,1MP, ISO tới 6400 (mở rộng 25600), màn 3 inch, có Live View và quay Full HD, pin LP-E6. Đáng thêm tiền nếu cần quay video hoặc chụp tối nhiều. Xem bài <a href="/bai-viet/canon-5d-mark-ii-cu-co-dang-mua">Canon 5D Mark II cũ có đáng mua không?</a></li>
<li>Cần máy fullframe nhẹ hơn, có Wi-Fi, chụp tối tốt: xem <a href="/bai-viet/canon-6d-cu-co-dang-mua-khong">Canon 6D</a>.</li>
</ul>
<p>Chưa chắc có cần fullframe không, đọc thêm <a href="/bai-viet/fullframe-co-giup-anh-dep-hon">Fullframe có giúp ảnh đẹp hơn không?</a></p>
<h2>Lỗi hay gặp khi mua 5D đời đầu cũ</h2>
<ul>
<li>Lỗi gương lật (mirror) bị bong, rơi.</li>
<li>Màn trập mòn sau thời gian dài sử dụng.</li>
<li>Khe thẻ CF tiếp xúc kém.</li>
<li>Màn hình LCD xuống màu.</li>
<li>Cao su grip bong tróc.</li>
<li>Pin BP-511A chai.</li>
<li>Bụi cảm biến.</li>
<li>Nút xoay sau mòn.</li>
</ul>
<p>Khi xem máy nên nhìn qua ngàm xem gương còn chắc, chụp thử nhiều tấm, chụp khẩu nhỏ (f/16) lên nền trời để soi bụi cảm biến, xoay thử các nút. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</p>
<h2>Lens nên dùng với 5D Mark I</h2>
<ul>
<li>Canon EF 50mm f/1.8 hoặc 50mm f/1.4: chân dung, xoá phông.</li>
<li>Canon EF 85mm f/1.8: chân dung chuyên dụng.</li>
<li>Canon EF 35mm f/2: chụp đời thường, đường phố.</li>
<li>Canon EF 24-70mm f/2.8L, EF 70-200mm f/2.8L: zoom chuyên nghiệp.</li>
<li>Tiết kiệm hơn: lens zoom EF đời cũ như 28-105mm, 28-80mm; góc rộng có <a href="/bai-viet/lens-canon-ef-20-35mm-co-dang-mua">EF 20-35mm f/3.5-4.5 USM</a>.</li>
</ul>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>5D đời đầu hợp người chỉ chụp ảnh, chụp chậm, muốn nếm ảnh fullframe với ít tiền nhất.</li>
<li>Cần quay video, chụp tối nhiều hoặc chụp chuyển động thì nên nâng lên 5D Mark II, 6D hoặc 5D Mark III.</li>
</ul>
<p>Nhờ A Chề chọn máy theo nhu cầu ở trang <a href="/tu-van">tư vấn chọn máy</a>, hoặc ghé 65/12 Trần Văn Dư, P.13, Tân Bình để cầm thử. Máy mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, ship COD toàn quốc. Xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Canon 5D đời đầu có quay video được không?', 'Không. Canon 5D (Mark I) chỉ chụp ảnh, không quay video và không có Live View. Cần quay video thì xem 5D Mark II hoặc 6D.'),
            ('Canon 5D Mark I có phải máy fullframe không?', 'Có. Máy dùng cảm biến CMOS Full Frame 35.8 × 23.9 mm, 12.8MP, hệ số crop 1.0x. Máy dùng ngàm EF nên không gắn được lens EF-S.'),
            ('Canon 5D dùng pin và thẻ nhớ gì?', 'Máy dùng pin BP-511A (dùng được cả BP-511, BP-512, BP-514), khoảng 800 ảnh mỗi lần sạc ở 20°C, và thẻ CF Type I hoặc II.'),
        ],
    ),
    dict(
        slug='lens-canon-ef-20-35mm-co-dang-mua',
        title='Lens Canon EF 20-35mm f/3.5-4.5 USM có đáng mua không?',
        desc='Lens góc rộng Canon EF 20-35mm f/3.5-4.5 USM: thông số theo Canon, gắn fullframe và crop ra tiêu cự bao nhiêu, hợp chụp gì, lỗi hay gặp khi mua cũ.',
        date='2026-12-28', ig='https://www.instagram.com/ache.canonlibrary/p/DdNi8koisj1/',
        hero_kw=['lens canon ef 20-35mm'], rel_kw=['lens canon ef 20-35mm', 'canon 5d', 'canon 6d', 'canon 5d mark ii', 'lens canon ef 28-105mm'],
        answer='<b>Canon EF 20-35mm f/3.5-4.5 USM</b> là lens zoom <b>góc rộng</b> ngàm EF ra mắt năm 1993, nặng khoảng <b>340 g</b>, lấy nét bằng motor <b>USM</b> và chỉnh nét tay được bất cứ lúc nào. Lens phát huy tốt nhất trên <b>máy fullframe</b> (5D, 6D, 5D Mark II…) để chụp phong cảnh, kiến trúc, nội thất. Gắn máy crop 1.6x thì góc nhìn tương đương khoảng <b>32–56mm</b>, không còn là góc rộng.',
        body='''
<h2>Thông số Canon EF 20-35mm f/3.5-4.5 USM</h2>
<ul>
<li><b>Ra mắt:</b> tháng 3/1993 (theo Canon Camera Museum).</li>
<li><b>Ngàm:</b> Canon EF, gắn được máy <b>Full Frame và APS-C</b>.</li>
<li><b>Tiêu cự:</b> 20-35mm; trên máy crop 1.6x tương đương khoảng <b>32–56mm</b>.</li>
<li><b>Khẩu độ:</b> tối đa f/3.5–4.5, nhỏ nhất f/22–27.</li>
<li><b>Cấu trúc:</b> 12 thấu kính / 11 nhóm.</li>
<li><b>Số lá khẩu:</b> 5.</li>
<li><b>Lấy nét gần nhất:</b> 0.34 m; độ phóng đại tối đa 0.13x.</li>
<li><b>Lấy nét:</b> motor USM, lấy nét trong (inner focusing), chỉnh nét tay toàn thời gian.</li>
<li><b>Chống rung:</b> không có.</li>
<li><b>Filter:</b> 77 mm.</li>
<li><b>Kích thước:</b> 83.5 × 68.9 mm; <b>trọng lượng:</b> khoảng 340 g.</li>
</ul>
<h2>Lens 20-35 hợp chụp gì?</h2>
<ul>
<li>Phong cảnh rộng, bầu trời, biển, núi.</li>
<li>Kiến trúc, nhà cửa, nội thất phòng nhỏ.</li>
<li>Đường phố, du lịch cần lấy nhiều khung cảnh.</li>
<li>Ảnh nhóm đông người trong không gian hẹp.</li>
</ul>
<h2>Gắn máy fullframe hay máy crop?</h2>
<ul>
<li><b>Máy fullframe</b> (5D, 5D Mark II, 6D, 5D Mark III): giữ đúng góc rộng 20mm, đây là cách dùng đúng của lens này.</li>
<li><b>Máy crop 1.6x</b> (60D, 7D, 700D…): góc nhìn tương đương khoảng 32–56mm, giống một lens tiêu chuẩn chứ không còn góc rộng. Muốn góc rộng trên máy crop nên tìm lens góc rộng dành cho crop.</li>
<li>Giải thích cách nhân tiêu cự ở bài <a href="/bai-viet/lens-fullframe-gan-may-crop-nhan-tieu-cu">Lens fullframe gắn máy crop được không?</a></li>
</ul>
<h2>Lưu ý khi dùng</h2>
<ul>
<li>Khẩu độ f/3.5–4.5, không có chống rung: chụp trong nhà tối cần tăng ISO hoặc dùng chân máy.</li>
<li>Filter 77 mm khá lớn, kính lọc (CPL, ND) cho lens này giá cao hơn filter nhỏ.</li>
<li>Góc rộng dễ làm méo đường thẳng ở mép ảnh nếu nghiêng máy; chụp kiến trúc nên giữ máy thẳng.</li>
</ul>
<h2>Lỗi hay gặp khi mua 20-35 cũ</h2>
<ul>
<li>Mòn vòng zoom sau thời gian dài sử dụng.</li>
<li>Bụi, mốc vào bên trong lens.</li>
<li>Khi thử nên zoom hết dải 20 → 35mm, lấy nét gần xa nhiều lần, soi kính bằng đèn pin xem có mốc, bụi, trầy. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</li>
</ul>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>Đây là lens góc rộng ngàm EF gọn nhẹ, hợp ghép với máy fullframe đời cũ như <a href="/bai-viet/canon-5d-mark-i-cu-co-dang-mua-khong">Canon 5D</a>, 5D Mark II, 6D để chụp phong cảnh, kiến trúc.</li>
<li>Dùng máy crop thì lens này giống lens tiêu chuẩn hơn là góc rộng, nên cân nhắc trước khi mua.</li>
</ul>
<p>Lens 20-35 và các máy fullframe đang bán ở bên dưới. Cần tư vấn ghép lens với máy, nhắn A Chề qua trang <a href="/tu-van">tư vấn</a> hoặc ghé 65/12 Trần Văn Dư, P.13, Tân Bình để gắn thử. Đồ mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Lens Canon EF 20-35mm có gắn được máy crop không?', 'Được. Lens ngàm EF gắn được cả máy fullframe và máy crop APS-C, nhưng trên máy crop 1.6x góc nhìn tương đương khoảng 32–56mm, không còn là góc rộng.'),
            ('Lens EF 20-35mm f/3.5-4.5 USM có chống rung không?', 'Không. Lens không có chống rung; chụp trong nhà tối nên tăng ISO hoặc dùng chân máy.'),
            ('Lens 20-35 dùng filter cỡ nào?', 'Lens dùng filter 77 mm.'),
        ],
    ),
    dict(
        slug='canon-6d-cu-co-dang-mua-khong',
        title='Canon 6D cũ có đáng mua không?',
        desc='Canon 6D cũ có đáng mua? Thông số chuẩn: fullframe 20.2MP, ISO tới 25600, Wi-Fi và GPS, pin khoảng 1090 ảnh, nặng 770 g. Điểm yếu, so với 5D Mark II, 5D Mark III.',
        date='2026-12-24', ig='https://www.instagram.com/ache.canonlibrary/p/DaH-inUIH51/',
        hero_kw=['canon 6d'], rel_kw=['canon 6d', 'canon 5d mark ii', 'canon 5d mark iii', 'lens canon ef 50mm f/1.4', 'lens canon ef 28-105mm'],
        answer='<b>Canon 6D</b> là máy <b>fullframe</b> gọn nhẹ, đáng mua cho người muốn lên fullframe với chi phí vừa phải: cảm biến <b>20.2MP</b>, ISO chuẩn <b>100 – 25600</b>, điểm lấy nét giữa nhạy tới <b>-3 EV</b> nên chụp thiếu sáng tốt, có sẵn <b>Wi-Fi và GPS</b>, nặng khoảng <b>770 g</b> kèm pin. Đổi lại máy chỉ có <b>11 điểm lấy nét</b> (chỉ điểm giữa cross-type) và chụp khoảng <b>4,5 ảnh/giây</b>, hợp chân dung, phong cảnh, sự kiện, du lịch hơn thể thao. Giá body tại A Chề hiện <b>{{GIA:6D:BODY}}</b>.',
        body='''
<h2>Canon 6D cũ giá bao nhiêu?</h2>
<p>Body Canon 6D đang có tại A Chề: <b>{{GIA:6D:BODY}}</b>. Mỗi máy đều có ảnh thật và ghi rõ tình trạng ở trang <a href="/hang-con">Hàng còn</a>.</p>
<h2>Thông số chính của Canon 6D</h2>
<ul>
<li><b>Ra mắt:</b> 17/9/2012.</li>
<li><b>Cảm biến:</b> CMOS <b>Full Frame</b> khoảng 36 × 24 mm, <b>20.2 MP</b>, ảnh lớn nhất 5472 × 3648. Hệ số crop 1.0x.</li>
<li><b>Chip xử lý:</b> DIGIC 5+.</li>
<li><b>ISO:</b> 100 – 25600, mở rộng 50 đến 102400.</li>
<li><b>Lấy nét qua kính ngắm:</b> 11 điểm, chỉ điểm giữa là cross-type; điểm giữa nhạy tới -3 EV.</li>
<li><b>Tốc độ màn trập:</b> 30 giây – 1/4000 giây; đồng bộ đèn 1/180 giây.</li>
<li><b>Chụp liên tiếp:</b> khoảng 4,5 ảnh/giây.</li>
<li><b>Màn hình:</b> 3 inch, khoảng 1,04 triệu điểm, <b>cố định</b>, không cảm ứng.</li>
<li><b>Video:</b> Full HD 1920 × 1080 (30p/25p/24p), định dạng MOV (H.264); có cổng mic 3.5mm, mic trong thu mono; không có cổng tai nghe.</li>
<li><b>Đèn flash:</b> không có flash trong, chỉ có hotshoe gắn đèn ngoài.</li>
<li><b>Kết nối:</b> <b>Wi-Fi và GPS tích hợp</b>, USB 2.0, Mini HDMI, cổng remote (RC-6 hồng ngoại).</li>
<li><b>Ngàm:</b> Canon EF (không gắn được lens EF-S). <b>Thẻ nhớ:</b> 1 khe SD / SDHC / SDXC.</li>
<li><b>Pin:</b> LP-E6, khoảng 1090 ảnh (chuẩn CIPA).</li>
<li><b>Trọng lượng:</b> khoảng 770 g kèm pin; kích thước khoảng 145 × 111 × 71 mm.</li>
</ul>
<h2>Vì sao 6D được nhiều người chọn để lên fullframe?</h2>
<ul>
<li><b>Fullframe gọn nhẹ:</b> khoảng 770 g kèm pin, nhẹ hơn các máy dòng 5D.</li>
<li><b>Chụp thiếu sáng tốt:</b> ISO chuẩn tới 25600, điểm lấy nét giữa bắt được cả chỗ rất tối (-3 EV), hợp chụp tiệc, đám cưới, đường phố ban đêm.</li>
<li><b>Có Wi-Fi:</b> chuyển ảnh sang điện thoại, điều khiển chụp từ xa bằng app. <b>Có GPS</b> ghi vị trí ảnh khi đi du lịch.</li>
<li><b>Dùng thẻ SD</b> phổ biến và <b>pin LP-E6</b> chung với 5D Mark II, 5D Mark III, 60D, 70D, 7D.</li>
<li><b>Ngàm EF:</b> dùng được rất nhiều lens Canon EF cũ, từ lens fix 50mm tới lens zoom.</li>
</ul>
<h2>Điểm yếu cần biết trước khi mua</h2>
<ul>
<li>Chỉ 11 điểm lấy nét, chỉ điểm giữa cross-type; bám nét chủ thể chạy nhanh kém.</li>
<li>Chụp liên tiếp khoảng 4,5 ảnh/giây, không hợp thể thao, chim bay.</li>
<li>Màn trập tối đa 1/4000 giây, đồng bộ đèn 1/180 giây.</li>
<li>Màn hình cố định, không cảm ứng; lấy nét khi quay video chậm (chưa có Dual Pixel AF).</li>
<li>Chỉ 1 khe thẻ, không có flash trong.</li>
<li><b>Không gắn được lens EF-S</b> (lens kit 18-55, 55-250…). Lens dùng cho máy crop phải đổi sang lens EF.</li>
</ul>
<h2>6D, 5D Mark II hay 5D Mark III?</h2>
<ul>
<li><b>5D Mark II:</b> 21,1MP, 9 điểm lấy nét, khoảng 3,9 ảnh/giây, màn trập 1/8000, dùng thẻ CF, không Wi-Fi. Rẻ hơn, hợp chụp chậm rãi. Xem bài <a href="/bai-viet/canon-5d-mark-ii-cu-co-dang-mua">5D Mark II cũ có đáng mua</a>.</li>
<li><b>6D:</b> 20.2MP, nhẹ hơn, ISO cao tốt hơn 5D Mark II, có Wi-Fi và GPS, dùng thẻ SD.</li>
<li><b>5D Mark III:</b> 22.3MP, 61 điểm lấy nét, khoảng 6 ảnh/giây, màn trập 1/8000, 2 khe thẻ CF + SD. Hợp người chụp sự kiện, thể thao, cần lấy nét mạnh; giá cao hơn và nặng hơn.</li>
</ul>
<h2>Lỗi hay gặp khi mua 6D cũ</h2>
<p>Theo kinh nghiệm A Chề, máy 6D đã qua sử dụng hay gặp:</p>
<ul>
<li>Cao su grip bong sau thời gian dài.</li>
<li>Pin LP-E6 chai.</li>
<li>Bụi cảm biến.</li>
<li>Nút joystick (đa hướng) mòn, bánh xe xoay sau mòn.</li>
<li>Khe thẻ SD tiếp xúc kém, cổng HDMI lỏng.</li>
<li>Màn hình trầy xước.</li>
</ul>
<p>Khi thử máy nên chụp vài tấm khẩu nhỏ (f/16) lên trời hoặc tường trắng để xem bụi cảm biến, bấm hết các nút và thử kết nối Wi-Fi. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</p>
<h2>Lens nên dùng với 6D</h2>
<ul>
<li>Canon EF 50mm f/1.8 hoặc f/1.4: chân dung, xoá phông, chụp tối.</li>
<li>Canon EF 85mm f/1.8: chân dung.</li>
<li>Canon EF 35mm f/2: đường phố, đời thường.</li>
<li>Canon EF 24-70mm f/2.8L: zoom đa dụng cho sự kiện.</li>
<li>Canon EF 70-200mm: chụp xa, chân dung nén hậu cảnh.</li>
</ul>
<p>Đang phân vân có nên lên fullframe không? Đọc thêm <a href="/bai-viet/fullframe-co-giup-anh-dep-hon">Fullframe có giúp ảnh đẹp hơn?</a> và <a href="/bai-viet/lens-va-body-cai-nao-quan-trong-hon">Lens và body: cái nào quan trọng hơn?</a></p>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>6D là lựa chọn dễ chịu để bước lên fullframe: nhẹ, chụp tối tốt, có Wi-Fi.</li>
<li>Hợp người chụp chân dung, phong cảnh, du lịch, tiệc tùng. Chụp thể thao nhiều thì nên xem 5D Mark III hoặc 7D.</li>
<li>Nhớ tính thêm tiền lens EF nếu đang dùng lens EF-S của máy crop.</li>
</ul>
<p>Xem giá và tình trạng từng máy 6D ở mục <a href="/hang-con">Hàng còn</a>, hoặc nhờ A Chề chọn giúp qua trang <a href="/tu-van">tư vấn chọn máy</a>. Ghé shop ở 65/12 Trần Văn Dư, P.13, Tân Bình để cầm thử. Máy mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Canon 6D có hợp cho người mới không?', 'Hợp nếu muốn lên fullframe: 6D nhẹ khoảng 770 g, chụp thiếu sáng tốt (ISO chuẩn tới 25600, điểm lấy nét giữa nhạy tới -3 EV) và có Wi-Fi. Điểm yếu là chỉ 11 điểm lấy nét và khoảng 4,5 ảnh/giây, không hợp chụp thể thao.'),
            ('Canon 6D có gắn được lens EF-S không?', 'Không. 6D là máy fullframe ngàm EF, chỉ gắn được lens EF. Lens EF-S như kit 18-55 hay 55-250 chỉ dùng cho máy crop.'),
            ('Nên mua Canon 6D hay 5D Mark II?', '6D nhẹ hơn, ISO cao tốt hơn, có Wi-Fi, GPS và dùng thẻ SD. 5D Mark II có 21,1MP, màn trập 1/8000 giây, dùng thẻ CF và thường rẻ hơn. Chụp tối, đi du lịch nhiều thì chọn 6D.'),
        ],
    ),
    dict(
        slug='lens-canon-ef-s-55-250mm-is-co-tot-khong',
        title='Lens Canon 55-250mm IS có tốt không?',
        desc='Lens tele Canon EF-S 55-250mm f/4-5.6 IS: thông số chuẩn theo Canon, chống rung 4 stop, chỉ dùng cho máy crop, hợp chụp gì, lỗi hay gặp khi mua cũ.',
        date='2026-12-24', ig='https://www.instagram.com/ache.canonlibrary/p/DZ4yv-AAQJz/',
        hero_kw=['lens canon ef-s 55-250mm f/4-5.6 is'], rel_kw=['lens canon ef-s 55-250mm f/4-5.6 is', 'lens canon ef 55-200', 'canon 60d', 'canon 700d', 'canon 7d'],
        answer='<b>Canon EF-S 55-250mm f/4-5.6 IS</b> là lens tele zoom có <b>chống rung IS khoảng 4 stop</b>, nặng khoảng <b>390 g</b>, gắn trên máy crop cho góc nhìn tương đương khoảng <b>88-400mm</b>. Lens ngàm EF-S nên <b>chỉ dùng cho máy crop APS-C</b> (600D, 700D, 60D, 7D…), không gắn được máy fullframe. Hợp người mới cần lens chụp xa giá mềm, dễ chụp tay nhờ chống rung.',
        body='''
<h2>Thông số Canon EF-S 55-250mm f/4-5.6 IS</h2>
<ul>
<li><b>Ra mắt:</b> năm 2007 (bản đầu tiên, trước các bản IS II và IS STM).</li>
<li><b>Ngàm:</b> Canon EF-S, <b>chỉ dùng cho máy APS-C</b>.</li>
<li><b>Tiêu cự:</b> 55-250mm; trên máy crop 1.6x tương đương khoảng <b>88-400mm</b>.</li>
<li><b>Khẩu độ:</b> tối đa f/4–5.6, nhỏ nhất f/22–32.</li>
<li><b>Cấu trúc:</b> 12 thấu kính / 10 nhóm, có 1 thấu kính UD giảm viền tím ở dải tele.</li>
<li><b>Số lá khẩu:</b> 7 (khẩu tròn).</li>
<li><b>Lấy nét gần nhất:</b> 1.1 m; độ phóng đại tối đa 0.31x.</li>
<li><b>Chống rung:</b> IS, khoảng 4 stop theo Canon.</li>
<li><b>Motor lấy nét:</b> motor micro (không phải USM), không có lấy nét tay toàn thời gian.</li>
<li><b>Filter:</b> 58 mm.</li>
<li><b>Kích thước:</b> khoảng 70 × 108 mm; <b>trọng lượng:</b> khoảng 390 g.</li>
<li><b>Zoom:</b> ống kính thò ra khi zoom.</li>
</ul>
<h2>Lens 55-250 IS hợp chụp gì?</h2>
<ul>
<li>Chân dung xa, tách nền nhờ tiêu cự dài.</li>
<li>Động vật, thú cưng, chim ở khoảng cách vừa.</li>
<li>Thể thao cơ bản, sự kiện ngoài trời đủ sáng.</li>
<li>Phong cảnh xa, chụp nén hậu cảnh.</li>
</ul>
<h2>Ưu và nhược điểm</h2>
<ul>
<li><b>Có chống rung IS khoảng 4 stop:</b> chụp tay ở tiêu cự dài dễ hơn nhiều so với lens tele không chống rung.</li>
<li><b>Dài tới 250mm</b> mà chỉ khoảng 390 g, dễ mang theo đi chơi.</li>
<li><b>Khẩu độ f/4–5.6:</b> chụp trong nhà tối sẽ khó; hợp nhất khi ngoài trời. Chống rung chỉ giảm rung tay, không làm đứng chủ thể đang chạy.</li>
<li>Motor micro lấy nét có tiếng kêu và không nhanh bằng lens USM; không chỉnh nét tay khi đang ở chế độ AF.</li>
</ul>
<h2>55-250 IS hay 55-200?</h2>
<ul>
<li><b>EF-S 55-250 IS:</b> có chống rung, dài hơn, nhưng <b>chỉ gắn máy crop</b>.</li>
<li><b>EF 55-200 II USM:</b> ngàm EF nên gắn được cả fullframe lẫn crop, nhẹ hơn (khoảng 310 g), nhưng không chống rung. Xem bài <a href="/bai-viet/lens-canon-ef-55-200mm-co-nen-mua">Lens Canon EF 55-200mm có nên mua</a>.</li>
<li>Dùng máy crop và hay chụp tay → 55-250 IS dễ dùng hơn. Có hoặc sắp lên fullframe → 55-200.</li>
</ul>
<h2>Lỗi hay gặp khi mua 55-250 IS cũ</h2>
<ul>
<li>Theo kinh nghiệm A Chề: <b>motor AF yếu hoặc kẹt</b> sau thời gian dài sử dụng.</li>
<li>Khi thử nên zoom hết dải 55 → 250, lấy nét gần xa nhiều lần, nghe tiếng motor; bật chống rung, nhìn qua kính ngắm ở 250mm xem hình có đứng lại không.</li>
<li>Soi kính xem có mốc, bụi, trầy. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</li>
</ul>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>Đây là lens tele dễ dùng nhất cho người mới cầm máy crop nhờ có chống rung.</li>
<li>Muốn biết vì sao 250mm trên máy crop lại thành khoảng 400mm, đọc bài <a href="/bai-viet/lens-fullframe-gan-may-crop-nhan-tieu-cu">Lens fullframe gắn máy crop: nhân tiêu cự</a>.</li>
</ul>
<p>Lens 55-250 IS và các lens tele khác đang bán ở bên dưới. Cần tư vấn ghép lens với máy, nhắn A Chề qua trang <a href="/tu-van">tư vấn</a> hoặc ghé 65/12 Trần Văn Dư, P.13, Tân Bình để gắn thử. Đồ mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Lens Canon EF-S 55-250mm IS có dùng cho máy fullframe được không?', 'Không. Đây là lens ngàm EF-S, chỉ dùng cho máy crop APS-C như 600D, 700D, 60D, 7D. Máy fullframe như 6D, 5D Mark II cần lens ngàm EF.'),
            ('Lens 55-250 IS có chống rung không?', 'Có. Lens có chống rung IS, khoảng 4 stop theo Canon, giúp chụp tay ở tiêu cự dài dễ hơn.'),
            ('Lens 55-250mm trên máy crop tương đương bao nhiêu?', 'Trên máy crop 1.6x của Canon, 55-250mm cho góc nhìn tương đương khoảng 88-400mm.'),
        ],
    ),
    dict(
        slug='canon-600d-co-dang-mua-khong',
        title='Canon 600D cũ có đáng mua không? Có hợp người mới?',
        desc='Canon 600D cũ có đáng mua cho người mới? Thông số chuẩn theo Canon: 18MP, màn hình lật xoay, quay Full HD, cổng mic. So với 700D, 60D và lỗi hay gặp khi mua cũ.',
        date='2026-12-21', ig='https://www.instagram.com/ache.canonlibrary/p/DWHDy3fjnId/',
        hero_kw=['canon 600d', 'canon 700d'], rel_kw=['canon 600d', 'canon 700d', 'canon 60d', 'lens canon ef-s 55-250mm', 'lens canon ef 50mm f/1.4'],
        answer='<b>Canon 600D</b> vẫn là máy DSLR cũ hợp cho <b>người mới</b>: cảm biến crop APS-C <b>18MP</b>, màn hình <b>3 inch lật xoay</b>, quay <b>Full HD 1080p</b>, có <b>cổng mic 3.5mm</b>, thân máy chỉ khoảng <b>570 g</b> kèm pin. Đổi lại máy chỉ có <b>9 điểm lấy nét</b> (1 điểm giữa cross-type) và chụp liên tiếp khoảng <b>3,7 ảnh/giây</b>, hợp chụp đời thường, chân dung, du lịch hơn là thể thao. Giá body tại A Chề hiện <b>{{GIA:600D:BODY}}</b>.',
        body='''
<h2>Canon 600D cũ giá bao nhiêu?</h2>
<p>Body Canon 600D đang có tại A Chề: <b>{{GIA:600D:BODY}}</b>. Mỗi máy đều có ảnh thật và ghi rõ tình trạng (màn hình, cao su, ngoại hình) ở trang <a href="/hang-con">Hàng còn</a>.</p>
<h2>Thông số chính của Canon 600D</h2>
<ul>
<li><b>Tên khác:</b> EOS Rebel T3i (thị trường Mỹ), EOS Kiss X5 (Nhật).</li>
<li><b>Ra mắt:</b> 7/2/2011.</li>
<li><b>Cảm biến:</b> CMOS APS-C khoảng 22.3 × 14.9 mm, <b>18 MP</b>, ảnh lớn nhất 5184 × 3456. Hệ số crop 1.6x.</li>
<li><b>Chip xử lý:</b> DIGIC 4.</li>
<li><b>ISO:</b> 100 – 6400, mở rộng đến 12800.</li>
<li><b>Lấy nét qua kính ngắm:</b> 9 điểm, điểm giữa cross-type. Có nhận diện khuôn mặt khi chụp bằng màn hình (Live View).</li>
<li><b>Tốc độ màn trập:</b> 30 giây – 1/4000 giây; đồng bộ đèn 1/200 giây.</li>
<li><b>Chụp liên tiếp:</b> khoảng 3,7 ảnh/giây.</li>
<li><b>Màn hình:</b> 3 inch, khoảng 1,04 triệu điểm, <b>lật xoay</b>, không cảm ứng.</li>
<li><b>Video:</b> Full HD 1920 × 1080 (30p/25p/24p), định dạng MOV (H.264); có cổng mic 3.5mm, mic trong thu mono.</li>
<li><b>Đèn flash:</b> có flash trong (GN khoảng 13 ở ISO 100) và hotshoe gắn đèn ngoài.</li>
<li><b>Ngàm:</b> Canon EF / EF-S (gắn được cả lens crop lẫn lens fullframe). <b>Thẻ nhớ:</b> SD / SDHC / SDXC.</li>
<li><b>Cổng:</b> USB 2.0, Mini HDMI. Không có Wi-Fi.</li>
<li><b>Pin:</b> LP-E8, khoảng 440 ảnh qua kính ngắm (chuẩn CIPA).</li>
<li><b>Trọng lượng:</b> khoảng 570 g kèm pin và thẻ; kích thước khoảng 133 × 100 × 80 mm.</li>
</ul>
<h2>Vì sao 600D hợp người mới?</h2>
<ul>
<li><b>Màn hình lật xoay:</b> chụp góc thấp, góc cao, tự quay mình dễ hơn hẳn màn cố định.</li>
<li><b>Nhẹ, gọn:</b> khoảng 570 g kèm pin, đeo đi chơi cả ngày không mỏi.</li>
<li><b>Dùng thẻ SD</b> phổ biến, không phải mua thẻ CF như các máy đời cũ.</li>
<li><b>Có cổng mic và quay Full HD:</b> quay vlog, quay sản phẩm đơn giản được.</li>
<li><b>Ngàm EF / EF-S:</b> gắn được rất nhiều lens Canon cũ giá mềm, từ lens kit 18-55 tới lens fix 50mm.</li>
</ul>
<h2>Điểm yếu cần biết trước khi mua</h2>
<ul>
<li>Chỉ 9 điểm lấy nét, chỉ điểm giữa là cross-type; chụp chủ thể chạy nhanh khó bám.</li>
<li>Chụp liên tiếp khoảng 3,7 ảnh/giây, chậm cho thể thao.</li>
<li>Lấy nét khi quay video và Live View chậm (chưa có Dual Pixel AF như 70D trở lên).</li>
<li>Màn trập tối đa 1/4000 giây, chụp mở khẩu lớn ngoài nắng gắt đôi khi bị cháy sáng.</li>
<li>Màn hình không cảm ứng, không Wi-Fi.</li>
</ul>
<h2>600D, 700D hay 60D?</h2>
<ul>
<li><b>600D:</b> 18MP, 9 điểm (1 cross-type), 3,7 ảnh/giây, màn lật xoay, pin LP-E8. Rẻ nhất trong ba máy.</li>
<li><b>700D:</b> cùng 18MP nhưng chip DIGIC 5, 9 điểm đều cross-type, khoảng 5 ảnh/giây, màn hình <b>cảm ứng</b> lật xoay. Xem bài <a href="/bai-viet/canon-700d-cu-gia-bao-nhieu-co-dang-mua">Canon 700D cũ</a>.</li>
<li><b>60D:</b> cùng 18MP, 9 điểm đều cross-type, khoảng 5,3 ảnh/giây, màn trập 1/8000 giây, có màn hình phụ trên đỉnh, pin LP-E6 bền hơn; thân to và nặng hơn. Xem bài <a href="/bai-viet/canon-60d-co-dang-mua-khong">Canon 60D có đáng mua không</a>.</li>
</ul>
<p>Muốn hiểu thứ tự dòng 2 số, 3 số, 4 số của Canon, đọc bài <a href="/bai-viet/canon-d-map-cac-dong-may-anh-canon-dslr">Canon D Map</a>.</p>
<h2>Lỗi hay gặp khi mua 600D cũ</h2>
<p>Theo kinh nghiệm A Chề kiểm máy, 600D đời này hay gặp:</p>
<ul>
<li>Màn hình tối hoặc ám màu; bản lề màn hình lật bị lỏng.</li>
<li>Cao su grip bong.</li>
<li>Pin LP-E8 chai.</li>
<li>Bụi cảm biến.</li>
<li>Nút xoay chế độ mòn.</li>
<li>Flash bật lên bị kẹt.</li>
<li>Khe thẻ SD tiếp xúc kém.</li>
<li>Màn trập mòn sau thời gian dài sử dụng.</li>
</ul>
<p>Khi xem máy nên lật xoay màn hình nhiều góc, bật flash, chụp thử vài chục tấm. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</p>
<h2>Lens nên dùng với 600D</h2>
<ul>
<li>Canon EF-S 18-55mm IS: lens kit, đa dụng cho người mới.</li>
<li>Canon EF 50mm f/1.8 hoặc <a href="/bai-viet/lens-canon-ef-50mm-f1-4-usm-co-dang-mua">EF 50mm f/1.4 USM</a>: chụp chân dung xoá phông.</li>
<li>Canon EF-S 24mm f/2.8 STM: gọn nhẹ, chụp đường phố.</li>
<li>Canon EF-S 55-250mm IS: lens tele có chống rung.</li>
<li>Tamron 17-50mm f/2.8: zoom khẩu lớn, chụp thiếu sáng tốt hơn lens kit.</li>
</ul>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>600D hợp người mới muốn một chiếc DSLR nhẹ, có màn lật, chủ yếu chụp đời thường, chân dung, du lịch.</li>
<li>Cần màn cảm ứng và lấy nét nhanh hơn thì lên 700D; cần thân máy chắc, pin trâu thì chọn 60D.</li>
<li>Mua cũ nên ưu tiên máy màn hình còn sáng, bản lề chắc, grip chưa bong.</li>
</ul>
<p>Hỏi A Chề xem hôm nay shop có 600D không, hoặc nhờ tư vấn chọn máy theo nhu cầu qua trang <a href="/tu-van">tư vấn chọn máy</a>. Ghé shop ở 65/12 Trần Văn Dư, P.13, Tân Bình để cầm thử. Máy mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Canon 600D có hợp người mới không?', 'Hợp. 600D nhẹ khoảng 570 g kèm pin, màn hình lật xoay, dùng thẻ SD, quay Full HD và có cổng mic. Điểm yếu là chỉ 9 điểm lấy nét và chụp liên tiếp khoảng 3,7 ảnh/giây.'),
            ('Canon 600D có quay video được không?', 'Có. 600D quay Full HD 1920 × 1080 (30p/25p/24p), định dạng MOV, có cổng mic 3.5mm. Lấy nét khi quay chậm vì chưa có Dual Pixel AF.'),
            ('Canon 600D khác 700D thế nào?', '700D dùng chip DIGIC 5, 9 điểm lấy nét đều cross-type, chụp khoảng 5 ảnh/giây và có màn hình cảm ứng. 600D dùng DIGIC 4, chỉ điểm giữa cross-type, khoảng 3,7 ảnh/giây, màn lật xoay nhưng không cảm ứng.'),
        ],
    ),
    dict(
        slug='lens-canon-ef-50mm-f1-4-usm-co-dang-mua',
        title='Lens Canon EF 50mm f/1.4 USM có đáng mua không?',
        desc='Lens Canon EF 50mm f/1.4 USM: thông số chuẩn theo Canon, dùng được fullframe và crop (~80mm), xoá phông, chụp thiếu sáng. So với 50mm f/1.8, lỗi hay gặp khi mua cũ.',
        date='2026-12-21', ig='https://www.instagram.com/ache.canonlibrary/p/DWRKT9-iGcp/',
        hero_kw=['lens canon ef 50mm f/1.4'], rel_kw=['lens canon ef 50mm f/1.4', 'lens sigma 30mm f/1.4', 'canon 6d', 'canon 5d mark ii', 'canon 60d'],
        answer='<b>Canon EF 50mm f/1.4 USM</b> là lens fix khẩu lớn ngàm EF, gắn được cả <b>máy fullframe</b> lẫn <b>máy crop</b> (trên crop tương đương khoảng <b>80mm</b>, rất hợp chụp chân dung). Khẩu <b>f/1.4</b> giúp xoá phông mạnh và chụp thiếu sáng tốt, motor <b>Micro USM</b> có chỉnh nét tay toàn thời gian, nặng khoảng <b>290 g</b>. Điểm cần lưu ý khi mua cũ là cơ chế lấy nét dễ hỏng nếu lens từng bị va đập phần đầu.',
        body='''
<h2>Thông số Canon EF 50mm f/1.4 USM</h2>
<ul>
<li><b>Ra mắt:</b> năm 1993.</li>
<li><b>Ngàm:</b> Canon EF, dùng được cho máy <b>Full Frame và APS-C</b>.</li>
<li><b>Tiêu cự:</b> 50mm; trên máy crop 1.6x tương đương khoảng <b>80mm</b>.</li>
<li><b>Khẩu độ:</b> lớn nhất f/1.4, nhỏ nhất f/22.</li>
<li><b>Cấu trúc:</b> 7 thấu kính / 6 nhóm.</li>
<li><b>Số lá khẩu:</b> 8.</li>
<li><b>Lấy nét gần nhất:</b> 0.45 m; độ phóng đại tối đa 0.15x.</li>
<li><b>Motor lấy nét:</b> Micro USM, có chỉnh nét tay toàn thời gian (xoay vòng nét khi đang ở chế độ AF).</li>
<li><b>Chống rung:</b> không có.</li>
<li><b>Filter:</b> 58 mm. <b>Loa che nắng:</b> ES-71 II.</li>
<li><b>Kích thước:</b> khoảng 73.8 × 50.5 mm; <b>trọng lượng:</b> khoảng 290 g.</li>
</ul>
<h2>Lens 50mm f/1.4 hợp chụp gì?</h2>
<ul>
<li><b>Chân dung:</b> mở f/1.4 – f/2 để xoá phông, tách chủ thể khỏi nền. Trên máy crop (~80mm) là tiêu cự chân dung kinh điển.</li>
<li><b>Thiếu sáng:</b> quán cà phê, trong nhà, đường phố buổi tối mà không cần đẩy ISO quá cao.</li>
<li><b>Đời thường, street:</b> trên máy fullframe, 50mm cho góc nhìn gần với mắt người.</li>
<li><b>Sản phẩm nhỏ:</b> chụp đồ vật, món ăn (lấy nét gần nhất 0.45 m).</li>
</ul>
<p>Muốn hiểu vì sao cùng lens mà gắn máy crop lại "dài" hơn, đọc bài <a href="/bai-viet/lens-fullframe-gan-may-crop-nhan-tieu-cu">Lens fullframe gắn máy crop</a>.</p>
<h2>50mm f/1.4 hay 50mm f/1.8?</h2>
<ul>
<li><b>EF 50mm f/1.4 USM:</b> sáng hơn khoảng 2/3 khẩu, 8 lá khẩu, motor USM có chỉnh nét tay toàn thời gian, thân chắc hơn.</li>
<li><b>EF 50mm f/1.8 STM:</b> nhẹ hơn, rẻ hơn, 7 lá khẩu, lấy nét gần hơn (0.35 m), motor STM êm hợp quay video.</li>
<li>Chụp ảnh là chính, hay chụp thiếu sáng và thích chỉnh nét tay → 50mm f/1.4. Mới chơi, cần lens xoá phông giá rẻ hoặc hay quay video → 50mm f/1.8 STM.</li>
</ul>
<h2>Lỗi hay gặp khi mua 50mm f/1.4 cũ</h2>
<ul>
<li>Theo kinh nghiệm A Chề: <b>hỏng motor AF hoặc kẹt cơ chế lấy nét</b>, thường do lens từng bị va đập phần đầu (khi lấy nét, cụm thấu kính trước di chuyển ra vào).</li>
<li>Khi thử nên lấy nét gần – xa nhiều lần, nghe tiếng motor, xem có khựng hoặc kẹt không; xoay vòng nét tay xem có trơn đều không.</li>
<li>Soi kính xem có mốc, bụi, trầy. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</li>
<li>Dùng lâu dài nên gắn loa che nắng để đỡ va đập phần đầu lens.</li>
</ul>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>Đây là lens fix khẩu lớn đáng tiền cho cả máy crop lẫn fullframe, hợp người muốn nâng cấp từ lens kit để chụp chân dung, chụp tối.</li>
<li>Ngàm EF nên sau này lên fullframe (5D Mark II, 6D…) vẫn dùng tiếp được.</li>
<li>Đọc thêm <a href="/bai-viet/lens-va-body-cai-nao-quan-trong-hon">Lens và body: cái nào quan trọng hơn?</a></li>
</ul>
<p>Lens 50mm f/1.4 và các lens khác đang có ở bên dưới, mỗi món đều ghi rõ tình trạng kính. Cần tư vấn ghép lens với máy, nhắn A Chề qua trang <a href="/tu-van">tư vấn</a> hoặc ghé 65/12 Trần Văn Dư, P.13, Tân Bình để gắn thử. Đồ mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Lens Canon EF 50mm f/1.4 USM có gắn được máy crop không?', 'Được. Lens ngàm EF gắn được cả máy fullframe và máy crop APS-C; trên máy crop 1.6x tiêu cự tương đương khoảng 80mm, hợp chụp chân dung.'),
            ('Lens 50mm f/1.4 có chống rung không?', 'Không. EF 50mm f/1.4 USM không có chống rung, nhưng khẩu f/1.4 cho phép dùng tốc độ màn trập nhanh hơn khi chụp thiếu sáng.'),
            ('Mua lens 50mm f/1.4 cũ cần kiểm tra gì?', 'Kiểm tra lấy nét gần – xa nhiều lần xem motor có khựng, kẹt không, vì lỗi hay gặp là hỏng motor AF hoặc kẹt cơ chế lấy nét do va đập phần đầu lens. Soi kính xem có mốc, bụi, trầy.'),
        ],
    ),
    dict(
        slug='canon-5d-mark-ii-cu-co-dang-mua',
        title='Canon 5D Mark II cũ có đáng mua không?',
        desc='Canon 5D Mark II cũ có đáng mua năm 2026? Thông số chuẩn theo Canon, điểm mạnh yếu, so với 6D và 5D Mark III, lỗi hay gặp khi mua cũ. Giá thật tại A Chề.',
        date='2026-12-10', ig='https://www.instagram.com/ache.canonlibrary/p/DZl1DH5oK5p/',
        hero_kw=['canon 5d mark ii'], rel_kw=['canon 5d mark ii', 'canon 6d', 'canon 5d mark iii', '50mm f/1.4', '28-105mm'],
        answer='<b>Canon 5D Mark II</b> vẫn đáng mua nếu bạn muốn lên <b>máy fullframe</b> với chi phí thấp: cảm biến <b>Full Frame 21,1MP</b>, màn trập tới <b>1/8000 giây</b>, quay <b>Full HD</b>, dùng pin LP-E6. Đổi lại máy chỉ có <b>9 điểm lấy nét</b> (thêm 6 điểm hỗ trợ ẩn) và chụp liên tiếp khoảng <b>3,9 ảnh/giây</b>, hợp chụp chân dung, phong cảnh, sản phẩm hơn là thể thao. Giá body tại A Chề hiện <b>{{GIA:5D Mark II:BODY}}</b>.',
        body='''
<h2>Canon 5D Mark II cũ giá bao nhiêu?</h2>
<p>Body Canon 5D Mark II đang có tại A Chề: <b>{{GIA:5D Mark II:BODY}}</b>. Chênh giá chủ yếu do ngoại hình và màn hình. Mỗi máy đều có ảnh thật và ghi rõ tình trạng ở trang <a href="/hang-con">Hàng còn</a>.</p>
<h2>Thông số chính của Canon 5D Mark II</h2>
<ul>
<li><b>Ra mắt:</b> tháng 9/2008.</li>
<li><b>Cảm biến:</b> CMOS Full Frame khoảng 36 × 24 mm, <b>21,1 MP</b>, ảnh lớn nhất 5616 × 3744. Hệ số crop 1.0x.</li>
<li><b>Chip xử lý:</b> DIGIC 4.</li>
<li><b>ISO:</b> 100 – 6400, mở rộng 50, 12800 và 25600.</li>
<li><b>Lấy nét:</b> 9 điểm, thêm 6 điểm hỗ trợ (ẩn).</li>
<li><b>Tốc độ màn trập:</b> 30 giây – 1/8000 giây; đồng bộ đèn 1/200 giây.</li>
<li><b>Chụp liên tiếp:</b> khoảng 3,9 ảnh/giây.</li>
<li><b>Màn hình:</b> 3 inch, khoảng 920.000 điểm, cố định, không cảm ứng.</li>
<li><b>Video:</b> Full HD 1920 × 1080, định dạng MOV (H.264), có cổng mic 3.5mm.</li>
<li><b>Đèn flash:</b> không có flash trong, gắn đèn ngoài qua hotshoe.</li>
<li><b>Ngàm:</b> Canon EF (không gắn được lens EF-S). <b>Thẻ nhớ:</b> CF.</li>
<li><b>Pin:</b> LP-E6, khoảng 850 ảnh qua kính ngắm ở 23°C.</li>
<li><b>Trọng lượng:</b> khoảng 810 g (chỉ thân máy); kích thước 152 × 113,5 × 75 mm.</li>
<li><b>Không có Wi-Fi.</b></li>
</ul>
<h2>5D Mark II mạnh ở điểm nào?</h2>
<ul>
<li><b>Cảm biến fullframe giá mềm:</b> cùng tiêu cự, cùng khẩu độ thì xoá phông mạnh hơn máy crop, góc rộng đúng như số ghi trên lens.</li>
<li><b>21,1MP:</b> đủ chi tiết để in lớn hoặc crop lại ảnh.</li>
<li><b>Màn trập 1/8000 giây:</b> mở khẩu lớn ngoài nắng vẫn dễ chụp.</li>
<li><b>Pin LP-E6:</b> dùng chung pin với 60D, 70D, 7D, 6D, 5D Mark III.</li>
<li><b>Có cổng mic</b> và quay Full HD, quay video phỏng vấn, sự kiện đơn giản được.</li>
</ul>
<h2>Điểm yếu cần biết trước khi mua</h2>
<ul>
<li>Chỉ 9 điểm lấy nét, điểm giữa bắt nét tốt nhất; chụp chủ thể chạy nhanh khó theo.</li>
<li>Chụp liên tiếp khoảng 3,9 ảnh/giây, chậm cho thể thao, chim bay.</li>
<li>Dùng thẻ CF, phải mua thêm thẻ và đầu đọc nếu đang chỉ có thẻ SD.</li>
<li>Màn hình cố định, không lật, không cảm ứng; không Wi-Fi.</li>
<li>Không có flash trong.</li>
<li>Chỉ gắn lens EF. Lens EF-S của máy crop không gắn được.</li>
</ul>
<h2>5D Mark II, 6D hay 5D Mark III?</h2>
<ul>
<li><b>5D Mark II:</b> rẻ nhất trong ba máy để có ảnh fullframe. Hợp chụp chậm rãi: chân dung, phong cảnh, sản phẩm.</li>
<li><b>6D:</b> nhỏ nhẹ hơn, dùng thẻ SD, có Wi-Fi, chụp thiếu sáng tốt hơn. Đáng cân nhắc nếu chụp đêm, chụp tiệc nhiều.</li>
<li><b>5D Mark III:</b> hệ thống lấy nét 61 điểm và chụp nhanh hơn rõ rệt, hợp chụp sự kiện, cưới hỏi, chủ thể chuyển động.</li>
</ul>
<p>Cả ba đều đang có ở <a href="/hang-con">Hàng còn</a>. Chưa chắc có cần fullframe không, đọc thêm <a href="/bai-viet/fullframe-co-giup-anh-dep-hon">Fullframe có giúp ảnh đẹp hơn không?</a></p>
<h2>Lỗi hay gặp khi mua 5D Mark II cũ</h2>
<ul>
<li>Màn trập mòn sau thời gian dài sử dụng.</li>
<li>Khe thẻ CF tiếp xúc kém.</li>
<li>Cao su grip bong.</li>
<li>Pin LP-E6 chai.</li>
<li>Bụi cảm biến.</li>
<li>Nút joystick mòn.</li>
<li>Màn hình LCD xuống màu.</li>
<li>Cổng HDMI lỏng.</li>
</ul>
<p>Khi xem máy nên cắm thẻ CF chụp thử nhiều tấm, chụp khẩu nhỏ (f/16) lên nền trời để soi bụi cảm biến, bấm joystick đủ các hướng. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</p>
<h2>Lens nên dùng với 5D Mark II</h2>
<ul>
<li>Canon EF 50mm f/1.8 hoặc 50mm f/1.4: chân dung, xoá phông, giá dễ chịu.</li>
<li>Canon EF 85mm f/1.8: chân dung chuyên dụng.</li>
<li>Canon EF 35mm f/2: chụp đời thường, du lịch.</li>
<li>Canon EF 24-70mm f/2.8L: zoom đa dụng chuyên nghiệp.</li>
<li>Canon EF 70-200mm f/2.8L: chụp xa, sân khấu, chân dung nén hậu cảnh.</li>
</ul>
<p>Muốn tiết kiệm có thể bắt đầu với lens zoom EF đời cũ như 28-105mm, 28-80mm rồi lên lens fix sau.</p>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>5D Mark II là cách rẻ để làm quen ảnh fullframe với ngàm EF.</li>
<li>Hợp người chụp chân dung, phong cảnh, sản phẩm, chụp chậm và chắc.</li>
<li>Cần lấy nét nhanh, chụp liên tiếp nhiều thì nên nâng ngân sách lên 6D hoặc 5D Mark III.</li>
</ul>
<p>Nhờ A Chề chọn máy theo nhu cầu ở trang <a href="/tu-van">tư vấn chọn máy</a>, hoặc ghé 65/12 Trần Văn Dư, P.13, Tân Bình để cầm thử. Máy mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, ship COD toàn quốc. Xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Canon 5D Mark II có phải máy fullframe không?', 'Có. 5D Mark II dùng cảm biến CMOS Full Frame khoảng 36 × 24 mm, 21,1MP, hệ số crop 1.0x. Máy dùng ngàm EF nên không gắn được lens EF-S.'),
            ('Canon 5D Mark II có hợp chụp thể thao không?', 'Không hợp lắm. Máy có 9 điểm lấy nét (thêm 6 điểm hỗ trợ ẩn) và chụp liên tiếp khoảng 3,9 ảnh/giây. Máy hợp chụp chân dung, phong cảnh, sản phẩm hơn; chụp chuyển động nên xem 5D Mark III hoặc 7D.'),
            ('Canon 5D Mark II dùng thẻ nhớ và pin gì?', 'Máy dùng thẻ CF và pin LP-E6, khoảng 850 ảnh mỗi lần sạc khi chụp qua kính ngắm ở 23°C. Pin LP-E6 dùng chung với 60D, 70D, 7D, 6D và 5D Mark III.'),
        ],
    ),
    dict(
        slug='canon-7d-cu-co-dang-mua-khong',
        title='Canon 7D cũ có đáng mua không? Lưu ý khi mua',
        desc='Canon 7D cũ có đáng mua năm 2026? Thông số theo Canon: 18MP, 19 điểm cross-type, 8 ảnh/giây. So với 60D, 50D, lỗi hay gặp khi mua cũ và giá thật tại A Chề.',
        date='2026-12-10', ig='https://www.instagram.com/ache.canonlibrary/p/DWggIHfjw2d/',
        hero_kw=['canon 7d'], rel_kw=['canon 7d', 'canon 60d', 'canon 50d', '55-250mm', '75-300mm'],
        answer='<b>Canon 7D</b> cũ đáng mua nếu bạn cần máy crop chụp <b>nhanh</b> với giá thấp: <b>19 điểm lấy nét đều cross-type</b>, chụp liên tiếp <b>8 ảnh/giây</b>, kính ngắm phủ khoảng <b>100%</b>, màn trập tới <b>1/8000 giây</b>, cảm biến <b>APS-C 18MP</b>. Hợp chụp thể thao, chim, trẻ con chạy nhảy. Giá body tại A Chề hiện <b>{{GIA:7D:BODY}}</b>.',
        body='''
<h2>Canon 7D cũ giá bao nhiêu?</h2>
<p>Body Canon 7D đang có tại A Chề: <b>{{GIA:7D:BODY}}</b>. Máy giá thấp hơn thường có lỗi ngoại hình (màn ố, mất cao su), ghi rõ ở trang <a href="/hang-con">Hàng còn</a>.</p>
<h2>Thông số chính của Canon 7D</h2>
<ul>
<li><b>Ra mắt:</b> tháng 9/2009.</li>
<li><b>Cảm biến:</b> CMOS APS-C 22,3 × 14,9 mm, <b>18 MP</b>, ảnh lớn nhất 5184 × 3456. Hệ số crop 1.6x.</li>
<li><b>Chip xử lý:</b> Dual DIGIC 4 (hai chip).</li>
<li><b>ISO:</b> 100 – 6400, mở rộng 12800.</li>
<li><b>Lấy nét:</b> 19 điểm, tất cả đều cross-type.</li>
<li><b>Tốc độ màn trập:</b> 30 giây – 1/8000 giây; đồng bộ đèn 1/250 giây.</li>
<li><b>Chụp liên tiếp:</b> tối đa khoảng 8 ảnh/giây.</li>
<li><b>Kính ngắm:</b> độ phủ khoảng 100%.</li>
<li><b>Màn hình:</b> 3 inch, khoảng 920.000 điểm, cố định, không cảm ứng.</li>
<li><b>Video:</b> Full HD 1920 × 1080 (30p/25p/24p), HD 720p 60p/50p, có cổng mic 3.5mm.</li>
<li><b>Đèn flash:</b> có flash trong (GN 12 ở ISO 100) và hotshoe.</li>
<li><b>Ngàm:</b> Canon EF / EF-S. <b>Thẻ nhớ:</b> CF.</li>
<li><b>Pin:</b> LP-E6, khoảng 800 ảnh qua kính ngắm ở 23°C.</li>
<li><b>Trọng lượng:</b> khoảng 820 g (chỉ thân máy); kích thước 148,2 × 110,7 × 73,5 mm.</li>
<li><b>Không có Wi-Fi.</b></li>
</ul>
<h2>Canon 7D mạnh ở điểm nào?</h2>
<ul>
<li><b>Lấy nét 19 điểm cross-type:</b> nhiều điểm hơn hẳn dòng 2 số đời cùng thời, bám chủ thể di chuyển tốt hơn.</li>
<li><b>8 ảnh/giây:</b> bắt khoảnh khắc thể thao, chim bay, trẻ con chạy nhảy.</li>
<li><b>Kính ngắm phủ khoảng 100%:</b> nhìn thấy gì thì ảnh ra đúng khung đó.</li>
<li><b>Thân hợp kim magiê</b>, cầm đầm tay, hợp gắn lens tele.</li>
<li><b>Quay Full HD 24/25/30p</b> và có cổng mic.</li>
</ul>
<h2>Điểm yếu cần biết trước khi mua</h2>
<ul>
<li>Ảnh ISO cao nhiễu hạt như các máy crop 18MP cùng đời.</li>
<li>Màn hình cố định, không cảm ứng; không Wi-Fi.</li>
<li>Dùng thẻ CF, không dùng thẻ SD.</li>
<li>Khá nặng so với máy nhập môn như 600D, 700D.</li>
<li>Lấy nét khi quay video không mượt như 70D, 80D.</li>
</ul>
<h2>Canon 7D, 60D hay 50D?</h2>
<ul>
<li><b>7D:</b> 19 điểm cross-type, 8 ảnh/giây, kính ngắm khoảng 100%, thân magiê. Chọn khi chụp chuyển động nhiều.</li>
<li><b>60D:</b> 9 điểm cross-type, khoảng 5,3 ảnh/giây, màn hình lật xoay, dùng thẻ SD. Chọn khi cần màn lật để quay, chụp góc khó. Xem <a href="/bai-viet/canon-60d-co-dang-mua-khong">Canon 60D có đáng mua không</a>.</li>
<li><b>50D:</b> rẻ hơn, cũng dùng thẻ CF và pin khác (BP-511A). Hợp ngân sách thấp, chụp ảnh tĩnh là chính.</li>
</ul>
<p>Vị trí của 7D trong các dòng Canon xem ở bài <a href="/bai-viet/canon-d-map-cac-dong-may-anh-canon-dslr">Canon D Map</a>.</p>
<h2>Lỗi hay gặp khi mua 7D cũ</h2>
<ul>
<li>Màn trập mòn sau thời gian dài (máy hay được dùng chụp liên tiếp).</li>
<li>Khe thẻ CF tiếp xúc kém.</li>
<li>Cao su grip bong.</li>
<li>Pin LP-E6 chai.</li>
<li>Nút joystick mòn.</li>
<li>Bụi cảm biến.</li>
<li>Flash bật lên yếu.</li>
<li>Màn hình LCD xuống màu.</li>
</ul>
<p>Đi xem máy nhớ chụp liên tiếp một loạt dài, bấm joystick đủ hướng, bật flash vài lần. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</p>
<h2>Lens nên dùng với 7D</h2>
<ul>
<li>Canon EF-S 17-55mm f/2.8 IS: zoom đa dụng khẩu lớn.</li>
<li>Canon EF 50mm f/1.8: chân dung, xoá phông.</li>
<li>Canon EF 85mm f/1.8: chân dung, sân khấu.</li>
<li>Canon EF 70-200mm: thể thao, chụp xa.</li>
<li>Ngân sách thấp: EF-S 55-250mm IS hoặc EF 75-300mm để tập chụp xa.</li>
</ul>
<p>7D là máy crop nên lens 50mm cho góc nhìn như khoảng 80mm trên fullframe, xem bài <a href="/bai-viet/lens-fullframe-gan-may-crop-nhan-tieu-cu">Lens fullframe gắn máy crop</a>.</p>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>7D là máy crop cao cấp của Canon đời 2009, giờ giá cũ rất mềm so với khả năng chụp nhanh.</li>
<li>Hợp người chụp thể thao, chim, đá banh, trẻ con, hoặc muốn máy cầm chắc tay.</li>
<li>Cần màn lật, Wi-Fi thì nên xem 70D hoặc 80D.</li>
</ul>
<p>Nhờ A Chề chọn máy theo nhu cầu ở trang <a href="/tu-van">tư vấn chọn máy</a>, hoặc ghé 65/12 Trần Văn Dư, P.13, Tân Bình để cầm thử. Máy mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, ship COD toàn quốc. Xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Canon 7D có hợp chụp thể thao không?', 'Có. 7D có 19 điểm lấy nét đều cross-type, chụp liên tiếp tối đa khoảng 8 ảnh/giây và màn trập tới 1/8000 giây, hợp chụp thể thao, chim, trẻ con chạy nhảy.'),
            ('Nên mua Canon 7D hay 60D?', 'Chụp chuyển động nhiều thì chọn 7D (19 điểm cross-type, 8 ảnh/giây, kính ngắm khoảng 100%). Cần màn hình lật xoay và dùng thẻ SD thì chọn 60D. Hai máy cùng 18MP, cùng pin LP-E6.'),
            ('Canon 7D dùng thẻ nhớ và pin gì?', 'Canon 7D dùng thẻ CF và pin LP-E6, khoảng 800 ảnh mỗi lần sạc khi chụp qua kính ngắm ở 23°C.'),
        ],
    ),
    dict(
        slug='canon-700d-cu-gia-bao-nhieu-co-dang-mua',
        title='Canon 700D cũ giá bao nhiêu, còn đáng mua không?',
        desc='Canon 700D cũ giá bao nhiêu năm 2026? Thông số theo Canon, khác gì 600D, 650D, lỗi hay gặp khi mua cũ và có nên mua 700D cho người mới. Giá thật tại A Chề.',
        date='2026-12-09',
        hero_kw=['canon 700d'], rel_kw=['canon 700d', 'canon 600d', '50f1.8', '55-250'],
        answer='<b>Canon 700D</b> cũ tại A Chề Camera hiện có giá <b>{{GIA:700D:BODY}}</b> cho body, tuỳ tình trạng. 700D ra mắt năm 2013, cảm biến <b>APS-C 18MP</b>, <b>9 điểm lấy nét cross-type</b>, <b>màn hình cảm ứng xoay lật</b> và quay <b>Full HD</b>. Vẫn đáng mua cho người mới học chụp, chụp du lịch và quay vlog nhẹ nhờ màn cảm ứng xoay lật.',
        body='''
<h2>Canon 700D cũ giá bao nhiêu?</h2>
<p>Giá body Canon 700D đang có tại A Chề: <b>{{GIA:700D:BODY}}</b>. Máy giá cao hơn thường là máy đẹp hơn, màn hình sáng hơn. Mỗi chiếc đều có ảnh thật và ghi rõ tình trạng ở trang <a href="/hang-con">Hàng còn</a>.</p>
<p>Canon đã ra đời kế nhiệm 750D vào năm 2015, nên 700D trên thị trường giờ chủ yếu là máy cũ. Thấy rao "700D mới" thì nên hỏi kỹ là máy tồn kho hay máy đã qua sử dụng.</p>
<h2>Thông số chính của Canon 700D</h2>
<ul>
<li><b>Ra mắt:</b> năm 2013. Tên khác: Rebel T5i (Mỹ), Kiss X7i (Nhật).</li>
<li><b>Cảm biến:</b> CMOS APS-C 18MP, hệ số crop 1.6x.</li>
<li><b>Chip xử lý:</b> DIGIC 5.</li>
<li><b>ISO:</b> 100 – 12800, mở rộng 25600.</li>
<li><b>Lấy nét qua kính ngắm:</b> 9 điểm, tất cả đều cross-type.</li>
<li><b>Lấy nét khi dùng màn hình và quay phim:</b> Hybrid CMOS AF.</li>
<li><b>Chụp liên tiếp:</b> khoảng 5 ảnh/giây. Tốc độ màn trập nhanh nhất 1/4000 giây.</li>
<li><b>Màn hình:</b> 3 inch, khoảng 1,04 triệu điểm, cảm ứng, xoay lật.</li>
<li><b>Quay phim:</b> Full HD 1080p 30/25/24 hình/giây, có cổng mic 3.5mm.</li>
<li><b>Thẻ nhớ:</b> SD. <b>Pin:</b> LP-E8. <b>Trọng lượng:</b> khoảng 580 g kèm pin và thẻ.</li>
<li><b>Không có Wi-Fi.</b></li>
</ul>
<h2>700D khác 600D và 650D thế nào?</h2>
<ul>
<li><b>So với 600D:</b> 700D có màn hình <b>cảm ứng</b> (600D không cảm ứng), cả 9 điểm lấy nét đều cross-type, chụp nhanh hơn (5 ảnh/giây so với 3,7), chip DIGIC 5 mới hơn và có lấy nét Hybrid CMOS AF khi quay phim.</li>
<li><b>So với 650D:</b> hai máy gần như giống nhau về cảm biến, lấy nét và màn hình. Chọn máy nào đẹp hơn, giá tốt hơn là được.</li>
<li><b>So với 60D, 70D (dòng 2 số):</b> dòng 2 số cầm chắc tay hơn, có màn hình phụ trên đỉnh máy, dùng pin LP-E6. 700D nhỏ nhẹ hơn, dễ mang theo. Xem thêm <a href="/bai-viet/canon-60d-co-dang-mua-khong">Canon 60D có đáng mua không</a> và <a href="/bai-viet/canon-70d-co-dang-mua-khong">Canon 70D có đáng mua không</a>.</li>
</ul>
<h2>Lỗi hay gặp khi mua 700D cũ</h2>
<p>Theo các máy 700D về shop A Chề, hai lỗi hay gặp nhất là:</p>
<ul>
<li><b>Màn hình tối:</b> màn hiển thị tối hơn bình thường. Chụp vẫn được, ảnh không bị ảnh hưởng, nhưng xem ảnh ngoài nắng khó hơn.</li>
<li><b>Mất cao su bên hông máy:</b> miếng cao su ở hông máy bị bong hoặc mất. Lỗi này chủ yếu là ngoại hình, không ảnh hưởng chất lượng ảnh.</li>
</ul>
<p>Khi xem máy nên thử thêm cảm ứng màn hình, bản lề xoay lật, cổng mic, lấy nét khi quay phim. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</p>
<h2>Có nên mua Canon 700D không?</h2>
<ul>
<li><b>Nên mua</b> nếu bạn mới học chụp, muốn máy nhẹ để đi chơi, du lịch, hoặc cần màn cảm ứng xoay lật để tự quay.</li>
<li><b>Cân nhắc máy khác</b> nếu bạn cần chụp thể thao nhanh (xem 7D, 80D) hoặc muốn ảnh thiếu sáng đẹp hơn, xoá phông mạnh hơn (xem máy fullframe như 6D).</li>
</ul>
<p>Lens nên đi kèm: Canon EF 50mm f/1.8 để chụp chân dung xoá phông, EF-S 55-250mm để chụp xa. Lens motor STM lấy nét êm, hợp quay video trên 700D.</p>
<p>Xem các máy <a href="/hang-con">700D đang có tại A Chề</a>, hoặc <a href="/tu-van">nhờ A Chề chọn máy</a>. Ghé shop ở 65/12 Trần Văn Dư, P.13, Tân Bình để cầm thử. Máy mua ở A Chề được bao test 3 ngày, bảo hành thêm 1 tháng, ship COD toàn quốc. Xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Canon 700D cũ giá bao nhiêu?', 'Tại A Chề Camera, body Canon 700D cũ hiện có giá {{GIA:700D:BODY}}, tuỳ tình trạng từng chiếc.'),
            ('Canon 700D có Wi-Fi không?', 'Không. Canon 700D không có Wi-Fi.'),
            ('Canon 700D khác 600D thế nào?', '700D có màn hình cảm ứng, 9 điểm lấy nét đều cross-type, chụp khoảng 5 ảnh/giây, chip DIGIC 5 và Hybrid CMOS AF. 600D không có màn cảm ứng và chụp khoảng 3,7 ảnh/giây.'),
            ('Canon 700D cũ hay bị lỗi gì?', 'Theo các máy 700D về shop A Chề, lỗi hay gặp là màn hình tối và mất cao su bên hông máy. Cả hai không ảnh hưởng chất lượng ảnh chụp.'),
        ],
    ),
    dict(
        slug='canon-60d-co-dang-mua-khong',
        title='Canon 60D có đáng mua không? Có hợp người mới không?',
        desc='Canon 60D cũ có đáng mua cho người mới? Thông số chuẩn theo Canon, điểm mạnh, điểm yếu, so sánh 60D với 600D và các lỗi hay gặp khi mua máy cũ.',
        date='2026-12-07', ig='https://www.instagram.com/ache.canonlibrary/p/Dbng6E-kZCF/',
        hero_kw=['canon 60d'], rel_kw=['canon 60d', 'canon 600d', 'canon 700d', '55-250mm', '50mm f/1.4'],
        answer='<b>Canon 60D đáng mua</b> nếu bạn chủ yếu chụp ảnh và muốn một máy crop bán chuyên cầm chắc tay: cảm biến <b>18MP</b>, <b>9 điểm lấy nét đều cross-type</b>, màn trập tới <b>1/8000 giây</b>, màn hình <b>lật xoay</b>, pin khoảng <b>1100 ảnh</b>. Máy hợp người mới muốn lên từ dòng nhập môn. Nếu cần Wi-Fi, màn cảm ứng hoặc lấy nét mượt khi quay video thì nên xem 70D.',
        body='''
<h2>Thông số chính của Canon 60D</h2>
<ul>
<li><b>Ra mắt:</b> 26/8/2010.</li>
<li><b>Cảm biến:</b> CMOS APS-C 22.3 × 14.9 mm, <b>18 MP</b>, ảnh lớn nhất 5184 × 3456. Hệ số crop 1.6x.</li>
<li><b>Chip xử lý:</b> DIGIC 4.</li>
<li><b>ISO:</b> 100 – 6400, mở rộng đến 12800.</li>
<li><b>Lấy nét:</b> 9 điểm, tất cả đều cross-type.</li>
<li><b>Tốc độ màn trập:</b> 30 giây – 1/8000 giây; đồng bộ đèn 1/250 giây.</li>
<li><b>Chụp liên tiếp:</b> khoảng 5.3 khung/giây.</li>
<li><b>Kính ngắm:</b> lăng kính pentaprism, độ phủ khoảng 96%.</li>
<li><b>Màn hình:</b> 3.0 inch, khoảng 1.04 triệu điểm, lật xoay đa hướng, không cảm ứng.</li>
<li><b>Video:</b> Full HD 1920 × 1080 (30p/25p/24p), định dạng MOV (H.264).</li>
<li><b>Đèn flash:</b> có flash trong (GN 13 ở ISO 100) và hotshoe gắn đèn ngoài.</li>
<li><b>Kết nối:</b> cổng mic 3.5mm, Mini HDMI, USB 2.0. Không có Wi-Fi, không có cổng tai nghe.</li>
<li><b>Ngàm:</b> Canon EF / EF-S. Thẻ nhớ SD / SDHC / SDXC.</li>
<li><b>Pin:</b> LP-E6, khoảng 1100 ảnh qua kính ngắm ở 23°C.</li>
<li><b>Trọng lượng:</b> khoảng 755 g kèm pin và thẻ; kích thước 144.5 × 105.8 × 78.6 mm.</li>
</ul>
<h2>Canon 60D mạnh ở điểm nào?</h2>
<ul>
<li><b>9 điểm lấy nét đều cross-type:</b> điểm ở rìa khung cũng bắt được cả chi tiết ngang lẫn dọc, không chỉ riêng điểm giữa.</li>
<li><b>Màn hình lật xoay:</b> chụp góc thấp, góc cao hay tự quay đều tiện.</li>
<li><b>Màn trập 1/8000 giây:</b> chụp ngoài nắng với khẩu độ lớn dễ hơn.</li>
<li><b>Pin trâu:</b> đi chơi cả ngày đỡ lo hết pin.</li>
<li><b>Body cầm chắc tay</b>, hợp gắn lens zoom, lens tele.</li>
</ul>
<h2>Điểm yếu cần biết trước khi mua</h2>
<ul>
<li>Đẩy ISO cao ảnh nhiễu hạt, dải sáng tối ở mức trung bình.</li>
<li>Lấy nét bằng màn hình (Live View) chậm. Chụp ảnh nên nhìn qua kính ngắm.</li>
<li>Không Wi-Fi, không màn cảm ứng.</li>
<li>Không quay 4K, không có cổng tai nghe.</li>
<li>Vỏ nhựa, không phải hợp kim magiê.</li>
</ul>
<h2>Canon 60D hay 600D: chọn máy nào?</h2>
<p>Hai máy có cùng độ phân giải 18MP, cùng chip DIGIC 4 và cùng kiểu màn hình lật xoay 3 inch. Khác nhau chủ yếu ở cách cầm và tốc độ:</p>
<ul>
<li><b>Lấy nét:</b> 60D có 9 điểm đều cross-type; 600D cũng 9 điểm nhưng chỉ điểm giữa là cross-type.</li>
<li><b>Chụp liên tiếp:</b> 60D khoảng 5.3 khung/giây; 600D khoảng 3.7 khung/giây.</li>
<li><b>Màn trập nhanh nhất:</b> 60D 1/8000 giây; 600D 1/4000 giây.</li>
<li><b>Pin:</b> 60D dùng LP-E6, khoảng 1100 ảnh; 600D dùng LP-E8, khoảng 440 ảnh.</li>
<li><b>Trọng lượng:</b> 60D khoảng 755 g; 600D khoảng 570 g.</li>
</ul>
<p>Muốn gọn nhẹ, mang đi hằng ngày → 600D. Muốn cầm chắc, chụp nhanh và pin lâu → 60D. Cùng lens, cùng ánh sáng thì ảnh hai máy không chênh nhiều.</p>
<p>Đang phân vân lên đời cao hơn, xem thêm bài <a href="/bai-viet/canon-70d-co-dang-mua-khong">Canon 70D có đáng mua không?</a></p>
<h2>Lỗi hay gặp khi mua 60D cũ</h2>
<ul>
<li>Cao su grip bong sau thời gian dài.</li>
<li>Pin LP-E6 chai.</li>
<li>Bụi cảm biến, màn hình trầy xước.</li>
<li>Bánh xe xoay mòn, nút chụp mòn.</li>
<li>Khe thẻ SD tiếp xúc kém.</li>
<li>Flash bật lên yếu.</li>
</ul>
<p>Đi xem máy nhớ lật xoay màn hình hết các góc xem hình có chớp, tắt không. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</p>
<h2>Lens nên dùng với 60D</h2>
<ul>
<li>Canon EF 50mm f/1.8 STM: chụp chân dung, xoá phông.</li>
<li>Canon EF-S 24mm f/2.8 STM: nhỏ gọn, chụp hằng ngày.</li>
<li>Canon EF-S 17-55mm f/2.8 IS USM: zoom đa dụng khẩu lớn.</li>
<li>Canon EF-S 55-250mm IS STM: chụp xa.</li>
<li>Canon EF-S 10-18mm IS STM: chụp góc rộng.</li>
</ul>
<p>60D là máy crop nên góc nhìn của lens hẹp hơn trên fullframe, xem cách tính ở bài <a href="/bai-viet/lens-fullframe-gan-may-crop-nhan-tieu-cu">Lens fullframe gắn máy crop</a>.</p>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>60D là một trong những máy bán chuyên phổ biến của Canon.</li>
<li>Màn hình lật rất tiện khi quay video, dù lấy nét khi quay không mượt như 70D.</li>
<li>Hợp nhất với người mới muốn nâng cấp từ dòng nhập môn.</li>
</ul>
<p>Xem giá và tình trạng từng máy 60D ở mục <a href="/hang-con">Hàng còn</a>, hoặc nhờ A Chề chọn giúp qua trang <a href="/tu-van">tư vấn chọn máy</a>. Ghé shop ở 65/12 Trần Văn Dư, P.13, Tân Bình để cầm thử. Máy mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Canon 60D có hợp cho người mới không?', 'Có. 60D hợp người mới muốn một máy cầm chắc tay hoặc nâng cấp từ dòng nhập môn: 18MP, 9 điểm lấy nét đều cross-type, màn hình lật xoay, pin khoảng 1100 ảnh. Nếu thích máy nhẹ hơn thì xem 600D.'),
            ('Nên mua Canon 60D hay 600D?', 'Muốn gọn nhẹ thì chọn 600D (khoảng 570 g). Muốn cầm chắc, chụp nhanh và pin lâu thì chọn 60D: khoảng 5.3 khung/giây, màn trập 1/8000 giây, pin khoảng 1100 ảnh. Cả hai đều 18MP và dùng chip DIGIC 4.'),
            ('Canon 60D có Wi-Fi và màn hình cảm ứng không?', 'Không. 60D không có Wi-Fi và màn hình không cảm ứng, nhưng màn hình lật xoay đa hướng. Cần hai tính năng này thì nên xem 70D.'),
        ],
    ),
    dict(
        slug='lens-fullframe-gan-may-crop-nhan-tieu-cu',
        title='Lens fullframe gắn máy crop được không? Cách nhân tiêu cự',
        desc='Lens fullframe Canon EF gắn máy crop được không, 50mm trên crop thành bao nhiêu? Cách nhân tiêu cự 1.6x, bảng quy đổi và cách chọn lens cho máy crop.',
        date='2026-12-07', ig='https://www.instagram.com/ache.canonlibrary/p/Dbx7CHLDNAO/',
        hero_kw=['50mm f/1.4'], rel_kw=['50mm f/1.4', '30mm f/1.4', '17-50mm', '20-35mm', 'canon 60d'], rel_n=5,
        answer='<b>Được.</b> Lens fullframe Canon ngàm <b>EF</b> gắn thẳng lên máy crop Canon DSLR (60D, 600D, 7D…). Tiêu cự thật của lens không đổi, nhưng góc nhìn hẹp lại, tính bằng <b>tiêu cự × 1.6</b>: lens 50mm trên máy crop Canon cho góc nhìn như khoảng <b>80mm</b> trên fullframe. Chiều ngược lại thì không: lens <b>EF-S</b> không gắn được lên máy fullframe Canon.',
        body='''
<h2>Vì sao 50mm trên máy crop trông như bị zoom?</h2>
<p>Cùng là lens 50mm, gắn máy fullframe thì vừa vặn, gắn máy crop lại thấy sát vào mặt chủ thể. Lens không hề thay đổi. Cảm biến crop nhỏ hơn fullframe nên chỉ lấy <b>phần giữa</b> của hình mà lens chiếu xuống, phần rìa bị cắt đi.</p>
<ul>
<li>Tiêu cự thật của lens không đổi.</li>
<li>Góc nhìn hẹp lại, tạo cảm giác như tiêu cự dài ra.</li>
<li>Người ta gọi đó là <b>hiệu ứng nhân tiêu cự</b>, hay crop factor.</li>
</ul>
<h2>Cách tính tiêu cự quy đổi</h2>
<p><b>Tiêu cự quy đổi = tiêu cự ghi trên lens × hệ số crop.</b></p>
<ul>
<li>Canon APS-C (60D, 70D, 600D, 700D, 7D…): <b>1.6x</b></li>
<li>Nikon, Sony APS-C: <b>1.5x</b></li>
<li>Máy fullframe (5D, 6D…): 1x, không cần nhân.</li>
</ul>
<h2>Bảng quy đổi trên máy crop Canon (1.6x)</h2>
<ul>
<li>20-35mm → khoảng 32-56mm</li>
<li>24mm → khoảng 38mm</li>
<li>30mm → khoảng 48mm</li>
<li>35mm → khoảng 56mm</li>
<li><b>50mm → khoảng 80mm</b></li>
<li>85mm → khoảng 136mm</li>
<li>70-200mm → khoảng 112-320mm</li>
<li>75-300mm → khoảng 120-480mm</li>
</ul>
<h2>Lens EF-S có phải nhân 1.6 không?</h2>
<p>Có. Số ghi trên lens luôn là tiêu cự thật, kể cả lens làm riêng cho máy crop. Ví dụ lens kit EF-S 18-55mm cho góc nhìn như khoảng 29-88mm trên fullframe. Vì vậy 50mm của lens EF và 50mm của lens EF-S gắn trên cùng một máy crop cho góc nhìn như nhau.</p>
<h2>Lens nào gắn được máy nào?</h2>
<ul>
<li><b>Lens EF</b> (chấm đỏ ở ngàm): gắn được cả máy fullframe và máy crop Canon DSLR.</li>
<li><b>Lens EF-S</b> (ô vuông trắng ở ngàm): chỉ gắn máy crop Canon.</li>
<li><b>Lens hãng khác làm cho máy crop</b> như Sigma DC, Tamron Di II: nên dùng với máy crop, vì vùng hình của lens không phủ hết cảm biến fullframe.</li>
</ul>
<h2>Nhân tiêu cự lợi hay hại?</h2>
<ul>
<li><b>Lợi khi chụp xa:</b> lens tele trên máy crop cho khung hình chặt hơn, dễ chụp chim, thể thao, sân khấu khi chưa có lens dài.</li>
<li><b>Bất lợi khi chụp góc rộng:</b> lens 24mm trên máy crop chỉ còn góc nhìn như khoảng 38mm, khó lấy hết khung cảnh hay phòng hẹp.</li>
</ul>
<h2>Chọn lens cho máy crop thế nào?</h2>
<ul>
<li><b>Chân dung:</b> 50mm, góc nhìn như khoảng 80mm. Chụp trong phòng nhỏ sẽ phải lùi ra xa.</li>
<li><b>Hằng ngày, gần với góc nhìn 50mm trên fullframe:</b> lens 30mm hoặc 35mm.</li>
<li><b>Đa dụng:</b> zoom bắt đầu từ 17mm hoặc 18mm, như 17-50mm, 18-55mm.</li>
<li><b>Phong cảnh, kiến trúc:</b> cần lens siêu rộng cho crop như EF-S 10-18mm.</li>
</ul>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>Không có chuyện "zoom thật", chỉ là góc nhìn thay đổi. Đừng nhầm giữa tiêu cự và góc nhìn.</li>
<li>Crop rất lợi khi chụp tele, nhất là với người chưa có lens dài.</li>
<li>Góc rộng là điểm yếu rõ của crop.</li>
<li>Hiểu cách quy đổi giúp chọn lens chính xác hơn.</li>
<li>Quan trọng là dùng đúng mục đích, không phải fullframe hay crop tốt hơn. Đọc thêm: <a href="/bai-viet/fullframe-co-giup-anh-dep-hon">Fullframe có giúp ảnh đẹp hơn không?</a></li>
</ul>
<p>Chưa chắc lens nào hợp máy mình, nhắn A Chề qua trang <a href="/tu-van">tư vấn</a> hoặc mang máy tới 65/12 Trần Văn Dư, P.13, Tân Bình để gắn thử. Các lens đang có nằm ở mục <a href="/hang-con?loai=Lens">Hàng còn → Lens</a>; đồ mua ở A Chề có bao test và bảo hành theo <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Lens 50mm gắn máy crop Canon thành bao nhiêu?', 'Tiêu cự thật vẫn là 50mm, nhưng góc nhìn tương đương khoảng 80mm trên fullframe, vì máy crop Canon có hệ số 1.6x (50 × 1.6 = 80).'),
            ('Lens EF-S có gắn được máy fullframe Canon không?', 'Không. Lens EF-S chỉ gắn máy crop Canon. Lens EF thì gắn được cả máy fullframe và máy crop Canon DSLR.'),
            ('Lens EF-S có phải nhân 1.6 không?', 'Có. Số ghi trên lens luôn là tiêu cự thật, nên lens EF-S 18-55mm trên máy crop Canon cho góc nhìn như khoảng 29-88mm trên fullframe.'),
        ],
    ),
    dict(
        slug='canon-70d-co-dang-mua-khong',
        title='Canon 70D có đáng mua không? Thông số và lưu ý khi mua cũ',
        desc='Canon 70D cũ có đáng mua? Thông số chuẩn theo Canon: 20.2MP, Dual Pixel AF, 19 điểm cross-type, 7 fps, màn cảm ứng lật xoay, Wi-Fi. Lỗi hay gặp khi mua cũ.',
        date='2026-12-03', ig='https://www.instagram.com/ache.canonlibrary/p/DehYEh8En7A/',
        hero_kw=['canon 70d', 'canon 80d', 'canon 60d'], rel_kw=['canon 70d', 'canon 80d', 'canon 60d', 'lens 55-250 is', '50f1.8'],
        answer='<b>Canon 70D</b> là máy crop APS-C bán chuyên (dòng 2 số) ra mắt năm 2013, cảm biến <b>20.2MP</b>, <b>19 điểm lấy nét đều cross-type</b>, chụp liên tiếp <b>7 khung/giây</b>, màn hình <b>cảm ứng lật xoay</b> và có <b>Wi-Fi</b>. Điểm đáng giá nhất là <b>Dual Pixel CMOS AF</b> giúp lấy nét mượt khi quay video và chụp bằng màn hình. Hợp với người muốn vừa chụp vừa quay, cần máy cầm chắc tay hơn dòng 3 số.',
        body='''
<h2>Thông số chính của Canon 70D</h2>
<ul>
<li><b>Ra mắt:</b> 2/7/2013.</li>
<li><b>Cảm biến:</b> CMOS APS-C khoảng 22.5 × 15.0 mm, <b>20.2 MP</b>, ảnh lớn nhất 5472 × 3648. Hệ số crop 1.6x.</li>
<li><b>Chip xử lý:</b> DIGIC 5+.</li>
<li><b>ISO:</b> 100 – 12800, mở rộng đến 25600.</li>
<li><b>Lấy nét qua kính ngắm:</b> 19 điểm, tất cả đều cross-type.</li>
<li><b>Lấy nét khi dùng màn hình (Live View) và quay phim:</b> Dual Pixel CMOS AF.</li>
<li><b>Tốc độ màn trập:</b> 30 giây – 1/8000 giây; đồng bộ đèn 1/250 giây.</li>
<li><b>Chụp liên tiếp:</b> khoảng 7 khung/giây.</li>
<li><b>Màn hình:</b> 3.0 inch, khoảng 1.04 triệu điểm, cảm ứng, lật xoay đa hướng.</li>
<li><b>Video:</b> Full HD 1920 × 1080 (30p/25p/24p), HD 720 ở 60p/50p; định dạng MOV (H.264).</li>
<li><b>Kết nối:</b> Wi-Fi tích hợp (điều khiển từ xa bằng app EOS Remote trên điện thoại), cổng mic 3.5mm, Mini HDMI. Không có cổng tai nghe.</li>
<li><b>Đèn flash:</b> có flash trong (GN khoảng 12 ở ISO 100) và hotshoe gắn đèn ngoài.</li>
<li><b>Ngàm:</b> Canon EF / EF-S. Thẻ nhớ SD / SDHC / SDXC.</li>
<li><b>Pin:</b> LP-E6, khoảng 920 ảnh qua kính ngắm (chuẩn CIPA).</li>
<li><b>Trọng lượng:</b> khoảng 755 g kèm pin và thẻ; kích thước khoảng 139 × 104 × 79 mm.</li>
</ul>
<p>Lưu ý: ở một số thị trường Canon có bán bản <b>70D (N) không có Wi-Fi</b>. Khi mua cũ nên vào menu kiểm tra có mục Wi-Fi hay không.</p>
<h2>70D mạnh ở điểm nào?</h2>
<ul>
<li><b>Dual Pixel CMOS AF:</b> 70D là máy đầu tiên của Canon có công nghệ này. Lấy nét bằng màn hình nhanh và mượt hơn hẳn các đời trước, rất hợp quay video, vlog, quay sản phẩm.</li>
<li><b>Màn hình cảm ứng lật xoay:</b> chạm để chọn điểm nét, xoay màn để tự quay hoặc chụp góc thấp, góc cao.</li>
<li><b>19 điểm cross-type, 7 fps:</b> đủ để chụp chuyển động, trẻ con chạy nhảy, thể thao nhẹ.</li>
<li><b>Có cổng mic:</b> gắn mic rời để thu tiếng tốt hơn khi quay.</li>
<li><b>Dùng pin LP-E6</b> giống 60D, 80D, 5D Mark II/III, 6D: dễ tìm, dùng chung được.</li>
</ul>
<h2>So với 60D và 80D thì sao?</h2>
<ul>
<li><b>60D:</b> 18MP, 9 điểm lấy nét cross-type, khoảng 5.3 fps, màn hình lật xoay nhưng <b>không cảm ứng</b>, không Wi-Fi, không có Dual Pixel AF. Rẻ hơn, hợp người chủ yếu chụp ảnh.</li>
<li><b>70D:</b> thêm Dual Pixel AF, màn cảm ứng, Wi-Fi, lấy nét nhiều điểm hơn. Hợp người vừa chụp vừa quay.</li>
<li><b>80D:</b> 24.2MP, 45 điểm cross-type, DIGIC 6, có thêm cổng tai nghe. Mạnh hơn nhưng giá cao hơn.</li>
</ul>
<p>Muốn hiểu thứ tự các dòng 2 số, 3 số, 4 số của Canon, xem bài <a href="/bai-viet/canon-d-map-cac-dong-may-anh-canon-dslr">Canon D Map</a>.</p>
<h2>Lỗi hay gặp khi mua 70D cũ</h2>
<p>Theo kinh nghiệm A Chề kiểm máy, 70D đời này hay gặp:</p>
<ul>
<li>Cao su grip bong sau thời gian dài.</li>
<li>Pin LP-E6 chai.</li>
<li>Bụi cảm biến.</li>
<li>Màn hình trầy xước.</li>
<li>Bánh xe xoay mòn, nút chụp mòn.</li>
<li>Khe thẻ SD tiếp xúc kém.</li>
<li>Flash bật lên yếu.</li>
</ul>
<p>Khi đi xem máy nên thử hết các mục trên, thêm phần cảm ứng màn hình và Wi-Fi. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</p>
<h2>Lens nên dùng với 70D</h2>
<ul>
<li>Canon EF-S 17-55mm f/2.8 IS USM</li>
<li>Canon EF 50mm f/1.8 STM</li>
<li>Canon EF-S 24mm f/2.8 STM</li>
<li>Canon EF-S 55-250mm IS STM</li>
<li>Canon EF-S 10-18mm IS STM</li>
</ul>
<p>Lens có motor <b>STM</b> lấy nét êm, đi với Dual Pixel AF khi quay video rất hợp.</p>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>70D hợp người muốn một máy crop vừa chụp ảnh vừa quay video, cần lấy nét bằng màn hình mượt.</li>
<li>Nếu chỉ chụp ảnh và muốn tiết kiệm, 60D vẫn dùng tốt; nếu cần cảm biến và lấy nét mạnh hơn thì lên 80D.</li>
<li>Mua cũ nên ưu tiên máy còn màn cảm ứng nhạy, grip chưa bong và pin còn tốt.</li>
</ul>
<p>Hỏi A Chề xem hôm nay shop có 70D không, hoặc nhờ tư vấn chọn giữa 60D, 70D, 80D qua trang <a href="/tu-van">tư vấn chọn máy</a>. Ghé shop ở 65/12 Trần Văn Dư, P.13, Tân Bình để cầm thử. Máy mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Canon 70D có quay video được không?', 'Có. 70D quay Full HD 1920 × 1080 (30p/25p/24p), có Dual Pixel CMOS AF để lấy nét mượt khi quay, có cổng mic 3.5mm và màn hình cảm ứng lật xoay.'),
            ('Canon 70D có Wi-Fi không?', 'Bản 70D thường có Wi-Fi tích hợp, điều khiển được bằng app EOS Remote. Ở một số thị trường có bản 70D (N) không có Wi-Fi, nên kiểm tra menu khi mua cũ.'),
            ('Canon 70D khác 60D thế nào?', '70D có cảm biến 20.2MP (60D là 18MP), 19 điểm lấy nét cross-type (60D là 9 điểm), chụp khoảng 7 fps, thêm Dual Pixel AF, màn hình cảm ứng và Wi-Fi.'),
        ],
    ),
    dict(
        slug='lens-canon-ef-55-200mm-co-nen-mua',
        title='Lens Canon EF 55-200mm II USM: thông số, có nên mua?',
        desc='Lens tele Canon EF 55-200mm f/4.5-5.6 II USM: thông số chuẩn theo Canon, dùng được cả fullframe và crop, khác gì 55-250 IS, lỗi hay gặp khi mua cũ.',
        date='2026-12-03', ig='https://www.instagram.com/ache.canonlibrary/p/DemDuEDG82c/',
        hero_kw=['lens 55-200'], rel_kw=['lens 55-200', 'lens 55-250 is ii', 'lens 55-250 is', 'canon 60d', 'canon 80d'],
        answer='<b>Canon EF 55-200mm f/4.5-5.6 II USM</b> là lens tele zoom ngàm EF, gắn được cả máy <b>fullframe lẫn crop</b>, nặng chỉ khoảng <b>310 g</b>, lấy nét bằng motor Micro USM. Lens <b>không có chống rung</b> nên cần chụp tốc độ nhanh. Hợp người mới muốn có lens tele giá rẻ để chụp chân dung xa, động vật, phong cảnh xa.',
        body='''
<h2>Thông số Canon EF 55-200mm f/4.5-5.6 II USM</h2>
<ul>
<li><b>Ra mắt:</b> tháng 9/2003 (theo Canon Camera Museum).</li>
<li><b>Ngàm:</b> Canon EF, dùng được cho máy <b>Full Frame và APS-C</b>.</li>
<li><b>Tiêu cự:</b> 55-200mm; trên máy crop 1.6x tương đương khoảng <b>88-320mm</b>.</li>
<li><b>Khẩu độ:</b> tối đa f/4.5–5.6, nhỏ nhất f/22–27.</li>
<li><b>Cấu trúc:</b> 13 thấu kính / 13 nhóm.</li>
<li><b>Số lá khẩu:</b> 6.</li>
<li><b>Lấy nét gần nhất:</b> 1.2 m; độ phóng đại tối đa 0.21x.</li>
<li><b>Motor lấy nét:</b> Micro USM.</li>
<li><b>Chống rung:</b> không có.</li>
<li><b>Filter:</b> 52 mm.</li>
<li><b>Kích thước:</b> khoảng 70.4 × 97.3 mm; <b>trọng lượng:</b> khoảng 310 g.</li>
<li><b>Zoom:</b> ống kính thò ra khi zoom.</li>
</ul>
<h2>Lens 55-200 hợp chụp gì?</h2>
<ul>
<li>Chân dung xa, tách nền nhờ tiêu cự dài.</li>
<li>Động vật, thú cưng, chim ở khoảng cách vừa.</li>
<li>Thể thao nhẹ, sự kiện ngoài trời đủ sáng.</li>
<li>Phong cảnh xa, chụp nén hậu cảnh.</li>
</ul>
<h2>Lưu ý khi dùng</h2>
<ul>
<li><b>Không có chống rung:</b> ở 200mm nên để tốc độ màn trập nhanh (ví dụ 1/250 trở lên với máy crop) để ảnh không bị rung tay. Thiếu sáng thì tăng ISO.</li>
<li><b>Khẩu độ f/4.5–5.6:</b> chụp trong nhà tối sẽ khó; lens này hợp nhất khi chụp ngoài trời.</li>
<li>Nhẹ, gọn, dễ mang theo đi du lịch làm lens tele phụ.</li>
</ul>
<h2>55-200 khác 55-250 IS thế nào?</h2>
<ul>
<li><b>EF 55-200:</b> ngàm EF nên gắn được cả máy fullframe (5D, 6D…) lẫn crop. Không chống rung.</li>
<li><b>EF-S 55-250 IS:</b> ngàm EF-S, <b>chỉ dùng cho máy crop</b>. Có chống rung IS và tiêu cự dài hơn, dễ chụp tay hơn.</li>
<li>Dùng máy crop và hay chụp tay → 55-250 IS dễ dùng hơn. Có hoặc sắp lên máy fullframe → 55-200 dùng được cho cả hai.</li>
</ul>
<h2>Lỗi hay gặp khi mua 55-200 cũ</h2>
<ul>
<li>Theo kinh nghiệm A Chề: <b>motor AF yếu hoặc kẹt cơ chế lấy nét</b> sau thời gian dài sử dụng.</li>
<li>Khi thử nên zoom hết dải 55 → 200, lấy nét gần xa nhiều lần, nghe tiếng motor và xem có lúc nào khựng không.</li>
<li>Soi kính xem có mốc, bụi, trầy. Checklist đầy đủ ở bài <a href="/bai-viet/can-test-gi-khi-mua-may-anh-cu">Cách test máy ảnh cũ trước khi mua</a>.</li>
</ul>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>Đây là lens tele nhập môn gọn nhẹ, hợp người mới muốn thử tiêu cự dài mà không tốn nhiều.</li>
<li>Ưu điểm lớn là ngàm EF: sau này lên máy fullframe vẫn dùng tiếp được.</li>
<li>Muốn hiểu vì sao lens quan trọng, đọc thêm <a href="/bai-viet/lens-va-body-cai-nao-quan-trong-hon">Lens và body: cái nào quan trọng hơn?</a></li>
</ul>
<p>Lens 55-200 và các lens tele khác đang bán ở bên dưới. Cần tư vấn ghép lens với máy, nhắn A Chề qua trang <a href="/tu-van">tư vấn</a> hoặc ghé 65/12 Trần Văn Dư, P.13, Tân Bình để gắn thử. Đồ mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Lens Canon EF 55-200mm có dùng cho máy fullframe được không?', 'Được. EF 55-200mm f/4.5-5.6 II USM là ngàm EF nên gắn được cả máy fullframe và máy crop APS-C.'),
            ('Lens 55-200 có chống rung không?', 'Không. Lens không có chống rung, nên khi chụp ở 200mm cần để tốc độ màn trập nhanh để tránh rung tay.'),
            ('Nên mua 55-200 hay 55-250 IS?', 'Dùng máy crop và hay chụp tay thì 55-250 IS dễ dùng hơn vì có chống rung và dài hơn, nhưng chỉ gắn được máy crop. Có hoặc sắp lên fullframe thì 55-200 dùng được cho cả hai.'),
        ],
    ),
    dict(
        slug='canon-d-map-cac-dong-may-anh-canon-dslr',
        title='Canon D Map: phân biệt các dòng máy ảnh Canon DSLR',
        desc='Bản đồ Canon D: phân biệt dòng 4 số, 3 số, 2 số, 7D, 5D, 6D, 1D. Đọc tên model là biết máy nhập môn hay bán chuyên. Giải thích dễ hiểu từ A Chề Camera.',
        date='2026-11-30', ig='https://www.instagram.com/ache.canonlibrary/p/DV8c2_MGKYy/',
        hero_kw=['canon 60d', 'canon 7d', 'canon 6d'], rel_kw=['canon 600d', 'canon 60d', 'canon 7d mark ii', 'canon 6d', 'canon 5d mark iii', 'canon 1d mark iv'],
        answer='<b>Canon D Map</b> là cách cộng đồng gọi hệ thống phân loại máy ảnh DSLR Canon dựa trên tên model có chữ "D". Quy tắc dễ nhớ: <b>4 số</b> (1000D…) là nhập môn, <b>3 số</b> (600D…) là phổ thông, <b>2 số</b> (60D, 80D…) là bán chuyên, <b>7D</b> là APS-C cao cấp; còn <b>5D, 6D và 1D</b> là các dòng chuyên nghiệp/bán chuyên cảm biến lớn.',
        body='''
<h2>Canon D Map là gì?</h2>
<ul>
<li>Canon D Map là cách cộng đồng người dùng gọi <b>hệ thống phân loại các dòng máy ảnh DSLR của Canon</b> dựa trên tên model có chữ "D".</li>
<li>Hệ thống này giúp bạn hiểu nhanh <b>vị trí của từng dòng máy</b> trong hệ sinh thái Canon, từ đó so sánh và chọn máy dễ hơn.</li>
</ul>
<h2>Các dòng máy Canon D phổ biến</h2>
<ul>
<li><b>Dòng nhập môn (4 số):</b> 1000D, 1100D, 1200D, 1300D, 1500D, 2000D.</li>
<li><b>Dòng phổ thông (3 số):</b> 450D, 500D, 550D, 600D, 650D, 700D, 750D, 800D, 850D.</li>
<li><b>Dòng bán chuyên (2 số):</b> 20D, 30D, 40D, 50D, 60D, 70D, 80D, 90D.</li>
<li><b>Dòng APS-C cao cấp:</b> 7D, 7D Mark II.</li>
<li><b>Dòng Full Frame phổ biến:</b> 5D, 5D Mark II, 5D Mark III, 5D Mark IV; 6D, 6D Mark II.</li>
<li><b>Dòng chuyên nghiệp:</b> 1D series, 1Ds series, 1D X series.</li>
</ul>
<h2>Cách nhận biết qua tên model</h2>
<p>Tên model của Canon thường phản ánh <b>vị trí</b> của máy trong hệ thống sản phẩm:</p>
<ul>
<li><b>Dòng 4 số</b> thường là máy nhập môn, hướng đến người mới bắt đầu.</li>
<li><b>Dòng 3 số</b> là các máy phổ thông, có nhiều tính năng hơn và được nhiều người sử dụng.</li>
<li><b>Dòng 2 số</b> là các máy bán chuyên, hiệu năng mạnh hơn và nhiều tính năng nâng cao.</li>
<li><b>Dòng 1 số</b> như 7D là APS-C cao cấp, hướng đến tốc độ và hiệu suất.</li>
</ul>
<p>Các dòng <b>5D, 6D và 1D</b> có định hướng sử dụng khác nhau, phục vụ chụp chuyên nghiệp hoặc bán chuyên.</p>
<h2>Cảm biến của từng dòng</h2>
<ul>
<li><b>Crop APS-C:</b> toàn bộ dòng 4 số, 3 số, 2 số và 7D / 7D Mark II.</li>
<li><b>Full Frame:</b> dòng 5D, 6D, 1Ds và 1D X.</li>
<li><b>Lưu ý dòng 1D đời cũ:</b> 1D đến 1D Mark IV dùng cảm biến <b>APS-H</b> (hệ số crop 1.3x), nằm giữa APS-C và Full Frame.</li>
</ul>
<p>Muốn hiểu thêm cảm biến lớn có thật sự giúp ảnh đẹp hơn không, đọc bài <a href="/bai-viet/fullframe-co-giup-anh-dep-hon">Fullframe có giúp ảnh đẹp hơn không?</a></p>
<h2>Cùng một máy nhưng khác tên</h2>
<p>Dòng 3 số và 4 số được Canon đặt tên khác nhau theo thị trường: ở Mỹ gọi là <b>Rebel</b>, ở Nhật gọi là <b>Kiss</b>. Ví dụ <b>Canon 500D</b> cũng chính là <b>Rebel T1i</b> và <b>Kiss X3</b>. Nên khi thấy máy "Kiss X3" thì đó là 500D, không phải một dòng khác.</p>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>A Chề làm bản đồ này để bạn hiểu nhanh các dòng máy Canon DSLR đang có.</li>
<li>Từ đó dễ chọn một chiếc máy phù hợp với nhu cầu của mình.</li>
<li>Đây chỉ là nội dung tham khảo: nên đến shop để được tư vấn sâu hơn từng máy.</li>
</ul>
<p>Chưa biết chọn dòng nào? Nhắn A Chề qua trang <a href="/tu-van">tư vấn chọn máy</a>, hoặc ghé shop ở 65/12 Trần Văn Dư, P.13, Tân Bình để cầm thử. Máy mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng, xem <a href="/chinh-sach">chính sách</a>.</p>
''',
        faq=[
            ('Canon D Map là gì?', 'Là cách cộng đồng gọi hệ thống phân loại các dòng máy ảnh DSLR Canon dựa trên tên model có chữ "D", giúp hiểu vị trí từng dòng máy để so sánh và chọn máy dễ hơn.'),
            ('Máy Canon 2 số và 3 số khác nhau thế nào?', 'Dòng 3 số (như 600D) là máy phổ thông; dòng 2 số (như 60D, 80D) là máy bán chuyên với hiệu năng mạnh hơn và nhiều tính năng nâng cao hơn.'),
            ('Dòng Canon nào là Full Frame?', 'Các dòng 5D, 6D, 1Ds và 1D X là Full Frame. Dòng 4 số, 3 số, 2 số và 7D dùng cảm biến crop APS-C; 1D đến 1D Mark IV dùng cảm biến APS-H.'),
        ],
    ),
    dict(
        slug='mau-anh-la-gi',
        title='Màu ảnh là gì? Hiểu đúng về màu sắc trong nhiếp ảnh',
        desc='Màu ảnh là gì, do đâu mà máy khác nhau cho màu khác nhau? Tone màu, độ bão hoà, độ chuyển màu và sự thật về "màu hãng" Canon, Nikon, Sony. Từ A Chề Camera.',
        date='2026-11-30', ig='https://www.instagram.com/ache.canonlibrary/p/DV8qkVNCM65/',
        hero_kw=['canon 6d', 'canon 5d mark ii', '50f1.8'], rel_kw=['canon 6d', 'canon 5d mark ii', '50f1.8', 'canon 80d'],
        answer='Màu ảnh là cách <b>máy ảnh ghi lại và tái hiện màu sắc của ánh sáng</b> trong bức ảnh. Màu chịu ảnh hưởng của cảm biến, chip xử lý, cân bằng trắng, Picture Style, ống kính, ánh sáng và hậu kỳ, nên cùng một cảnh nhưng khác máy hoặc khác cài đặt thì màu có thể khác nhau. Phần lớn màu ảnh hiện nay đều <b>chỉnh lại được bằng hậu kỳ</b>.',
        body='''
<h2>Màu ảnh được tạo nên từ đâu?</h2>
<p>Màu ảnh là cách máy ảnh ghi lại và tái hiện màu sắc của ánh sáng trong bức ảnh. Nó được tạo nên từ nhiều yếu tố:</p>
<ul>
<li>Cảm biến của máy ảnh</li>
<li>Chip xử lý hình ảnh</li>
<li>Cân bằng trắng (White Balance)</li>
<li>Picture Style / Color Profile</li>
<li>Ống kính</li>
<li>Ánh sáng môi trường</li>
<li>Cách hậu kỳ ảnh</li>
</ul>
<p>Vì vậy cùng một cảnh, nhưng dùng máy khác nhau hoặc cài đặt khác nhau thì <b>màu ảnh có thể khác nhau</b>.</p>
<h2>3 yếu tố của màu ảnh</h2>
<p>Trong thực tế, "màu ảnh" thường được nhắc đến theo 3 yếu tố:</p>
<ul>
<li><b>Tone màu:</b> cảm giác màu tổng thể của ảnh, ví dụ ấm, lạnh, trung tính.</li>
<li><b>Độ bão hoà màu (Saturation):</b> màu đậm hay nhạt.</li>
<li><b>Độ chuyển màu (Color transition):</b> màu chuyển từ vùng này sang vùng khác có mượt hay không.</li>
</ul>
<h2>Sự thật về "màu hãng"</h2>
<p>Nhiều người hay nói về màu đặc trưng của từng hãng, ví dụ:</p>
<ul>
<li><b>Canon:</b> màu da ấm, dễ chịu.</li>
<li><b>Nikon:</b> màu đậm, contrast cao.</li>
<li><b>Sony:</b> trung tính, dễ hậu kỳ.</li>
</ul>
<p>Thực tế, phần lớn màu ảnh hiện nay <b>có thể chỉnh lại bằng hậu kỳ</b>, nên đừng chọn máy chỉ vì "màu hãng".</p>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>Màu ảnh quan trọng, nhưng ánh sáng và bố cục còn quan trọng hơn.</li>
<li>Máy khác nhau có màu khác nhau, nhưng đa phần đều chỉnh lại được.</li>
<li>Người mới thường quá chú ý vào "màu hãng" mà quên mất kỹ thuật chụp.</li>
<li>Hiểu màu ảnh giúp bạn kiểm soát ảnh tốt hơn khi chụp và khi hậu kỳ.</li>
</ul>
<p>Muốn đổi tông màu nhanh mà không cần biết hậu kỳ? Dùng thử <a href="/chinh-mau">web chỉnh màu miễn phí</a> của A Chề: tải ảnh lên, chọn tông màu mẫu là xong. Đọc thêm <a href="/bai-viet/yeu-to-quyet-dinh-chat-luong-hinh-anh">những yếu tố quyết định chất lượng hình ảnh</a>.</p>
''',
        faq=[
            ('Màu ảnh là gì?', 'Màu ảnh là cách máy ảnh ghi lại và tái hiện màu sắc của ánh sáng trong bức ảnh, chịu ảnh hưởng của cảm biến, chip xử lý, cân bằng trắng, Picture Style, ống kính, ánh sáng môi trường và hậu kỳ.'),
            ('Vì sao cùng một cảnh mà mỗi máy cho màu khác nhau?', 'Vì màu ảnh phụ thuộc vào cảm biến, chip xử lý và cài đặt như cân bằng trắng, Picture Style. Máy khác hoặc cài đặt khác thì màu có thể khác nhau.'),
            ('Có nên chọn máy ảnh theo "màu hãng" không?', 'Không nên quá chú trọng. Phần lớn màu ảnh hiện nay có thể chỉnh lại bằng hậu kỳ; ánh sáng, bố cục và kỹ thuật chụp quan trọng hơn.'),
        ],
    ),
    dict(
        slug='can-test-gi-khi-mua-may-anh-cu',
        title='Cách test máy ảnh cũ trước khi mua',
        desc='Cách test, check máy ảnh cũ trước khi mua: checklist nhanh 5 phút và từng bước test cảm biến, lens, lấy nét, màn hình, pin, shutter count. Từ A Chề Camera.',
        date='2026-11-27', updated='2026-12-09', ig='https://www.instagram.com/ache.canonlibrary/p/DV8lB0yjsIL/',
        hero_kw=['5d mark iii', '6d', '5d mark ii'], rel_kw=['6d', '5d mark ii', '60d', '70d', '80d', '7d', '600d', '50f1.8'], rel_n=6,
        answer='Test máy ảnh cũ gồm 2 phần: <b>nhìn ngoại quan</b> (thân máy, cảm biến, lens, màn hình, pin) và <b>chụp thử</b> (lấy nét, nhiều mức ISO, nút bấm, flash, thẻ nhớ). Theo A Chề, <b>cảm biến và khả năng lấy nét</b> là hai bước quan trọng nhất.',
        body='''
<h2>Check nhanh máy ảnh cũ trong 5 phút</h2>
<p>Không có nhiều thời gian thì làm đủ 5 bước này trước, rồi mới test kỹ theo các mục bên dưới:</p>
<ol>
<li><b>Bật máy, nhìn tổng thể:</b> máy lên nguồn bình thường, không báo lỗi, thân máy không móp nứt.</li>
<li><b>Test cảm biến:</b> chỉnh khẩu f/16 đến f/22, chụp tường trắng, phóng to ảnh tìm chấm đen hoặc vệt.</li>
<li><b>Test lấy nét:</b> lấy nét gần và xa vài lần, phóng to ảnh xem nét đúng chỗ.</li>
<li><b>Bấm hết nút, xoay hết vòng:</b> nút nào sượng, không ăn là dấu hiệu máy dùng nhiều.</li>
<li><b>Xem màn hình và thẻ nhớ:</b> chụp vài tấm, xem lại ảnh trên màn, kiểm tra màn có tối, ám màu không.</li>
</ol>
<h2>Đi xem máy cũ nên mang theo gì?</h2>
<ul>
<li>Thẻ nhớ đúng loại máy dùng (SD hoặc CF tuỳ đời máy).</li>
<li>Điện thoại hoặc laptop để phóng to ảnh vừa chụp thử.</li>
<li>Lens của bạn, nếu đã có, để thử gắn với máy.</li>
</ul>
<h2>1. Xem ngoại hình thân máy</h2>
<ul>
<li>Tìm dấu móp, nứt, rơi, va đập ở các góc và đáy máy.</li>
<li>Xem cửa thẻ nhớ, nắp pin, các cổng cắm có đóng chắc không.</li>
<li>Xem cao su tay cầm có bong, mất không.</li>
<li>Xem chân tiếp xúc ở ngàm lens và chân đèn có gỉ, mòn bất thường không.</li>
</ul>
<h2>2. Test cảm biến máy ảnh thế nào?</h2>
<ul>
<li><b>Bụi, vết trên cảm biến:</b> chỉnh khẩu nhỏ (khoảng f/16 đến f/22), chụp một mảng tường trắng hoặc trời sáng đều, rồi phóng to ảnh tìm chấm đen, vệt.</li>
<li><b>Điểm chết, điểm sáng:</b> đậy nắp lens, chụp một tấm tối hoàn toàn rồi phóng to tìm chấm sáng hoặc chấm màu.</li>
<li><b>Nhiễu:</b> chụp cùng một cảnh ở nhiều mức ISO để xem ảnh có sọc hay mảng màu lạ không.</li>
</ul>
<p>Đừng dùng tay hay khăn chạm vào cảm biến để lau thử.</p>
<h2>3. Test lens đi kèm</h2>
<ul>
<li>Soi đèn qua hai đầu lens để tìm mốc, rễ tre, bụi nhiều, trầy kính.</li>
<li>Xoay vòng zoom và vòng nét xem có sượng, kẹt không.</li>
<li>Chụp ở nhiều mức khẩu để chắc lá khẩu đóng mở bình thường.</li>
<li>Bật lấy nét tự động (và chống rung nếu lens có) để nghe tiếng và xem phản hồi.</li>
</ul>
<h2>4. Test lấy nét</h2>
<ul>
<li>Lấy nét gần, vừa, xa và phóng to ảnh xem có nét đúng chỗ đã chọn không.</li>
<li>Thử từng điểm lấy nét qua ống ngắm, nhất là các điểm ngoài rìa.</li>
<li>Nếu máy có Live View thì thử lấy nét cả trên màn hình.</li>
</ul>
<h2>5. Màn hình, pin, thẻ nhớ, nút bấm</h2>
<ul>
<li><b>Màn hình:</b> tìm điểm chết, ám màu, lỗi hiển thị. Màn xoay lật thì xoay thử nhiều góc, màn cảm ứng thì chạm thử.</li>
<li><b>Pin và sạc:</b> cắm sạc xem có vào điện không, dùng thử xem pin có tụt nhanh bất thường không.</li>
<li><b>Thẻ nhớ:</b> gắn thẻ, chụp vài tấm, xem lại để chắc máy ghi và đọc được.</li>
<li><b>Nút bấm, vòng xoay:</b> bấm hết các nút, xoay các vòng chỉnh thông số.</li>
<li><b>Flash và quay phim:</b> bật flash cóc nếu máy có, quay thử một đoạn nếu máy hỗ trợ quay.</li>
</ul>
<h2>6. Shutter count bao nhiêu thì ổn?</h2>
<p>Shutter count là số lần màn trập đã chụp, giúp ước lượng máy dùng nhiều hay ít. Nhiều máy Canon DSLR không hiện số này trong menu, phải dùng phần mềm để đọc. Con số này <b>chỉ để tham khảo</b>, vì màn trập có thể đã được thay mới. Nên xem cùng tình trạng thực tế của máy.</p>
<h2>Kinh nghiệm riêng của A Chề</h2>
<ul>
<li>Kiểm tra kỹ người bán trước khi cọc tiền, ưu tiên giao dịch trực tiếp.</li>
<li>Cảm biến và khả năng lấy nét là hai bước rất quan trọng khi test máy.</li>
<li>Bấm thử kỹ các nút để tránh lỗi do dùng lâu năm.</li>
<li>Ngoại hình đẹp chưa chắc bên trong còn hoạt động tốt.</li>
<li>Mua máy từ nơi bán uy tín giúp giảm rủi ro khi chọn máy cũ.</li>
</ul>
<h2>Mua máy cũ ở A Chề thì sao?</h2>
<p>Mỗi máy ở A Chề Camera đều được chụp ảnh thật và test trước khi đăng. Bạn được <b>bao test 3 ngày</b> kể từ ngày nhận, hết 3 ngày còn <b>bảo hành thêm 1 tháng</b>. Ở xa thì ship COD toàn quốc, mở hàng kiểm tra với shipper. Xem <a href="/chinh-sach">chính sách mua hàng</a>, <a href="/hang-con">máy ảnh đang còn tại shop</a> hoặc <a href="/tu-van">nhờ A Chề chọn máy</a>.</p>
''',
        faq=[
            ('Check nhanh máy ảnh cũ trong 5 phút thế nào?', 'Bật máy xem tổng thể, test cảm biến bằng cách chụp tường trắng ở khẩu f/16 đến f/22, test lấy nét gần và xa, bấm hết nút và xoay hết vòng, rồi chụp vài tấm xem lại trên màn hình.'),
            ('Cách test máy ảnh cũ gồm những bước nào?', 'Xem ngoại hình, test cảm biến, test lens, test lấy nét, kiểm tra màn hình, pin, thẻ nhớ, nút bấm, flash và xem shutter count để tham khảo.'),
            ('Làm sao biết cảm biến máy ảnh có bụi?', 'Chỉnh khẩu nhỏ khoảng f/16 đến f/22, chụp mảng tường trắng hoặc trời sáng đều rồi phóng to ảnh tìm chấm đen, vệt.'),
            ('Shutter count thấp có chắc là máy ít dùng không?', 'Không chắc. Shutter count chỉ để tham khảo vì màn trập có thể đã được thay mới.'),
            ('Bước nào quan trọng nhất khi test máy ảnh cũ?', 'Theo kinh nghiệm của A Chề, kiểm tra cảm biến và khả năng lấy nét là hai bước quan trọng nhất.'),
        ],
    ),
    dict(
        slug='fullframe-co-giup-anh-dep-hon',
        title='Fullframe có giúp ảnh đẹp hơn không? Sự thật về cảm biến fullframe',
        desc='Máy fullframe có thật sự chụp đẹp hơn máy crop? Ưu điểm của cảm biến fullframe, khi nào nên nâng cấp, và vì sao ảnh đẹp không chỉ đến từ cảm biến.',
        date='2026-11-27', ig='https://www.instagram.com/ache.canonlibrary/p/DerUL1TjG3Q/',
        hero_kw=['5d mark iii', '6d', '5d mark ii'], rel_kw=['6d', '5d mark ii', '5d mark iii', '5d'],
        answer='Fullframe <b>giúp chụp dễ đẹp hơn</b> nhờ cảm biến lớn: thu sáng tốt, ít noise khi thiếu sáng, dải sáng tối rộng và dễ xoá phông. Nhưng fullframe <b>không tự tạo ra ảnh đẹp</b>. Ánh sáng, bố cục và kỹ năng vẫn quyết định. Máy crop vẫn đủ tốt cho đa số nhu cầu nếu biết cách dùng.',
        body='''
<h2>Vì sao fullframe chụp "xịn" hơn?</h2>
<ul>
<li>Fullframe có cảm biến lớn hơn máy crop.</li>
<li>Thu sáng tốt hơn, ít noise hơn trong điều kiện thiếu sáng.</li>
<li>Độ chuyển vùng sáng tối (dynamic range) thường tốt hơn.</li>
<li>Dễ tạo độ xoá phông hơn với cùng tiêu cự và khẩu độ.</li>
<li>Góc nhìn rộng "đúng tiêu cự" hơn.</li>
<li>Đổi lại, giá thành cao hơn ở cả body lẫn lens.</li>
</ul>
<h2>Sự thật về cảm biến fullframe</h2>
<p>Fullframe mang lại lợi thế về kỹ thuật: thu sáng, kiểm soát noise và độ chuyển màu tốt hơn. Tuy nhiên, "ảnh đẹp" không chỉ đến từ cảm biến. Nếu ánh sáng kém, bố cục yếu hoặc sai nét thì fullframe cũng không tạo ra ảnh đẹp.</p>
<p>Người mới thường bị hấp dẫn bởi fullframe vì nghĩ đó là "nâng cấp chất lượng". Thực tế, fullframe chỉ <b>mở rộng khả năng</b>, không thay thế kỹ năng.</p>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>Fullframe giúp dễ chụp đẹp hơn, nhưng không tự tạo ảnh đẹp.</li>
<li>Crop vẫn đủ tốt cho đa số nhu cầu nếu biết cách dùng.</li>
<li>Lợi ích rõ nhất của fullframe là khi chụp thiếu sáng và khi muốn xoá phông.</li>
<li>Đừng nâng cấp fullframe khi chưa tận dụng hết máy crop.</li>
<li>Ảnh đẹp đến từ ánh sáng và tư duy, không phải cảm biến.</li>
<li>Nâng cấp đúng thời điểm quan trọng hơn nâng cấp sớm.</li>
</ul>
<p>Muốn cầm thử máy fullframe trước khi quyết định? Ghé A Chề Camera ở 65/12 Trần Văn Dư, Tân Bình để test máy miễn phí, hoặc <a href="/tu-van">để lại nhu cầu</a> để A Chề tư vấn.</p>
''',
        faq=[
            ('Máy fullframe có chụp đẹp hơn máy crop không?', 'Fullframe giúp dễ chụp đẹp hơn nhờ thu sáng tốt, ít noise khi thiếu sáng, dynamic range tốt và dễ xoá phông. Nhưng ảnh đẹp vẫn phụ thuộc ánh sáng, bố cục và kỹ năng; máy crop vẫn đủ tốt cho đa số nhu cầu.'),
            ('Khi nào nên nâng cấp lên fullframe?', 'Khi đã tận dụng hết máy crop và thường xuyên cần chụp thiếu sáng hoặc cần xoá phông nhiều. Nâng cấp đúng thời điểm quan trọng hơn nâng cấp sớm.'),
        ],
    ),
    dict(
        slug='lens-va-body-cai-nao-quan-trong-hon',
        title='Lens và body máy ảnh: cái nào quan trọng hơn?',
        desc='Nên đầu tư lens hay body máy ảnh trước? So sánh vai trò của body và lens, khi nào lens quan trọng hơn, khi nào body đóng vai trò lớn. Kinh nghiệm từ A Chề.',
        date='2026-11-27', ig='https://www.instagram.com/ache.canonlibrary/p/Dd3w2kdCNvW/',
        hero_kw=['70-200', '17-50', '28-75', '50f1.8'], rel_kw=['70-200', '17-50', '28-75', '50f1.8', '50f1.4'],
        answer='Trong <b>đa số trường hợp, lens quan trọng hơn</b>: lens quyết định "chất ảnh" (độ nét, tương phản, xoá phông, lượng sáng vào cảm biến), còn body quyết định "trải nghiệm" (tốc độ, lấy nét, chụp thiếu sáng). Với thể thao, thiếu sáng hoặc cần lấy nét nhanh, body lại đóng vai trò lớn hơn.',
        body='''
<h2>Body và lens làm nhiệm vụ gì?</h2>
<p><b>Body:</b></p>
<ul>
<li>Cảm biến, xử lý ảnh, lấy nét, tốc độ.</li>
<li>Quyết định cách xử lý tín hiệu hình ảnh.</li>
<li>Thay đổi nhanh theo công nghệ; lens ổn định hơn.</li>
</ul>
<p><b>Lens:</b></p>
<ul>
<li>Độ nét, khẩu độ, màu sắc, khả năng tạo bokeh.</li>
<li>Quyết định ánh sáng đi vào cảm biến.</li>
<li>Thường có tuổi thọ sử dụng lâu hơn body.</li>
</ul>
<h2>Body và lens ảnh hưởng đến ảnh thế nào?</h2>
<p><b>Lens ảnh hưởng trực tiếp đến chất lượng hình ảnh đầu vào:</b> độ nét, độ tương phản, khả năng xoá phông và lượng ánh sáng. Trong khi đó, <b>body xử lý dữ liệu từ lens</b> và hỗ trợ về tốc độ, lấy nét, khả năng chụp thiếu sáng.</p>
<p>Người mới thường ưu tiên body vì thông số, nhưng nếu lens yếu thì ảnh vẫn không đạt chất lượng cao. Tuy nhiên, trong một số tình huống như chụp thể thao, thiếu sáng hoặc cần lấy nét nhanh, body lại đóng vai trò quan trọng hơn.</p>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>Lens quan trọng hơn trong đa số trường hợp chụp.</li>
<li>Đầu tư lens tốt là đầu tư lâu dài.</li>
<li>Body nên đủ dùng trước khi nghĩ đến nâng cấp.</li>
<li>Lens quyết định "chất ảnh", body quyết định "trải nghiệm".</li>
<li>Không có lens tốt, body xịn cũng khó phát huy.</li>
<li>Cân bằng theo nhu cầu, không nên tuyệt đối hoá một bên.</li>
</ul>
<p>Xem các lens đang có tại shop ở mục <a href="/hang-con?loai=Lens">Hàng còn → Lens</a>.</p>
''',
        faq=[
            ('Nên đầu tư lens hay body máy ảnh trước?', 'Trong đa số trường hợp nên ưu tiên lens, vì lens quyết định độ nét, tương phản, xoá phông và lượng sáng. Body nên đủ dùng trước khi nghĩ đến nâng cấp.'),
            ('Khi nào body quan trọng hơn lens?', 'Khi chụp thể thao, chụp thiếu sáng hoặc cần lấy nét nhanh, body đóng vai trò quan trọng hơn.'),
        ],
    ),
    dict(
        slug='yeu-to-quyet-dinh-chat-luong-hinh-anh',
        title='Những yếu tố quyết định chất lượng hình ảnh khi chụp máy ảnh',
        desc='Ánh sáng, lens, cảm biến, thiết lập chụp, lấy nét và xử lý ảnh: yếu tố nào ảnh hưởng chất lượng ảnh nhiều nhất? Phân tích từ A Chề Camera.',
        date='2026-11-27', ig='https://www.instagram.com/ache.canonlibrary/p/DeV26qcDA5J/',
        hero_kw=['50f1.8', '17-50', '6d'], rel_kw=['50f1.8', '50f1.4', '17-50', '60d', '6d'],
        answer='Chất lượng ảnh đến từ 6 yếu tố: <b>ánh sáng, lens, cảm biến, thiết lập chụp, lấy nét và xử lý ảnh</b>. Theo A Chề, <b>ánh sáng là nền tảng</b> và lens ảnh hưởng rõ hơn body trong đa số trường hợp. Người chụp mới là yếu tố quyết định cuối cùng.',
        body='''
<h2>6 yếu tố ảnh hưởng đến hình ảnh</h2>
<ul>
<li><b>Ánh sáng:</b> cường độ, hướng, màu sắc.</li>
<li><b>Lens:</b> độ sắc nét, khẩu độ, chất lượng quang học.</li>
<li><b>Cảm biến:</b> kích thước, khả năng xử lý noise.</li>
<li><b>Thiết lập chụp:</b> ISO, khẩu độ, tốc độ.</li>
<li><b>Lấy nét:</b> độ chính xác và vị trí điểm nét.</li>
<li><b>Xử lý ảnh:</b> Picture Style, hậu kỳ.</li>
</ul>
<h2>Phân tích từng yếu tố</h2>
<p>Chất lượng ảnh không đến từ một yếu tố riêng lẻ mà là sự kết hợp của nhiều yếu tố.</p>
<ul>
<li><b>Ánh sáng là nền tảng,</b> quyết định độ "đẹp" ngay từ đầu.</li>
<li><b>Lens ảnh hưởng trực tiếp đến độ nét và độ trong,</b> trong khi cảm biến quyết định khả năng giữ chi tiết và xử lý trong điều kiện khó.</li>
<li>Thiết lập chụp và lấy nét là yếu tố kiểm soát kỹ thuật, còn xử lý ảnh giúp hoàn thiện sản phẩm cuối.</li>
</ul>
<p>Người mới thường tập trung vào body, nhưng thực tế <b>chất lượng ảnh lại phụ thuộc nhiều hơn vào ánh sáng và lens</b>.</p>
<h2>Ý kiến của A Chề</h2>
<ul>
<li>Ánh sáng quyết định phần lớn chất lượng ảnh.</li>
<li>Lens ảnh hưởng rõ rệt hơn body trong đa số trường hợp.</li>
<li>Body xịn không cứu được ảnh sai nét hoặc ánh sáng xấu.</li>
<li>Thiết lập đúng quan trọng hơn thiết bị đắt tiền.</li>
<li>Hậu kỳ chỉ là hoàn thiện, không phải "cứu tất cả".</li>
<li>Người chụp mới là yếu tố quyết định cuối cùng.</li>
</ul>
<p>Muốn chỉnh màu ảnh nhanh mà không cần hậu kỳ phức tạp? Thử <a href="/chinh-mau">web chỉnh màu miễn phí</a> của A Chề: tải ảnh lên, chọn tông màu mẫu là xong.</p>
''',
        faq=[
            ('Yếu tố nào ảnh hưởng chất lượng ảnh nhiều nhất?', 'Ánh sáng là nền tảng và quyết định phần lớn chất lượng ảnh. Sau đó là lens, vì lens ảnh hưởng trực tiếp đến độ nét và độ trong.'),
            ('Body máy ảnh xịn có giúp ảnh đẹp hơn không?', 'Body tốt giúp xử lý điều kiện khó, nhưng body xịn không cứu được ảnh sai nét hoặc ánh sáng xấu. Thiết lập đúng quan trọng hơn thiết bị đắt tiền.'),
        ],
    ),
]
