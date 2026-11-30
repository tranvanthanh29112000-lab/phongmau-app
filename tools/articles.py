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
        title='Cần test gì khi mua máy ảnh cũ? Checklist từ A Chề Camera',
        desc='Checklist test máy ảnh cũ trước khi mua: ngoại hình, shutter count, cảm biến, màn hình, pin, lấy nét, ISO, nút bấm, flash, thẻ nhớ. Kinh nghiệm thật từ A Chề.',
        date='2026-11-27', ig='https://www.instagram.com/ache.canonlibrary/p/DV8lB0yjsIL/',
        hero_kw=['5d mark iii', '6d', '5d mark ii'], rel_kw=['6d', '5d mark ii', '60d', '70d'],
        answer='Khi mua máy ảnh cũ, cần kiểm tra 2 nhóm: <b>ngoại quan</b> (thân máy, shutter count, cảm biến, màn hình, pin sạc) và <b>chức năng</b> (lấy nét, chụp nhiều mức ISO, nút bấm, flash, thẻ nhớ). Theo A Chề, <b>cảm biến và khả năng lấy nét</b> là hai bước quan trọng nhất.',
        body='''
<h2>1. Kiểm tra ngoại quan</h2>
<p>Kiểm tra kỹ ngay từ đầu giúp bạn giảm rủi ro gặp lỗi sau khi dùng. Những mục cần xem:</p>
<ul>
<li><b>Ngoại hình:</b> xem thân máy có móp, nứt, dấu hiệu rơi hoặc va đập không.</li>
<li><b>Shutter count:</b> số lần chụp của màn trập, giúp ước lượng máy đã dùng nhiều hay ít.</li>
<li><b>Cảm biến:</b> kiểm tra bụi, điểm chết, vết xước trên cảm biến.</li>
<li><b>Màn hình:</b> kiểm tra điểm chết, ám màu hoặc lỗi hiển thị.</li>
<li><b>Pin và sạc:</b> kiểm tra pin còn giữ điện tốt không, sạc có vào không.</li>
</ul>
<h2>2. Kiểm tra chức năng</h2>
<p>Ngoài nhìn bên ngoài, nên <b>chụp thử trực tiếp</b> để chắc các chức năng còn chạy đúng:</p>
<ul>
<li><b>Lấy nét:</b> thử lấy nét ở nhiều khoảng cách để xem có chính xác không.</li>
<li><b>Chụp thử nhiều mức ISO:</b> để kiểm tra nhiễu (noise) và hoạt động của cảm biến.</li>
<li><b>Nút bấm:</b> bấm thử tất cả các nút, vòng xoay trên thân máy.</li>
<li><b>Flash:</b> bật đèn flash xem có nháy bình thường không.</li>
<li><b>Thẻ nhớ:</b> gắn thẻ vào chụp để kiểm tra máy ghi dữ liệu được không.</li>
</ul>
<p>Những bước này giúp phát hiện sớm các lỗi hay gặp trên máy ảnh đã qua sử dụng.</p>
<h2>3. Kinh nghiệm riêng của A Chề</h2>
<ul>
<li>Kiểm tra kỹ người bán trước khi cọc tiền, ưu tiên giao dịch trực tiếp.</li>
<li>Cảm biến và khả năng lấy nét là hai bước rất quan trọng khi test máy.</li>
<li>Shutter count chỉ mang tính tham khảo, vì màn trập vẫn có thể đã được thay mới.</li>
<li>Bấm thử kỹ các nút để tránh lỗi do dùng lâu năm.</li>
<li>Ngoại hình đẹp chưa chắc bên trong còn hoạt động tốt.</li>
<li>Mua máy từ nơi bán uy tín giúp giảm rủi ro khi chọn máy cũ.</li>
</ul>
<h2>Mua máy cũ ở A Chề thì sao?</h2>
<p>Mỗi máy ở A Chề Camera đều được chụp ảnh thật và test trước khi đăng. Bạn được <b>bao test 3 ngày</b> kể từ ngày nhận, hết 3 ngày còn <b>bảo hành thêm 1 tháng</b>. Ở xa thì ship COD toàn quốc, mở hàng kiểm tra với shipper. Xem đầy đủ ở trang <a href="/chinh-sach">chính sách mua hàng</a>.</p>
''',
        faq=[
            ('Mua máy ảnh cũ cần kiểm tra những gì?', 'Kiểm tra ngoại quan (thân máy có móp nứt không, shutter count, cảm biến, màn hình, pin sạc) và chức năng (lấy nét ở nhiều khoảng cách, chụp thử nhiều mức ISO, bấm thử các nút, flash, thẻ nhớ).'),
            ('Shutter count thấp có chắc là máy ít dùng không?', 'Không chắc. Shutter count chỉ mang tính tham khảo vì màn trập có thể đã được thay mới.'),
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
