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
