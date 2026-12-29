# Dao Trổ — sổ luật

Serif hẹp, tương phản cao. Dựng từ sổ luật rút ra khi đọc mẫu Epika Serif Extra Condensed (`nghien-cuu/epika-serif/RULES.md`): lấy tỉ lệ, cách đặt nét và tinh thần, không đồ nét, không dùng file font đó. "Dao Trổ" là tên làm việc.

Đơn vị 1000 / em. Mọi con số nằm ở `sources/parts.py`.

## 1. Khác mẫu ở đâu

| | Mẫu | Dao Trổ |
|---|---|---|
| Chân | thường 51, hoa 60 | **thường 74, hoa 92** (bên hở 90 / 110) |
| Thanh e | nêm, dày dần sang phải | thẳng, dày đều 21 |
| Mỏ S | lưng võng, có gót | vai lồi một cung, không võng |
| Chấm i | elip đứng | tròn 112 |
| Tai r | mỏ dựng đứng | giữ |

## 2. Khung

Hoa 700, x 514, mặt cờ b d h k l 767 (mũi 783), chân p q −186, đuôi g j y −202. Vòng vượt 14. Đỉnh A V W M N vượt 8, cắt bằng rộng 36.

## 3. Bảng nét

| | Hoa | Thường | Số |
|---|---|---|---|
| Thân đứng | 96 | 86 | 88 |
| Sườn vòng | 104 | 90 | 93 |
| Đỉnh vòng | 24 | 20 | 24 |
| Chéo đậm / mảnh | 97 / 25 | 87 / 23 | |
| Thanh ngang, tay | 21 | 21 | 60 (2 5 7) |

Thân mảnh của M N U: 26.

## 4. Chân và đầu nét

- Chân: đáy phẳng, đầu cắt đứng dày 12, mặt trên một vết cong cao 57. Chân trong lòng n h m: 68. Khe giữa hai chân trong một chữ không dưới 26.
- Chân nét chéo cong theo đúng độ xiên của nét, không phồng ở góc nhọn.
- Cờ đầu thân: mặt trên nằm ngang rồi hất lên 16, mũi vát 45°.
- **Mỏ** (đầu nét trên của a c r s g C G S T E F L Z 2 3 7 ?): mép ngoài thẳng đứng, đầu cắt 13, mép trong một cung về đỉnh lòng. Đỉnh vòng phải mảnh; đỉnh dày thì mỏ thành một cục.
- **Móc và đuôi** (f j y, chân a c e t R J Q 3 5 6 9): thon dần rồi cắt vuông góc với nét, dày 11–12.
- Thanh ngang f t đ: dày đều 21, hai đầu cắt vuông.

## 5. Ba chữ đã vẽ lại

- **a**: đầu là mỏ của c quay trái, đỉnh vòng 24. Bụng rời thân mảnh 23 ở .66 x, mép trên lồi một chiều.
- **f**: móc vươn 200 khỏi thân, nặng nhất ở vai rồi thon tới nhát cắt. Trước đó 148: gập gấp như cán ô.
- **y**: nét mảnh đi thẳng qua chân dòng tới −30, sau đó mới nở. Nở ngay từ chân dòng thì đuôi thành quả chuối.

## 6. Số

Cao bằng hoa, mỗi số một bề rộng. Nét gần chữ thường, để số trong câu không đậm hơn chữ.

## 7. Dấu tiếng Việt

- Sắc huyền là nêm 13 → 60, cắt vuông. Mũ, trăng, ngã, hỏi thon về hai đầu.
- Dấu trên chữ hoa thấp còn .92.
- Sắc huyền trên mũ: mỗi dấu một bên. Ngã ngồi giữa.
- **Bốn sừng ơ ư Ơ Ư là một nét**, gốc 22–24 nở tới 56–62, cắt ngang ở đỉnh. Không làm chữ rộng thêm quá 24.
- ư Ư: chân trên bên phải chạy ngang rồi bẻ lên thành sừng.

## 8. Khoảng cách

Hai chân kề nhau cách 28. Hai vòng kề nhau 58. Kerning tính từ khoảng trắng giữa hai chữ, không để hai mũi gần hơn 28; mũi sừng được tới 20.

## 9. Dựng lại

```bash
cd daotro/sources && python3 build.py && python3 kiem.py && python3 sheet.py
```
