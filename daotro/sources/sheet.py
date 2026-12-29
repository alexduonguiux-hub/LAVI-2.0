"""Vẽ hình duyệt từ font đã dựng.  python3 sheet.py"""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); PV = os.path.join(HERE, '..', 'preview'); FT = os.path.join(HERE, '..', 'fonts', 'DaoTro-Regular.otf')


def specimen(out, rows, ink=(24, 22, 20), paper=(243, 239, 230), W=1500, A=2):
    """rows = (chữ, cỡ, giãn dòng). Chữ được shape bằng harfbuzz để kerning và ccmp chạy thật."""
    im = Image.new('RGB', (W * A, int(sum(r[2] for r in rows) + 90) * A), paper); d = ImageDraw.Draw(im); y = 20
    for t, z, lh in rows:
        f = ImageFont.truetype(FT, z * A, layout_engine=ImageFont.Layout.RAQM); y += lh; d.text((60 * A, y * A), t, font=f, fill=ink, anchor='ls'); w = d.textlength(t, font=f) / A
        if w > W - 100: print('TRÀN', t[:20], int(w))
    im.save(os.path.join(PV, out)); print(out, im.size)


if __name__ == '__main__':
    os.makedirs(PV, exist_ok=True)
    specimen('bo-chu.png', [('ABCDEFGHIJKLM', 168, 170), ('NOPQRSTUVWXYZ', 168, 178), ('abcdefghijklmnopq', 168, 178), ('rstuvwxyz đơư ĐƠƯ', 168, 186), ('0123456789 &@₫', 168, 186), ('!? .,:;… ‘’ “” \'" ()/ +=- –— →←', 110, 168)])
    specimen('mau-chu.png', [('Dao Trổ', 400, 330), ('Phố cũ Sài Gòn', 210, 260), ('Giấy điệp, mực nho và lưỡi dao mỏng', 92, 150), ('Nghệ nhân khắc bản gỗ thị, mỗi màu một bản, in tay từng tờ. Năm 1986 giá 2.450₫.', 42, 84), ('Quyển sách mở ra ở trang 37: “Người thợ trổ giấy vẽ bằng khoảng trống, không vẽ bằng nét.”', 38, 58), ('HAVANA TOKYO WARSZAWA · Waffle, Typography, Avenue, Yves', 38, 58)])
    specimen('tieng-viet.png', [('áàảãạ ắằẳẵặ ấầẩẫậ', 128, 160), ('éèẻẽẹ ếềểễệ íìỉĩị', 128, 172), ('óòỏõọ ốồổỗộ ớờởỡợ', 128, 172), ('úùủũụ ứừửữự ýỳỷỹỵ', 128, 172), ('ÁÀẢÃẠ ẮẰẲẴẶ ẤẦẨẪẬ', 104, 172), ('ÉÈẺẼẸ ẾỀỂỄỆ ÍÌỈĨỊ', 104, 156), ('ÓÒỎÕỌ ỐỒỔỖỘ ỚỜỞỠỢ', 104, 156), ('ÚÙỦŨỤ ỨỪỬỮỰ ÝỲỶỸỴ', 104, 156)])
