# Phân tích lỗi: số dư tiết kiệm online

## 1. Chạy tay balance_after(10000000, 6, 3)

| Tầng (years) | Giá trị trả về | Lãi được tính trên |
|---|---|---|
| 1 | 10600000 | principal = 10000000 |
| 2 | 11200000 | principal = 10000000 |
| 3 | 11800000 | principal = 10000000 |

Giải thích:

balance_after(10000000, 6, 3) gọi xuống:

3 → 2 → 1

Tại years = 1:

10.000.000 + 10.000.000 × 6 // 100 = 10.600.000

Sau đó quay lên:

years = 2:

10.600.000 + 10.000.000 × 6 // 100 = 11.200.000

years = 3:

11.200.000 + 10.000.000 × 6 // 100 = 11.800.000

Lỗi là các năm sau vẫn tính lãi trên số tiền gốc ban đầu (`principal`) thay vì số dư của năm trước.

Vì sao năm 1 vẫn đúng:

Ở năm đầu tiên, số dư đầu năm chính là tiền gửi ban đầu.

Do đó:

số dư đầu năm 1 = principal

nên việc tính lãi trên principal vẫn cho kết quả đúng.

---

## 2. Phần ghép đúng

Theo quy định lãi kép:

Số dư năm hiện tại được tính từ số dư năm trước.

Công thức:

Số dư năm n = Số dư năm (n - 1) + Số dư năm (n - 1) × rate // 100

Phần ghép đúng:

- Lấy kết quả của bài toán nhỏ hơn:
  `previous = balance_after(principal, rate, years - 1)`

- Tính lãi trên `previous`.

- Cộng lãi vào `previous`.

Như vậy:

B(0) = principal

B(n) = B(n-1) + B(n-1) × rate // 100

Kiểm tra 3 năm:

Năm 0: 10000000

Năm 1:
10000000 + 600000 = 10600000

Năm 2:
10600000 + 636000 = 11236000

Năm 3:
11236000 + 674160 = 11910160

Kết quả đúng: 11910160

---

## 3. years = 0 và cơ sở đúng

Khi gọi:

balance_after(10000000, 6, 0)

Code cũ không có trường hợp years = 0 nên tiếp tục gọi:

balance_after(10000000, 6, -1)

Sau đó tiếp tục:

-2, -3, -4,...

Lời gọi không tiến về trường hợp dừng nên gây ra RecursionError.

Trường hợp cơ sở đúng phải là:

years == 0

Vì:

0 năm nghĩa là chưa hưởng lãi, số dư vẫn bằng số tiền gửi ban đầu.

Kết quả:

balance_after(10000000,6,0) = 10000000

---

## 4. Chạy tay history(10000000, 6, 2)

Luồng gọi:

history(2)
↓
history(1)
↓
history(0)

Tại history(0):

Trả về:

[10000000]


Tại history(1):

Thực hiện:

history(0).append(balance_after(...,1))

List sau append:

[10000000,10600000]

Nhưng append() không trả về list mà trả về None.

Vì vậy:

history(1) trả về None.


Tại history(2):

Code trở thành:

None.append(balance_after(...,2))

nên gây lỗi:

AttributeError: 'NoneType' object has no attribute 'append'

---

## 5. history sau khi sửa; số lời gọi

Cách sửa:

- Lấy list của năm trước.
- Thêm số dư năm hiện tại.
- Trả lại list.

Ví dụ:

history(3)

gọi:

history(2)
→ history(1)
→ history(0)

Sau đó quay lên thêm từng năm.

Nếu mỗi tầng gọi lại balance_after thì tổng số lời gọi là:

1 + 2 + 3 + ... + n

Độ phức tạp:

O(n²)

Có thể tối ưu bằng cách chỉ tạo lịch sử một lần, mỗi năm thêm một phần tử.

Khi đó số lời gọi là:

n lần

Độ phức tạp:

O(n)

---

## 6. Làm tròn từng năm và làm tròn ở cuối

| Số tiền | Lãi suất | Số năm | Làm tròn từng năm | Làm tròn ở cuối |
|---|---|---|---|---|
| 199 | 3% | 2 | 210 | 211 |

Giải thích:

Làm tròn từng năm:

Năm 1:

199 × 3% = 5.97

Làm tròn xuống:

199 + 5 = 204

Năm 2:

204 × 3% = 6.12

Làm tròn xuống:

204 + 6 = 210


Nếu tính một lần cuối:

199 × 1.03² = 211.0709

Làm tròn cuối:

211

Hai cách cho kết quả khác nhau.

Vì vậy phải làm tròn sau từng năm theo đúng quy định ngân hàng.