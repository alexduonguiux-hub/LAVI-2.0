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

Hoa 700, x 514, mặt cờ b d h k l 767 (mũi 783), chân p q −200, đuôi g j y −214. Vòng vượt 14. Đỉnh A V W M N vượt 8, cắt bằng rộng 36.

## 3. Bảng nét

| | Hoa | Thường | Số |
|---|---|---|---|
| Thân đứng | 96 | 86 | 88 |
| Sườn vòng | 101 | 88 | 93 |
| Đỉnh vòng | 24 | 20 | 24 |
| Chéo đậm / mảnh (K M N W X Z) | 95 / 25 | 84 / 23 | |
| Chéo của A V Y v y | 98 / 27 | 87 / 25 | |
| Thanh ngang, tay | 21 | 21 | 57 (2 5 7), 26 (4) |

Thân mảnh của M N U: 26.

## 4. Chân và đầu nét

- Chân: đáy phẳng, đầu cắt đứng dày 12, mặt trên một vết cong cao 57. Chân trong lòng n h m: 68. Khe giữa hai chân trong một chữ không dưới 26.
- Chân nét chéo cong theo đúng độ xiên của nét, không phồng ở góc nhọn.
- Cờ đầu thân: mặt trên nằm ngang rồi hất lên 16, mũi vát 45°.
- **Mỏ** là đầu nét chung của cả bộ: mép ngoài thẳng đứng, đầu cắt 13, mép trong một cung về đỉnh lòng. Đỉnh vòng phải mảnh; đỉnh dày thì mỏ thành một cục.
  - Mỏ rủ xuống: a c f r s g C G S T E F Z 2 3 6 7 ?
  - Mỏ quay lên: j y J 3 5 9, cánh dưới của L E Z, chân S s. Cao 106–108 ở j y, 168 ở số, 184 ở J.
- **Đuôi thon** chỉ dành cho nét thoát ở chân chữ: a c e t C R Q. Thon rồi cắt vuông góc với nét, dày 11–12.
- Thanh ngang f t đ: dày đều 21, hai đầu cắt vuông.

## 5. Nhóm móc: a f g j y J 6 9

Đã so với 17 họ serif mở, cắt ở độ hẹp và độ đậm gần font này nhất. Ba điều gần như họ nào cũng giữ:

1. Đầu móc luôn có sức nặng: mỏ, giọt hoặc nhát cắt. Không họ nào vẽ móc f dày đều rồi vuốt nhọn như bản cũ.
2. Nét mảnh của y đi thẳng tới sát chỗ lượn.
3. Nửa dưới của g là một nét chạy liền từ đoạn nối, không phải một vòng tròn gắn thêm.

Từ đó:

- **f**: đỉnh vòm 23, móc vươn 162 khỏi thân (.32 x), đầu là mỏ của c.
- **j y J**: hai mép thân lượn một hơi vào đáy, cuối đuôi là mỏ quay lên. y giữ nét mảnh tới hết chỗ lượn. J đứng trên dòng.
- **6 9**: lưng là sườn số 0, đầu là mỏ của C. 9 là 6 xoay nửa vòng. 3 và 5 đi theo ở đáy.
- **g**: nét rời bụng mảnh 18, nở ở sườn trái 56, vắt ngang 70, vòng xuống, đáy 20.
- **a**: bụng rời thân mảnh 21 ở .58 x, tròn một hơi, chỗ rộng nhất nằm thấp. Đuôi như t.

Mọi mép cong ở nhóm này chỉ khai vài nút có hướng, để máy tìm đường êm nhất. Đặt tay nắm bằng tay là nguyên nhân bản cũ bị gợn.

## 6. Độ đậm

Đo bằng `sources/xam.py`: xếp chữ thành dòng có kerning, làm mờ như nheo mắt, đọc từng chữ sáng hay tối hơn cả dòng.

| Độ lệch, % | Trước | Nay | 10 họ so sánh |
|---|---|---|---|
| Chữ thường | 6,4 | 5,6 | 3,9 – 8,4 |
| Chữ hoa | 9,7 | 8,3 | 8,4 – 12,2 |
| Số | 6,6 | 5,0 | 3,4 – 14,1 |

- Cân bằng bề rộng trước: O D C G H M R B n h m u 8 nới ra; U V A Y v y c thu lại.
- Nét chéo của A V Y v y đậm hơn các nét chéo khác 3, vì chỉ có hai nét quanh một khoảng trắng lớn.
- K k: chân tách khỏi thân 36–42 rồi mới gặp tay. Gặp sát thân thì thành một cục tối.
- Nét đậm của x X là một đường thẳng suốt, không so le.
- Số: cao bằng hoa, mỗi số một bề rộng, nét gần chữ thường.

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
cd daotro/sources && python3 build.py && python3 kiem.py && python3 sheet.py && python3 xam.py
```
