# Phân tích lỗi: Đếm số cách đi trong trò chơi "Lì xì" (MoMo)

## 1. Liệt kê tay các cách đi và phân tích trường hợp cơ sở (Base Case)

### Liệt kê tay các cách đi:
* **Bản đồ 2 ô (2 cách):**
  1. `1 - 1` (tiến 1 ô, sau đó tiến 1 ô)
  2. `2` (tiến thẳng 2 ô)
* **Bản đồ 3 ô (3 cách):**
  1. `1 - 1 - 1`
  2. `1 - 2`
  3. `2 - 1`
* **Bản đồ 4 ô (5 cách):**
  1. `1 - 1 - 1 - 1`
  2. `1 - 1 - 2`
  3. `1 - 2 - 1`
  4. `2 - 1 - 1`
  5. `2 - 2`

### Giá trị đúng của `route_count(0)` và `route_count(1)`:
* `route_count(1) = 1`: Bản đồ 1 ô chỉ có 1 cách duy nhất là tiến `1` ô.
* `route_count(0) = 1`: Theo quy ước và công thức truy hồi `route_count(2) = route_count(1) + route_count(0)`, vì `route_count(2) = 2` và `route_count(1) = 1` nên `route_count(0)` bắt buộc phải bằng `1` (người chơi đã đứng sẵn ở đích, có 1 cách là không đi bước nào).

### Lỗi của câu lệnh `if cells <= 1: return cells`:
1. **Sai với `cells = 0`:** Khi `cells = 0`, hàm trả về `0` thay vì `1`. Điều này kéo theo toàn bộ các giá trị phía sau bị lệch (bản đồ 2 ô tính ra `1 + 0 = 1` thay vì `2`, bản đồ 5 ô ra `5` thay vì `8`, bị lùi đi 1 bậc trong dãy Fibonacci).
2. **Sai với `cells < 0` (số ô âm):** Khi truyền số âm (ví dụ `cells = -3`), điều kiện `cells <= 1` đúng nên hàm trả về chính số âm đó (`-3`) thay vì trả về `0` theo quy ước.

---

## 2. Trả lời ba câu hỏi kiểm tra đệ quy cho mã hiện tại

1. **Trường hợp cơ sở trả đúng chưa?**
   * **Chưa đúng.** Chỉ đúng duy nhất với `cells = 1` (trả về `1`). Sai với `cells = 0` (trả về `0` thay vì `1`) và sai với `cells < 0` (trả về số âm thay vì `0`).
2. **Từ kết quả của bài toán nhỏ hơn, phần ghép ra kết quả lớn đúng chưa?**
   * **Đúng.** Công thức `route_count(cells - 1) + route_count(cells - 2)` hoàn toàn chính xác vì để đến được ô thứ $n$, lượt cuối cùng chỉ có thể xuất phát từ ô $n-1$ (tiến 1 ô) hoặc ô $n-2$ (tiến 2 ô).
3. **Mỗi lần gọi có tiến về trường hợp cơ sở không?**
   * **Có.** Với đầu vào `cells > 1`, cả hai lời gọi đệ quy đều giảm tham số (`cells - 1` và `cells - 2`), chắc chắn sẽ chạm tới `1` hoặc `0` và dừng lại.
* **Với `cells` âm thì hàm hiện tại trả về gì?**
  * Hàm trả về chính giá trị âm `cells` đó (ví dụ `route_count(-5)` trả về `-5`) do nhánh `if cells <= 1: return cells` bắt cả các số âm.

---

## 3. Cây lời gọi của `route_count(5)`

```text
                        route_count(5)
                       /              \
           route_count(4)            route_count(3)
           /            \            /            \
   route_count(3)  route_count(2)  route_count(2)  route_count(1)
     /        \      /        \      /        \
  rc(2)      rc(1) rc(1)      rc(0) rc(1)      rc(0)
  /   \
rc(1) rc(0)
```
*(Ghi chú: `rc` là viết tắt của `route_count`)*

* Số lần xuất hiện của `route_count(3)`: **2 lần**.
* Số lần xuất hiện của `route_count(2)`: **3 lần**.

---

## 4. Thống kê số lời gọi hàm và nguyên nhân treo màn hình

Khi gắn biến đếm toàn cục `calls += 1` ở đầu hàm `route_count(n)` (sau khi đã sửa đúng trường hợp cơ sở), số lời gọi đệ quy thực tế thu được như sau:

| Giá trị `n` | Kết quả `route_count(n)` | Tổng số lời gọi hàm (`calls`) |
| :---: | :---: | :---: |
| `10` | `89` | `177` |
| `20` | `10,946` | `21,891` |
| `25` | `121,393` | `242,785` |

### Vì sao bản đồ 40 ô làm màn hình đứng yên?
* Do các bài toán con bị chồng lấn (overlapping subproblems) và không được lưu lại kết quả, cây đệ quy phân nhánh đôi liên tục. Số lời gọi hàm tăng theo cấp số nhân với độ phức tạp thời gian là **$O(2^n)$** (chính xác hơn là $O(\phi^n)$ với $\phi pprox 1.618$).
* Với `n = 40`, số lời gọi hàm lên tới khoảng **331,160,281 lần** (hơn 331 triệu lời gọi), mất vài chục giây đến hơn một phút trên Python nên màn hình bị đứng yên. Với `n = 80`, số lời gọi vượt quá $10^{16}$, mất hàng chục năm mới chạy xong.

---

## 5. Giải pháp cải thiện và đánh giá độ phức tạp

* **Phương pháp lựa chọn:** Sử dụng kỹ thuật ghi nhớ kết quả (Memoization) bằng decorator `@lru_cache(maxsize=None)` từ thư viện chuẩn `functools` (hoặc quy hoạch động dùng vòng lặp từ dưới lên).
* **Số lần tính thật sự cho `route_count(80)`:**
  * Nhờ cơ chế lưu trữ kết quả đã tính vào bộ nhớ đệm (cache), mỗi bài toán con từ `0` đến `80` chỉ bị tính đúng **1 lần duy nhất** (các lần gọi trùng lặp sau đó lấy trực tiếp từ cache trong $O(1)$).
  * Do đó, `route_count(80)` chỉ cần đúng **81 lần tính thật sự** (tương ứng các giá trị `cells` từ `0` đến `80`).
* **Độ phức tạp thời gian (Big-O):** **$O(n)$** (tuyến tính), phản hồi gần như tức thì (< 0.001 giây với `n = 80`).

---

## 6. Ba bộ dữ liệu kiểm thử (Test Cases)

| STT | Bộ dữ liệu đầu vào (`cells`) | Kết quả mong đợi | Ý nghĩa kiểm thử |
| :---: | :---: | :---: | :--- |
| 1 | `cells = 0` | `1` | Kiểm tra trường hợp cơ sở biên dưới (người chơi đã ở sẵn đích). |
| 2 | `cells = 4` | `5` | Kiểm tra trường hợp thông thường, khớp với kết quả liệt kê tay (`1-1-1-1`, `1-1-2`, `1-2-1`, `2-1-1`, `2-2`). |
| 3 | `cells = -5` | `0` | Kiểm tra ngoại lệ đầu vào số âm theo đúng quy ước nghiệp vụ. |
