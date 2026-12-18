# -*- coding: utf-8 -*-
"""Lời khuyên khi so sánh 2 body / 2 lens trên web A Chề Camera.

Nguyên tắc: chỉ ghi điều chắc chắn (thông số hãng trong SPECS, kinh nghiệm kiểm máy của shop
đã có trong bài viết, và những điều chủ shop dặn). Nói thật về điểm yếu nhưng nhẹ nhàng,
luôn kèm điểm mạnh để khách cân nhắc. Xưng "bạn".
"""
import re

BH = 'Hàng mua ở A Chề được bao test 3 ngày và bảo hành thêm 1 tháng.'

# ---------------------------------------------------------------- hồ sơ từng body
# hop: hợp với ai | luu_y: điểm cần biết (nhẹ nhàng, có đánh đổi) | xem: nên thử gì khi xem máy
FLIP = ('Màn hình xoay lật là điểm cộng rất tiện, nhưng dòng màn xoay lật dùng lâu năm có thể bị tối góc hoặc tối màn hình. '
        'Máy vẫn chụp bình thường, chỉ ảnh hưởng khi xem lại ngoài nắng. Tình trạng từng cây shop ghi rõ trong mô tả để bạn xem trước khi chọn.')
OLD_BODY = ('Máy đã dùng nhiều năm nên có thể có hao mòn nhỏ như cao su tay cầm bong, pin LP-E6 chai, bụi cảm biến. '
            'Mấy chuyện này không ảnh hưởng chất lượng ảnh, và shop ghi rõ tình trạng từng cây.')

PROFILE = {
    '1D Mark IV': dict(
        hop='chụp thể thao, chim bay, sự kiện cần tốc độ cao (10 ảnh/giây, 45 điểm lấy nét)',
        luu_y='Đây là máy chuyên nghiệp nên to và nặng (khoảng 1,2 kg), đeo cả ngày sẽ thấy mỏi tay. Đổi lại cầm rất chắc và bám nét theo chủ thể chuyển động rất tốt. Nên hỏi tình trạng màn trập khi xem máy.',
        xem='chụp liên tiếp một loạt dài, thử lấy nét nhiều điểm, soi cao su tay cầm và nút bấm.'),
    '5D Mark III': dict(
        hop='chụp cưới, sự kiện, chân dung, phong cảnh full-frame và cần lấy nét chắc (61 điểm, 2 khe thẻ)',
        luu_y='Máy nặng khoảng 950 g, đi du lịch cả ngày hơi mỏi. Dùng thẻ CF cùng thẻ SD nên cần có thẻ CF nếu muốn tận dụng 2 khe. Đổi lại là bộ lấy nét và độ chắc tay rất đáng tiền. ' + OLD_BODY,
        xem='bấm joystick đủ hướng, cắm cả thẻ CF và SD chụp thử, soi bụi cảm biến, thử chụp liên tiếp.'),
    '5D Mark II': dict(
        hop='chụp chân dung, phong cảnh full-frame với ngân sách vừa phải, ưu tiên chất ảnh hơn tốc độ',
        luu_y='Máy ra mắt 2008 nên lấy nét chỉ 9 điểm, chụp liên tiếp 3,9 ảnh/giây, màn hình cố định, không Wi-Fi, chỉ dùng thẻ CF. Theo kinh nghiệm kiểm máy của shop, dòng này hay gặp màn trập mòn, khe thẻ CF tiếp xúc kém, màn LCD xuống màu và nút joystick mòn sau nhiều năm. Đổi lại ảnh full-frame rất đẹp ở mức giá này.',
        xem='cắm thẻ CF chụp thử nhiều tấm, chụp khẩu nhỏ (f/16) lên nền trời để soi bụi, bấm joystick đủ hướng.'),
    '5D': dict(
        hop='tập chụp full-frame với ngân sách thấp, chủ yếu chụp tĩnh như chân dung, phong cảnh',
        luu_y='Đây là máy full-frame đời đầu (2005): 12,8 MP, màn hình nhỏ 2,5 inch, 3 ảnh/giây, lấy nét 9 điểm + 6 điểm hỗ trợ. Hợp chụp tĩnh hơn là chụp chủ thể chạy. ' + OLD_BODY,
        xem='chụp thử vài chục tấm, soi bụi cảm biến, kiểm tra khe thẻ CF và cao su tay cầm.'),
    '6D': dict(
        hop='hay đi du lịch, chụp chân dung, phong cảnh full-frame và muốn máy gọn nhẹ (770 g), có Wi-Fi và GPS',
        luu_y='Lấy nét chỉ 11 điểm, trong đó chỉ điểm giữa là chữ thập, nên chụp chủ thể chạy nhanh sẽ khó hơn máy nhiều điểm. Đổi lại điểm giữa nét được tới -3 EV nên thiếu sáng rất ổn. ' + OLD_BODY,
        xem='thử Wi-Fi, chụp thử ở nơi thiếu sáng, soi bụi cảm biến và khe thẻ SD.'),
    '7D Mark II': dict(
        hop='chụp thể thao, chim bay, động vật (65 điểm chữ thập, Dual Pixel AF, 10 ảnh/giây)',
        luu_y='Máy crop nên ảnh ISO cao sẽ nhiễu hạt hơn full-frame, và thân khá nặng (khoảng 910 g). Đổi lại tốc độ và lấy nét rất mạnh. ' + OLD_BODY,
        xem='chụp liên tiếp một loạt dài, cắm cả thẻ CF và SD, thử lấy nét khi quay phim.'),
    '7D': dict(
        hop='chụp thể thao, chim bay với ngân sách vừa (19 điểm chữ thập, 8 ảnh/giây)',
        luu_y='Theo kinh nghiệm kiểm máy của shop, dòng 7D hay được dùng chụp liên tiếp nên màn trập có thể đã mòn, thêm khe thẻ CF tiếp xúc kém và màn LCD xuống màu. Ảnh ISO cao nhiễu hạt, quay video lấy nét không mượt như 70D, 80D. Đổi lại lấy nét theo chủ thể chuyển động rất tốt so với giá.',
        xem='chụp liên tiếp một loạt dài, bấm joystick đủ hướng, bật flash vài lần, cắm thẻ CF chụp thử.'),
    '80D': dict(
        hop='vừa chụp vừa quay video và muốn máy mới hơn (24,2 MP, 45 điểm chữ thập, Dual Pixel AF, màn cảm ứng xoay lật, Wi-Fi)',
        luu_y=FLIP,
        xem='lật xoay màn hình đủ các góc xem có tối góc không, thử cảm ứng, Wi-Fi và lấy nét khi quay.'),
    '70D': dict(
        hop='vừa chụp vừa quay (Dual Pixel AF lấy nét rất mượt, 19 điểm chữ thập, 7 ảnh/giây, màn cảm ứng xoay lật, Wi-Fi)',
        luu_y='Thật lòng báo bạn: theo kinh nghiệm của shop, 70D là dòng khá hay gặp lỗi main (bo mạch chính) sau thời gian dài dùng. Nhưng đổi lại máy lấy nét rất ngon, quay phim và chụp đồ chuyển động đều tốt, nên nhiều người vẫn chọn và thấy xứng đáng. ' + FLIP,
        xem='bật máy chạy thử một lúc, thử mọi nút bấm, cảm ứng, Wi-Fi, lấy nét khi quay, lật xoay màn hình đủ các góc.'),
    '60D': dict(
        hop='mới lên máy bán chuyên và thích thân máy chắc tay (9 điểm chữ thập, màn xoay lật, có màn hình phụ trên đỉnh máy)',
        luu_y=FLIP + ' Máy không có Wi-Fi và màn hình không cảm ứng, lấy nét khi quay phim không mượt bằng 70D, 80D.',
        xem='lật xoay màn hình đủ các góc xem hình có chớp, tắt không, thử bánh xe, nút chụp, flash bật lên.'),
    '50D': dict(
        hop='tập chụp với máy bán chuyên (15,1 MP, 6,3 ảnh/giây, 9 điểm chữ thập)',
        luu_y='Máy ra mắt 2008 nên màn hình cố định, thẻ CF, thông số khiêm tốn so với đời mới. ' + OLD_BODY,
        xem='cắm thẻ CF chụp thử, bấm joystick đủ hướng, chụp liên tiếp vài chục tấm.'),
    '40D': dict(
        hop='tập chụp, chủ yếu chụp ngoài trời ban ngày (10,1 MP, 6,5 ảnh/giây, thân bán chuyên)',
        luu_y='Máy đời 2007, màn hình chỉ 230.000 điểm nên xem lại ảnh hơi khó soi chi tiết, và dùng thẻ CF. ' + OLD_BODY,
        xem='chụp thử nhiều tấm, soi bụi cảm biến, thử Live View.'),
    '30D': dict(
        hop='tập chụp với chi phí thấp (8,2 MP, 5 ảnh/giây, thân bán chuyên)',
        luu_y='Máy đời 2006: 8,2 MP, màn hình nhỏ 2,5 inch, thẻ CF, ISO cao nhiễu. Đủ để học chụp và in cỡ nhỏ. ' + OLD_BODY,
        xem='chụp thử nhiều tấm, soi bụi cảm biến, kiểm tra cao su tay cầm.'),
    '700D': dict(
        hop='là người mới, hay đi du lịch hoặc quay vlog nhẹ (chỉ 580 g, màn cảm ứng xoay lật, 18 MP)',
        luu_y='Theo các máy 700D về shop, hai điều hay gặp là màn hình tối hơn bình thường (chụp vẫn được, chỉ xem ảnh ngoài nắng khó hơn) và mất cao su bên hông máy (chủ yếu là ngoại hình). Dòng màn xoay lật dùng lâu cũng có thể tối góc. Đổi lại máy nhẹ, dễ dùng, ảnh đẹp ngang các máy 18 MP cùng đời.',
        xem='thử cảm ứng màn hình, bản lề xoay lật, cổng mic, lấy nét khi quay phim.'),
    '600D': dict(
        hop='là người mới nhập môn (18 MP, màn xoay lật, nhẹ 570 g)',
        luu_y=FLIP + ' Lấy nét 9 điểm, chụp liên tiếp 3,7 ảnh/giây nên chụp chủ thể chạy sẽ hơi chậm.',
        xem='lật xoay màn hình đủ các góc, thử nút bấm, soi bụi cảm biến, thử khe thẻ SD.'),
    '500D': dict(
        hop='là người mới và cần máy nhỏ nhẹ (480 g, 15,1 MP, quay Full HD)',
        luu_y='Máy đời 2009: màn hình cố định, lấy nét 9 điểm, 3,4 ảnh/giây. ' + OLD_BODY,
        xem='chụp thử, thử khe thẻ SD, soi bụi cảm biến và cao su tay cầm.'),
    '450D': dict(
        hop='là người mới tập chụp và cần máy rất nhẹ (475 g, 12,2 MP)',
        luu_y='Máy đời 2008: màn hình 230.000 điểm, 3,5 ảnh/giây, thông số khiêm tốn. ' + OLD_BODY,
        xem='chụp thử, thử khe thẻ SD, soi bụi cảm biến.'),
    '400D': dict(
        hop='tập chụp với ngân sách rất thấp (10,1 MP, 510 g)',
        luu_y='Máy đời 2006: màn hình 2,5 inch 230.000 điểm, 3 ảnh/giây, thẻ CF. ' + OLD_BODY,
        xem='chụp thử nhiều tấm, kiểm tra khe thẻ CF, soi bụi cảm biến.'),
}

# ---------------------------------------------------------------- cặp viết tay
def P(*items):
    return [list(i) for i in items]

HAND = {
    frozenset(['60D', '5D Mark II']): P(
        ('Chọn 5D Mark II nếu', 'bạn chụp chân dung, cưới hỏi, phong cảnh, cần xóa phông mạnh hoặc hay chụp thiếu sáng. Đây là máy full-frame (cảm biến 21,1 MP, diện tích lớn hơn cảm biến crop của 60D khoảng 2,5 lần). Cảm biến lớn hơn thu được nhiều ánh sáng hơn, nên cùng ISO ảnh thường mịn hơn. Cùng một lens 50mm, ảnh trên 5D2 cũng rộng hơn: 60D có hệ số crop 1.6x nên 50mm chỉ còn góc nhìn như lens 80mm.'),
        ('Chọn 60D nếu', 'bạn chụp chủ thể chuyển động (trẻ con, thú cưng, sự kiện) hoặc quay vlog một mình. 60D chụp 5,3 ảnh/giây, 5D2 chỉ 3,9. Cả chín điểm lấy nét của 60D đều là điểm chữ thập, còn 5D2 có 9 điểm nhưng thêm 6 điểm chỉ hỗ trợ. Màn hình 60D xoay lật được (tự quay mặt mình, chụp góc thấp rất tiện) và dùng thẻ SD, rẻ, dễ mua. 5D2 chỉ dùng thẻ CF.'),
        ('Lưu ý trước khi mua', 'lens EF-S (loại chuyên cho máy crop) gắn được lên 60D nhưng không gắn được lên 5D2. Nếu bạn đã có lens EF-S thì tính cả tiền đổi lens. Hai máy cùng ISO 100–6400 trên giấy, nhưng đừng đọc con số đó mà tưởng ảnh sạch như nhau.')),
    frozenset(['6D', '5D Mark III']): P(
        ('Hai máy gần nhau hơn bạn nghĩ.', 'Cùng đời 2012, cùng bộ xử lý DIGIC 5+, cùng full-frame, cùng ISO 100–25600. Chênh megapixel (20,2 và 22,3 MP) chỉ khoảng 10%, in ra khó thấy khác biệt. Chọn 6D thì ảnh tĩnh không thua nhiều.'),
        ('Khác biệt thật nằm ở lấy nét và tốc độ.', '5D3 có 61 điểm (41 điểm chữ thập), còn 6D chỉ 11 điểm với điểm giữa là chữ thập. 5D3 chụp 6 ảnh/giây, 6D là 4,5. Chụp thể thao, chim, đám cưới, người chạy nhảy thì 5D3 giữ nét dễ hơn hẳn. Ngược lại, 6D ghi rõ điểm giữa nét được tới -3 EV, hợp chụp thiếu sáng, chân dung tĩnh, phố đêm.'),
        ('Chi tiết đời thường.', '5D3 có 2 khe thẻ (CF + SD), ghi song song để backup, nên đi làm việc cho khách thì yên tâm hơn. 6D chỉ 1 khe SD nhưng nhẹ hơn khoảng 180 g (770 g so với 950 g), lại có Wi-Fi và GPS tích hợp, hợp đi du lịch.'),
        ('Gợi ý.', 'Đi chơi, du lịch, chân dung, phong cảnh thì lấy 6D, rẻ hơn mà ảnh vẫn tốt. Chụp việc, chụp sự kiện, chụp đồ chuyển động nhiều thì thêm tiền lên 5D3.')),
    frozenset(['5D Mark II', '5D Mark III']): P(
        ('Cùng là full-frame, nhưng khác nhau một thế hệ.', 'Ảnh tĩnh của hai máy không cách xa nhau (21,1 MP và 22,3 MP). Khác biệt lớn nằm ở những thứ phục vụ công việc: 5D3 có 61 điểm lấy nét (5D2 là 9 điểm + 6 điểm hỗ trợ), chụp 6 ảnh/giây (5D2: 3,9), ISO tới 25600 (5D2: 6400), màn hình 3,2 inch sắc nét hơn (1,04 triệu điểm so với 920.000) và có 2 khe thẻ CF + SD.'),
        ('Chọn 5D Mark III nếu', 'bạn chụp cưới, sự kiện, đồ chuyển động, hoặc hay chụp thiếu sáng. Đây là bước nhảy lớn về lấy nét và tốc độ. Đổi lại máy nặng hơn khoảng 140 g (950 g so với 810 g).'),
        ('Chọn 5D Mark II nếu', 'bạn chủ yếu chụp tĩnh như chân dung, phong cảnh, sản phẩm và muốn có full-frame với chi phí thấp hơn. Chỉ cần chấp nhận lấy nét chậm hơn và thẻ CF duy nhất.')),
    frozenset(['5D Mark II', '6D']): P(
        ('6D là máy đời sau, nhẹ và thoáng hơn.', 'Cả hai đều full-frame, megapixel gần nhau (21,1 và 20,2 MP). 6D ra mắt 2012, ISO tới 25600 (5D2: 6400), chụp 4,5 ảnh/giây (5D2: 3,9), nhẹ hơn khoảng 40 g, dùng thẻ SD phổ biến, có Wi-Fi và GPS. Điểm giữa của 6D còn nét được tới -3 EV, hợp chụp thiếu sáng.'),
        ('Chọn 5D Mark II nếu', 'bạn quen với thẻ CF hoặc muốn tiết kiệm. Ảnh tĩnh của hai máy chênh nhau khá ít, nên nếu đã có sẵn thẻ và đồ CF thì 5D2 vẫn là lựa chọn ổn.'),
        ('Chọn 6D nếu', 'bạn đi du lịch, chụp thiếu sáng, muốn kết nối điện thoại và dùng thẻ SD cho tiện. Nhìn chung 6D là lựa chọn dễ dùng hơn.')),
    frozenset(['60D', '70D']): P(
        ('70D hơn 60D ở lấy nét và quay video.', '70D có 19 điểm lấy nét chữ thập (60D: 9 điểm), chụp 7 ảnh/giây (60D: 5,3), 20,2 MP (60D: 18 MP) và có Dual Pixel AF giúp lấy nét mượt khi quay phim, điều 60D không có. Ngoài ra 70D có màn hình cảm ứng và Wi-Fi tích hợp. Trọng lượng hai máy gần như bằng nhau (khoảng 755 g).'),
        ('Chọn 70D nếu', 'bạn vừa chụp vừa quay video, hoặc hay chụp đồ chuyển động. Bù lại, đây là điểm để cân nhắc: theo kinh nghiệm của shop, 70D hay gặp lỗi main sau thời gian dài dùng. Nhưng lấy nét và quay phim của nó tốt hơn 60D rõ rệt nên nhiều người vẫn thấy đáng.'),
        ('Chọn 60D nếu', 'bạn chủ yếu chụp ảnh, không cần Wi-Fi hay quay video lấy nét mượt, và muốn một máy đơn giản, thân chắc tay.')),
    frozenset(['70D', '80D']): P(
        ('80D là bản nâng cấp của 70D.', '80D có 24,2 MP (70D: 20,2 MP), 45 điểm lấy nét chữ thập (70D: 19 điểm), cũng có Dual Pixel AF, Wi-Fi (thêm NFC), màn hình cảm ứng xoay lật, nhẹ hơn chút (730 g so với 755 g). Tốc độ chụp bằng nhau: 7 ảnh/giây.'),
        ('Chọn 80D nếu', 'bạn muốn máy mới hơn, lấy nét nhiều điểm hơn và chụp chủ thể chuyển động chắc tay hơn.'),
        ('Chọn 70D nếu', 'bạn muốn tiết kiệm mà vẫn có Dual Pixel AF, màn cảm ứng, Wi-Fi. Lưu ý theo kinh nghiệm của shop, 70D hay gặp lỗi main sau thời gian dài dùng, nên đi xem máy nhớ chạy thử kỹ. Nếu ngân sách cho phép thì 80D là lựa chọn yên tâm hơn.')),
    frozenset(['60D', '700D']): P(
        ('Cùng 18 MP, khác nhau ở thân máy và tính năng.', 'Ảnh tĩnh của hai máy gần như tương đương vì cùng cảm biến 18 MP. 700D nhẹ hơn nhiều (580 g so với 755 g), có màn hình cảm ứng xoay lật, 5 ảnh/giây. 60D là dòng bán chuyên: thân chắc tay hơn, 5,3 ảnh/giây, có màn hình phụ trên đỉnh máy.'),
        ('Chọn 700D nếu', 'bạn là người mới, thích máy nhẹ đi du lịch, quay vlog, cần cảm ứng. Lưu ý theo các máy 700D về shop, màn hình hay bị tối và mất cao su bên hông (chủ yếu ngoại hình, chụp vẫn tốt).'),
        ('Chọn 60D nếu', 'bạn thích cầm chắc tay, hay chỉnh thông số bằng bánh xe và nút bấm. Cả hai máy có màn xoay lật nên đều nên kiểm tra tối góc khi xem máy.')),
    frozenset(['7D', '60D']): P(
        ('7D thiên về tốc độ, 60D thiên về sự tiện dùng.', '7D có 19 điểm lấy nét chữ thập, chụp 8 ảnh/giây, cùng 18 MP với 60D. 60D chỉ 9 điểm, 5,3 ảnh/giây nhưng nhẹ hơn (755 g so với 820 g), dùng thẻ SD, màn hình xoay lật và nét hơn (1,04 triệu điểm).'),
        ('Chọn 7D nếu', 'bạn chụp thể thao, chim, chủ thể chạy nhanh. Máy hay được dùng chụp liên tiếp nên đi xem máy nhớ hỏi tình trạng màn trập và thử chụp một loạt dài.'),
        ('Chọn 60D nếu', 'bạn chủ yếu chụp ảnh thường ngày, du lịch, thích màn hình xoay lật và thẻ SD. Nhớ kiểm tra màn hình có tối góc không.')),
    frozenset(['7D', '7D Mark II']): P(
        ('7D2 hơn hẳn 7D về lấy nét và tốc độ.', '7D Mark II có 65 điểm chữ thập + Dual Pixel AF (7D: 19 điểm), chụp 10 ảnh/giây (7D: 8), 20,2 MP (7D: 18 MP), 2 khe thẻ CF + SD và có GPS. Nặng hơn khoảng 90 g.'),
        ('Chọn 7D Mark II nếu', 'bạn chụp chim, thể thao thường xuyên và cần máy mới hơn, nhiều điểm lấy nét hơn.'),
        ('Chọn 7D nếu', 'ngân sách hạn chế mà vẫn muốn bộ lấy nét chuyên chụp chuyển động. Lưu ý máy hay được dùng chụp liên tiếp nên cần kiểm tra màn trập.')),
    frozenset(['700D', '600D']): P(
        ('Hai máy rất giống nhau.', 'Cùng 18 MP, cùng 9 điểm lấy nét, cùng màn hình xoay lật, cân nặng gần bằng nhau (580 g và 570 g). 700D mới hơn (2013 so với 2011), chụp nhanh hơn (5 ảnh/giây so với 3,7) và màn hình cảm ứng.'),
        ('Chọn 700D nếu', 'bạn thích cảm ứng và chụp nhanh hơn một chút.'),
        ('Chọn 600D nếu', 'bạn cần máy rẻ nhất để bắt đầu. Cả hai máy đều có màn xoay lật nên nên kiểm tra tối góc, và 700D còn hay gặp màn hình tối theo kinh nghiệm của shop.')),
    frozenset(['50D', '60D']): P(
        ('60D mới hơn, nhưng 50D chụp nhanh hơn.', '50D chụp 6,3 ảnh/giây (60D: 5,3), cả hai đều 9 điểm chữ thập. 60D có 18 MP (50D: 15,1 MP), màn hình xoay lật 1,04 triệu điểm (50D cố định, 920.000 điểm), thẻ SD (50D dùng CF).'),
        ('Chọn 60D nếu', 'bạn muốn máy mới hơn, thẻ SD dễ mua, màn hình xoay lật. Nhớ kiểm tra tối góc của màn hình.'),
        ('Chọn 50D nếu', 'bạn muốn máy bán chuyên chi phí thấp, chủ yếu chụp tĩnh ngoài trời.')),
}


def _num(s):
    m = re.search(r'(\d+(?:,\d+)?)', s)
    return float(m.group(1).replace(',', '.')) if m else None


def _kind(sensor):
    if sensor.startswith('Full-frame'):
        return 'ff'
    if sensor.startswith('APS-H'):
        return 'apsh'
    return 'apsc'


def _crop(sensor):
    m = re.search(r'crop ([\d.]+)x', sensor)
    return m.group(1) if m else None


def _grams(w):
    m = re.search(r'(\d+(?:,\d+)?)\s*(kg|g)\b', w)
    if not m:
        return None
    v = float(m.group(1).replace(',', '.'))
    return v * 1000 if m.group(2) == 'kg' else v


def _fmt(x):
    return ('%g' % x).replace('.', ',')


def _extras(year):
    return year.split('·', 1)[1].strip() if '·' in year else ''


def _spec_part(a, b, S):
    A, B = S[a], S[b]
    out = []
    ka, kb = _kind(A[0]), _kind(B[0])
    rank = {'ff': 3, 'apsh': 2, 'apsc': 1}
    if ka != kb and 'apsh' in (ka, kb):
        out.append(['Cảm biến khác loại.', '%s dùng %s; %s dùng %s. Cảm biến lớn hơn thường cho ảnh mịn hơn ở ISO cao.' % (a, A[0], b, B[0])])
    elif ka != kb:
        big, small = (a, b) if rank[ka] > rank[kb] else (b, a)
        sb, ss = S[big], S[small]
        cf = _crop(ss[0])
        out.append(['Chọn %s nếu' % big, 'bạn chụp chân dung, phong cảnh, hay chụp thiếu sáng và thích xóa phông. Cảm biến full-frame của %s lớn hơn nên thu được nhiều ánh sáng hơn, ảnh thường mịn hơn ở ISO cao.' % big])
        gs, gb_ = _grams(ss[9]), _grams(sb[9])
        extra = ' Cảm biến crop %sx làm lens tele "dài" hơn %sx so với full-frame.' % (cf, cf) if cf else ''
        light = ' Máy cũng nhẹ hơn.' if gs and gb_ and gs < gb_ - 50 else ''
        out.append(['Chọn %s nếu' % small, 'bạn cần tầm xa cho chụp chim, thể thao, sự kiện từ xa.' + extra + light])
    else:
        ma, mb_ = _num(A[0].split('CMOS')[1]), _num(B[0].split('CMOS')[1])
        hi, lo = (a, b) if ma >= mb_ else (b, a)
        mh, ml = max(ma, mb_), min(ma, mb_)
        pct = (mh - ml) / ml * 100
        if pct == 0:
            out.append(['Cảm biến giống nhau.', 'Hai máy cùng loại cảm biến và cùng %s MP, ảnh tĩnh gần như không khác nhau.' % _fmt(mh)])
        elif pct < 15:
            out.append(['Cảm biến gần như tương đương.', 'Hai máy cùng loại cảm biến, megapixel chênh %s và %s MP (khoảng %d%%), in ra khó thấy khác biệt.' % (_fmt(mh), _fmt(ml), round(pct))])
        else:
            out.append(['Về chi tiết ảnh,', '%s (%s MP) cho nhiều chi tiết hơn %s (%s MP), cắt crop ảnh thoải mái hơn.' % (hi, _fmt(mh), lo, _fmt(ml))])
    fa, fb = _num(A[4]), _num(B[4])
    sp = ''
    if fa is not None and fb is not None and abs(fa - fb) >= 1:
        fast, slow = (a, b) if fa > fb else (b, a)
        sp = '%s chụp liên tiếp %s ảnh/giây so với %s của %s, nên chụp trẻ con, thú cưng, thể thao thì dễ có khung ưng ý hơn. ' % (fast, _fmt(max(fa, fb)), _fmt(min(fa, fb)), slow)
    out.append(['Tốc độ và lấy nét.', sp + 'Hệ thống lấy nét: %s có %s; %s có %s.' % (a, A[3], b, B[3])])
    pr = []
    if A[7] != B[7]:
        pr.append('Thẻ nhớ: %s dùng %s, %s dùng %s.' % (a, A[7], b, B[7]))
    ga, gb = _grams(A[9]), _grams(B[9])
    if ga and gb and abs(ga - gb) >= 100:
        lt = a if ga < gb else b
        pr.append('%s nhẹ hơn khoảng %d g.' % (lt, round(abs(ga - gb) / 10) * 10))
    fl = [m for m, s in ((a, A), (b, B)) if 'xoay lật' in s[6]]
    if len(fl) == 1:
        pr.append('Chỉ %s có màn hình xoay lật, tiện tự quay mặt mình và chụp góc thấp.' % fl[0])
    ea, eb = _extras(A[10]), _extras(B[10])
    if ea != eb:
        for m, e in ((a, ea), (b, eb)):
            if e:
                pr.append('%s %s.' % (m, e))
    ya, yb = int(A[10][:4]), int(B[10][:4])
    if abs(ya - yb) >= 3:
        pr.append('%s ra mắt năm %d, %s năm %d.' % (a, ya, b, yb))
    if pr:
        out.append(['Chi tiết đời thường.', ' '.join(pr)])
    if (ka == 'apsc') != (kb == 'apsc'):
        c, o = (a, b) if ka == 'apsc' else (b, a)
        out.append(['Lưu ý về lens.', 'Lens EF-S (chuyên cho máy crop) gắn được lên %s nhưng không gắn được lên %s. Nếu bạn đã có lens EF-S thì tính cả tiền đổi lens.' % (c, o)])
    return out


def advice(a, b, S):
    """Body: trả về list [mở đầu in đậm, nội dung] cho cặp model a, b."""
    if a == b:
        pa = PROFILE.get(a, {})
        out = [['Hai máy cùng là Canon %s,' % a, 'nên thông số giống hệt nhau. Điểm khác là ngoại hình, tình trạng và giá: bạn xem ảnh thật và mô tả từng máy rồi chọn cây hợp ngân sách.']]
        if pa:
            out.append(['Điểm cần biết về dòng máy này.', pa['luu_y']])
            out.append(['Khi đi xem máy, nên thử:', pa['xem']])
        return out
    k = frozenset([a, b])
    out = [list(x) for x in HAND[k]] if k in HAND else _spec_part(a, b, S)
    pa, pb = PROFILE.get(a), PROFILE.get(b)
    if pa and pb:
        out.append(['Điểm cần biết về %s:' % a, pa['luu_y']])
        lb = pb['luu_y']
        if FLIP in pa['luu_y'] and FLIP in lb:
            lb = lb.replace(FLIP, 'Cũng như trên, màn hình xoay lật dùng lâu có thể bị tối góc, nên kiểm tra kỹ khi xem máy.')
        out.append(['Điểm cần biết về %s:' % b, lb])
        out.append(['Khi đi xem máy, nên thử:', '%s: %s %s: %s' % (a, pa['xem'][0].upper() + pa['xem'][1:], b, pb['xem'][0].upper() + pb['xem'][1:])])
        if k not in HAND:
            out.append(['Gợi ý chọn.', 'Chọn %s nếu bạn %s. Chọn %s nếu bạn %s. %s' % (a, pa['hop'], b, pb['hop'], BH)])
        else:
            out.append(['Yên tâm khi mua.', BH])
    return out


# ---------------------------------------------------------------- lens
LENS_NOTE = [
    # (regex trên tên lens, điểm cần biết, nên thử)
    (r'17-85', 'Theo kinh nghiệm của shop, dòng 17-85 IS USM hay gặp đứt cáp khẩu (lá khẩu), biểu hiện là máy báo lỗi hoặc ảnh sáng tối bất thường. Nhưng đổi lại tầm zoom 17-85 rất tiện cho chụp đa dụng trên máy crop, nên nhiều người vẫn chọn.',
     'chụp thử ở nhiều khẩu độ từ f/4 đến f/22, xem máy có báo lỗi hoặc ảnh sáng tối bất thường không.'),
    (r'24-105', 'Theo kinh nghiệm của shop, dòng 24-105L hay gặp đứt cáp khẩu (lá khẩu), biểu hiện là máy báo lỗi hoặc ảnh sáng tối bất thường. Nhưng đổi lại đây là lens L đa dụng rất đáng tiền, nên nhiều người vẫn chọn.',
     'chụp thử ở nhiều khẩu độ, xem máy có báo lỗi hoặc ảnh sáng tối bất thường không.'),
    (r'55-200', 'Theo kinh nghiệm của shop, dòng 55-200 sau thời gian dài dùng có thể yếu motor lấy nét hoặc kẹt cơ chế lấy nét. Nhỏ gọn, nhẹ là điểm cộng.',
     'zoom hết dải 55 đến 200, lấy nét gần xa nhiều lần, nghe tiếng motor xem có khựng không.'),
]
LENS_GEN = ('Lens đã qua sử dụng nên có thể có hao mòn nhỏ như bụi trong kính hoặc trầy nhẹ. Shop ghi rõ tình trạng từng cây trong mô tả.')
LENS_TEST = 'zoom hết dải, lấy nét gần xa nhiều lần, soi kính dưới đèn xem có mốc, bụi, trầy không.'


def _lens_info(name):
    n = name
    fl = re.search(r'(\d+)(?:-(\d+))?\s*mm', n)
    lo = int(fl.group(1)) if fl else None
    hi = int(fl.group(2)) if fl and fl.group(2) else lo
    ap = re.search(r'f/([\d.]+)(?:-([\d.]+))?', n)
    a1 = float(ap.group(1)) if ap else None
    a2 = float(ap.group(2)) if ap and ap.group(2) else a1
    brand = 'Canon' if 'Canon' in n else 'Sigma' if 'Sigma' in n else 'Tamron' if 'Tamron' in n else ''
    return dict(
        name=re.sub(r'^Lens\s+', '', n), lo=lo, hi=hi, a1=a1, a2=a2, brand=brand,
        efs=('EF-S' in n or bool(re.search(r'\bDC\b|Di II', n))), ef=bool(re.search(r'\bEF\b', n)),
        stab=bool(re.search(r'\b(IS|VC|OS)\b', n)), usm='USM' in n or 'HSM' in n,
        prime=(lo is not None and lo == hi))


def _cat(i):
    if i['lo'] is None:
        return None
    if i['prime']:
        return 'tiêu cự cố định %d mm' % i['lo']
    if i['hi'] <= 135 and i['lo'] < 35:
        return 'zoom đa dụng'
    if i['lo'] >= 55:
        return 'tele zoom'
    return 'zoom'


def _note(name, idx):
    for rx, note, test in LENS_NOTE:
        if re.search(rx, name):
            return note if idx == 0 else test
    if idx == 0:
        return LENS_GEN
    return LENS_TEST if '-' in re.sub(r'f/[\d.\-]+', '', name) else 'lấy nét gần xa nhiều lần, soi kính dưới đèn xem có mốc, bụi, trầy không.'


def lens_advice(na, nb):
    a, b = _lens_info(na), _lens_info(nb)
    out = []
    if a['name'] == b['name']:
        out.append(['Hai lens cùng là %s,' % a['name'], 'nên thông số giống hệt nhau. Điểm khác là tình trạng và giá: bạn xem ảnh thật và mô tả từng cây rồi chọn cây hợp ngân sách.'])
    else:
        if a['lo'] is not None and b['lo'] is not None:
            ca, cb = _cat(a), _cat(b)
            out.append(['Tầm tiêu cự.', '%s là %s %d-%d mm; %s là %s %d-%d mm.' % (a['name'], ca, a['lo'], a['hi'], b['name'], cb, b['lo'], b['hi']) if not a['prime'] and not b['prime'] else '%s: %s; %s: %s.' % (a['name'], ca, b['name'], cb)])
            if a['hi'] != b['hi'] and not (a['prime'] and b['prime']):
                far, near = (a, b) if a['hi'] > b['hi'] else (b, a)
                out[-1][1] += ' %s với tới xa hơn (%d mm), hợp chụp chủ thể ở xa như chim, thể thao, sự kiện.' % (far['name'], far['hi']) if far['hi'] > 135 else ' %s với tới xa hơn (%d mm).' % (far['name'], far['hi'])
        if a['a1'] and b['a1'] and a['a1'] != b['a1']:
            br, dk = (a, b) if a['a1'] < b['a1'] else (b, a)
            extra = ' Khẩu f/%s rất sáng, hợp chụp chân dung xóa phông và thiếu sáng.' % ('%g' % br['a1']) if br['a1'] <= 2.8 else ''
            out.append(['Khẩu độ.', '%s mở khẩu lớn nhất f/%s, %s là f/%s (số nhỏ hơn thì lens sáng hơn). Cùng điều kiện thiếu sáng, %s dễ chụp hơn.%s' % (br['name'], '%g' % br['a1'], dk['name'], '%g' % dk['a1'], br['name'], extra)])
        pc = []
        if a['stab'] != b['stab']:
            s, ns = (a, b) if a['stab'] else (b, a)
            pc.append('Chống rung: chỉ %s có (giúp chụp tay không ở tốc độ chậm và quay phim); %s không có.' % (s['name'], ns['name']))
        if a['usm'] != b['usm']:
            u, nu = (a, b) if a['usm'] else (b, a)
            pc.append('Motor lấy nét: %s dùng motor siêu âm (USM/HSM) thường êm và nhanh hơn motor thường của %s.' % (u['name'], nu['name']))
        if a['efs'] != b['efs']:
            e, ne = (a, b) if a['efs'] else (b, a)
            if ne['ef']:
                pc.append('Loại lens: %s thiết kế riêng cho máy crop APS-C. %s là lens EF, gắn được cả máy full-frame lẫn crop.' % (e['name'], ne['name']))
        if pc:
            out.append(['Khác biệt kỹ thuật.', ' '.join(pc)])
    na_, nb_ = _note(na, 0), _note(nb, 0)
    ta, tb = _note(na, 1), _note(nb, 1)
    if na_ == nb_:
        out.append(['Điểm cần biết thêm.', na_])
    else:
        out.append(['Điểm cần biết về %s:' % a['name'], na_])
        out.append(['Điểm cần biết về %s:' % b['name'], nb_])
    if ta == tb:
        out.append(['Khi đi xem lens, nên thử:', ta])
    else:
        out.append(['Khi đi xem lens, nên thử:', '%s: %s %s: %s' % (a['name'], ta, b['name'], tb)])
    ca, cb = _cat(a), _cat(b)
    if a['name'] != b['name']:
        pa_, pb_ = _pros(a, b), _pros(b, a)
        ra = ', '.join(pa_) if pa_ else _use(a)
        rb = ', '.join(pb_) if pb_ else _use(b)
        out.append(['Gợi ý chọn.', 'Chọn %s nếu bạn cần %s. Chọn %s nếu bạn cần %s. %s' % (a['name'], ra, b['name'], rb, BH)])
    else:
        out.append(['Yên tâm khi mua.', BH])
    return out


def _use(i):
    if i['prime']:
        return 'khẩu lớn xóa phông, chụp chân dung và thiếu sáng'
    if i['lo'] is not None and i['lo'] >= 55:
        return 'chụp xa: chim, thể thao, sự kiện, chân dung nén phông'
    if i['hi'] and i['hi'] > 135:
        return 'một lens đi chơi bao quát từ rộng đến xa'
    return 'một lens zoom đa dụng chụp hằng ngày'


def _pros(i, j):
    """Lợi thế của lens i so với j (chỉ dựa trên tên lens)."""
    r = []
    if i['hi'] and j['hi'] and i['hi'] > j['hi'] and not i['prime']:
        r.append('với tới xa hơn (%d mm)' % i['hi'])
    if i['lo'] and j['lo'] and i['lo'] < j['lo'] and not i['prime']:
        r.append('góc rộng hơn (%d mm)' % i['lo'])
    if i['a1'] and j['a1'] and i['a1'] < j['a1']:
        r.append('khẩu sáng hơn (f/%s)' % ('%g' % i['a1']))
    if i['stab'] and not j['stab']:
        r.append('chống rung')
    if i['usm'] and not j['usm']:
        r.append('lấy nét êm và nhanh hơn nhờ motor siêu âm')
    if i['ef'] and j['efs']:
        r.append('một lens gắn được cả máy full-frame lẫn crop')
    return r


# ================================================================ BẢN DỄ ĐỌC (2 cột)
def _sents(t):
    parts = [x.strip() for x in re.split(r'(?<=[.!])\s+', t.strip()) if x.strip()]
    return parts or [t]


def _nopar(t):
    return re.sub(r'\s*\([^)]*\)', '', t).strip()


def _upper(t):
    return t[:1].upper() + t[1:]


def _afn(s):
    m = re.match(r'(\d+)', s)
    return int(m.group(1)) if m else None


def _isomax(s):
    m = re.search(r'–\s*([\d.]+)', s)
    return int(m.group(1).replace('.', '')) if m else None


def _body_pros(x, y, S):
    X, Y = S[x], S[y]
    r = []
    rank = {'ff': 3, 'apsh': 2, 'apsc': 1}
    kx, ky = _kind(X[0]), _kind(Y[0])
    if rank[kx] > rank[ky]:
        r.append('Cảm biến lớn hơn: chụp thiếu sáng và xóa phông tốt hơn')
    elif rank[kx] < rank[ky] and _crop(X[0]):
        r.append('Cảm biến crop %sx: lens tele "dài" hơn %sx' % (_crop(X[0]), _crop(X[0])))
    mx, my = _num(X[0].split('CMOS')[1]), _num(Y[0].split('CMOS')[1])
    if mx > my * 1.05:
        r.append('Nhiều megapixel hơn (%s so với %s MP)' % (_fmt(mx), _fmt(my)))
    fx, fy = _num(X[4]), _num(Y[4])
    if fx is not None and fy is not None and fx - fy >= 1:
        r.append('Chụp nhanh hơn (%s so với %s ảnh/giây)' % (_fmt(fx), _fmt(fy)))
    ax, ay = _afn(X[3]), _afn(Y[3])
    if ax and ay and ax > ay:
        r.append('Nhiều điểm lấy nét hơn (%d so với %d)' % (ax, ay))
    if 'Dual Pixel' in X[3] and 'Dual Pixel' not in Y[3]:
        r.append('Có Dual Pixel AF, quay phim lấy nét mượt')
    ix, iy = _isomax(X[2]), _isomax(Y[2])
    if ix and iy and ix >= 2 * iy:
        r.append('ISO cao hơn (%d so với %d)' % (ix, iy))
    if 'xoay lật' in X[6] and 'xoay lật' not in Y[6]:
        r.append('Màn hình xoay lật')
    if 'cảm ứng' in X[6] and 'cảm ứng' not in Y[6]:
        r.append('Màn hình cảm ứng')
    gx, gy = _grams(X[9]), _grams(Y[9])
    if gx and gy and gy - gx >= 100:
        r.append('Nhẹ hơn khoảng %d g' % (round((gy - gx) / 10) * 10))
    ex, ey = _extras(X[10]), _extras(Y[10])
    if ex and ex != ey:
        r.append('Có ' + ex.replace('có ', ''))
    if ('2 khe' in X[7]) and '2 khe' not in Y[7]:
        r.append('2 khe thẻ (%s), ghi dự phòng' % X[7].replace(' (2 khe)', ''))
    elif X[7] == 'SD' and Y[7] == 'CF':
        r.append('Thẻ SD dễ mua hơn thẻ CF')
    yx, yy = int(X[10][:4]), int(Y[10][:4])
    if yx - yy >= 3:
        r.append('Đời mới hơn (%d so với %d)' % (yx, yy))
    return r[:6] or ['Không hơn rõ rệt trên giấy, chọn theo tình trạng và giá']


def advice_struct(a, b, S):
    names = [a, b]
    pa, pb = PROFILE[a], PROFILE[b]
    if a == b:
        return dict(names=names, sum='Hai máy cùng là Canon %s nên thông số giống hệt nhau. Khác ở ngoại hình, tình trạng và giá: bạn xem ảnh thật và mô tả từng máy rồi chọn cây hợp ngân sách.',
                    rows=[['Cần biết', _sents(pa['luu_y']), _sents(pb['luu_y'])], ['Nên thử khi xem', [_upper(pa['xem'])], [_upper(pb['xem'])]]], more=[], bh=BH)
    rows = [
        ['Hợp nếu bạn', [pa['hop']], [pb['hop']]],
        ['Điểm mạnh hơn máy kia', _body_pros(a, b, S), _body_pros(b, a, S)],
    ]
    la, lb = pa['luu_y'], pb['luu_y']
    if FLIP in la and FLIP in lb:
        lb = lb.replace(FLIP, 'Cũng như bên cạnh, màn hình xoay lật dùng lâu có thể bị tối góc, nên kiểm tra kỹ khi xem máy.')
    rows.append(['Cần biết trước khi mua', _sents(la), _sents(lb)])
    rows.append(['Nên thử khi xem máy', [_upper(pa['xem'])], [_upper(pb['xem'])]])
    k = frozenset([a, b])
    more = [list(x) for x in HAND[k]] if k in HAND else []
    return dict(names=names, sum='Chọn %s nếu bạn %s. Chọn %s nếu bạn %s.' % (a, _nopar(pa['hop']), b, _nopar(pb['hop'])), rows=rows, more=more, bh=BH)


def _short(n):
    return re.sub(r'^Lens\s+', '', n).replace('Canon ', '')


def _lens_pros(i, j):
    r = _pros(i, j)
    if i['efs'] and not j['efs'] and False:
        pass
    return [_upper(x) for x in r] or ['Không hơn rõ rệt trên giấy, chọn theo tình trạng và giá']


def lens_struct(na, nb):
    a, b = _lens_info(na), _lens_info(nb)
    names = [_short(na), _short(nb)]
    if a['name'] == b['name']:
        return dict(names=names, sum='Hai lens cùng là %s nên thông số giống hệt nhau. Khác ở tình trạng và giá: bạn xem ảnh thật và mô tả từng cây rồi chọn cây hợp ngân sách.' % names[0],
                    rows=[['Cần biết', _sents(_note(na, 0)), _sents(_note(nb, 0))], ['Nên thử khi xem', [_upper(_note(na, 1))], [_upper(_note(nb, 1))]]], more=[], bh=BH)
    ua, ub = _use(a), _use(b)
    if ua == ub:
        pa_, pb_ = _pros(a, b), _pros(b, a)
        ua = ', '.join(pa_[:2]) or ua
        ub = ', '.join(pb_[:2]) or ub
    rows = [
        ['Hợp nếu bạn cần', [_upper(ua)], [_upper(ub)]],
        ['Điểm mạnh hơn lens kia', _lens_pros(a, b), _lens_pros(b, a)],
        ['Cần biết trước khi mua', _sents(_note(na, 0)), _sents(_note(nb, 0))],
        ['Nên thử khi xem lens', [_upper(_note(na, 1))], [_upper(_note(nb, 1))]],
    ]
    return dict(names=names, sum='Chọn %s nếu bạn cần %s. Chọn %s nếu bạn cần %s.' % (names[0], ua, names[1], ub), rows=rows, more=[], bh=BH)


# ================================================================ dữ liệu nhúng cho trang (so sánh tối đa 3)
def body_payload(cur, models):
    models = set(models) | {cur}
    prof = {}
    for m in models:
        pr = PROFILE[m]
        prof[m] = dict(hop=pr['hop'], hops=_nopar(pr['hop']), luu=_sents(pr['luu_y']), xem=_upper(pr['xem']))
    hand = {}
    for k, v in HAND.items():
        if cur in k:
            other = [x for x in k if x != cur] or [cur]
            hand[other[0]] = v
    return dict(mode='body', prof=prof, hand=hand, bh=BH, flip=FLIP.split('.')[0] + '.')


def lens_payload(names):
    prof = {}
    for n in names:
        i = _lens_info(n)
        key = n.strip().lower()
        prof[key] = dict(short=_short(n), use=_use(i), luu=_sents(_note(n, 0)), xem=_upper(_note(n, 1)),
                         lo=i['lo'], hi=i['hi'], a1=i['a1'], stab=i['stab'], usm=i['usm'], ef=i['ef'], efs=i['efs'], prime=i['prime'])
    return dict(mode='lens', prof=prof, hand={}, bh=BH)
