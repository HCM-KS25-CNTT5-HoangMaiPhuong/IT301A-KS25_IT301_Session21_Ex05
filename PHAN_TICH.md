# Phân tích lỗi đối soát hai khoản đặt cọc

## 1. Chạy tay mã hiện tại với khoản chuyển 700

Sổ mẫu là `[900, 350, 1250, 600, 350, 800]`. Mã cũ thêm khoản hiện tại vào `seen` trước khi tra.

| `j` | `amounts[j]` | `seen` lúc tra | `need` | Kết quả tra |
|---:|---:|---|---:|---|
| 0 | 900 | `[900]` | -200 | Không có, xét tiếp |
| 1 | 350 | `[900, 350]` | 350 | Có ở vị trí 1, dừng và trả `((1, 1), 2)` |

## 2. Lỗi ghép một đơn với chính nó

Dòng `seen.append(amounts[j])` chạy trước `if need in seen`, trái với thứ tự B4 tra trước và B5 ghi sau. Khi `transfer == 2 * amounts[j]`, giá trị cần tra bằng khoản hiện tại. Lần đầu gặp 350 ở `j = 1`, mã cũ đã ghi 350 nên tìm ngay chính vị trí 1. Khoản 1800 cũng ghép sai vị trí 0 với chính nó vì có khoản 900.

Với 1500, hàm gặp 600 ở vị trí 3 và tìm được 900 đã ghi từ vị trí 0. Với 1600, hàm gặp 1250 ở vị trí 2 và tìm được 350 đã ghi từ vị trí 1. Trước hai lần khớp đó, các vòng không gặp giá trị bằng một nửa khoản chuyển tương ứng, nên hai ví dụ vẫn trả đúng.

## 3. Vì sao một vòng lặp mà vẫn O(n²)

Trong mã cũ, ở vòng `j`, list đã có `j + 1` phần tử vì vừa thêm khoản hiện tại. Nếu mọi phép tra đều trượt, toán tử `in` quét toàn bộ list mỗi lần. Với 60.000 đơn, tổng số phép so là `1 + 2 + ... + 60.000 = 60.000 × 60.001 / 2 = 1.800.030.000`. Trường hợp này xảy ra với sổ gồm các số 1 đến 60.000 và khoản chuyển `10**9`. Chi phí quét bên trong `in` làm tổng thời gian thành O(n²), dù mã nguồn chỉ viết một vòng `for`.

## 4. Ghi gì vào từ điển

`seen[amount] = j` ghi số tiền làm khóa và vị trí gốc làm giá trị. Khi tìm thấy phần bù, `seen[need]` lấy chỉ số `i` để trả `(i, j)` và in đúng vị trí. Nếu chỉ lưu số tiền trong một tập hợp, phép tra chỉ trả lời khoản cần tìm đã xuất hiện hay chưa. Muốn tìm vị trí sẽ phải lưu thêm thông tin hoặc dò lại sổ.

## 5. Chạy tay sau khi sửa với khoản chuyển 700

| `j` | `amounts[j]` | `seen` lúc tra | `need` | Kết quả tra |
|---:|---:|---|---:|---|
| 0 | 900 | `{}` | -200 | Không có, ghi `900: 0` |
| 1 | 350 | `{900: 0}` | 350 | Không có, ghi `350: 1` |
| 2 | 1250 | `{900: 0, 350: 1}` | -550 | Không có, ghi `1250: 2` |
| 3 | 600 | `{900: 0, 350: 1, 1250: 2}` | 100 | Không có, ghi `600: 3` |
| 4 | 350 | `{900: 0, 350: 1, 1250: 2, 600: 3}` | 350 | Có ở vị trí 1, dừng và trả `((1, 4), 5)` |

Khi dừng ở vị trí `j = 4`, hàm đã xét `j + 1 = 5` khoản. Nếu hết sổ mà chưa khớp thì hàm trả `(None, len(amounts))`.

## 6. Sổ có nhiều đơn cùng số tiền

Khi tra ở `j = 4`, `seen[350] = 1` vì khoản 350 tại vị trí 4 chưa được ghi. Với khoản chuyển 700 và ba đơn cùng cọc 350, nếu chưa có cặp khác được tìm thấy trước đó, hàm trả hai vị trí xuất hiện đầu tiên của 350, ngay khi gặp đơn 350 thứ hai. Ví dụ sổ `[350, 350, 350]` trả `((0, 1), 2)`. Phép gán có thể cập nhật khóa trùng đối với khoản chuyển khác, nhưng giá trị lưu luôn là một vị trí nhỏ hơn vị trí đang tra.

## 7. Độ phức tạp và so sánh với hai con trỏ

Hàm mới duyệt tối đa `n` khoản. Mỗi lần tra hoặc ghi từ điển tốn O(1) trung bình, nên toàn bộ hàm tốn O(n) thời gian trung bình. Từ điển giữ tối đa `n` số tiền khác nhau, tương ứng O(n) bộ nhớ phụ. Dữ liệu 60.000 đơn không khớp trả `(None, 60000)` trong 5,43 ms ở một lần đo `perf_counter` trên máy chạy thử. Test gốc với giới hạn 2 giây cũng đạt.

Hai con trỏ cần dãy đã xếp. Xếp trực tiếp làm đổi thứ tự và chỉ số trong sổ. Có thể xếp bản sao chứa các cặp số tiền và chỉ số gốc, nhưng phải tạo bản sao O(n), sắp xếp O(n log n) rồi mới duyệt. Từ điển xử lý ngay thứ tự ghi sổ và giữ được chỉ số gốc.

## 8. Bộ dữ liệu thử

| Trường hợp | Sổ | Khoản chuyển | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---:|---|---|
| Sổ rỗng | `[]` | 1500 | `(None, 0)` | `(None, 0)` |
| Một đơn | `[350]` | 1500 | `(None, 1)` | `(None, 1)` |
| Hai đơn cùng số tiền | `[350, 350]` | 700 | `((0, 1), 2)` | `((0, 1), 2)` |
| Khoản chuyển gấp đôi một đơn duy nhất | `[900, 350, 1250, 600, 350, 800]` | 1800 | `(None, 6)` | `(None, 6)` |
| Nhiều đơn, không có cặp | `[350, 600, 900]` | 1700 | `(None, 3)` | `(None, 3)` |

Bộ test gốc đạt 5/5. Kịch bản trong `doi_soat_dat_coc.py` in đúng cả năm dòng của đề.
