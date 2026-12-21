# Phân tích và thiết kế: tài khoản cảnh báo VietinBank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Kiểm tra giao dịch | Chuỗi tài khoản và số tiền | `CHẶN: tài khoản <số> nằm trong danh sách cảnh báo` hoặc `Cho phép chuyển <tiền>đ tới <số>` | Tài khoản sai hoặc tiền sai phát sinh ValueError; menu thêm tiền tố `Lỗi: ` |
| Thêm cảnh báo | Chuỗi tài khoản | Hàm trả số chuẩn hóa; menu in `Đã thêm <số>. Danh sách có <n> tài khoản.` | Từ chối số sai hoặc trùng sau chuẩn hóa, không thay đổi set |
| Kiểm tra lô | Các tài khoản cách nhau dấu phẩy | Hàm trả `(số bị chặn, tổng số, list bị chặn)`; menu in `Chặn <số>/<tổng>: <các số>` | Mục rỗng, dấu phẩy thừa hoặc số sai: lỗi tài khoản; không trả kết quả một phần |
| Đo | n = 10000, 20000, 40000; q = 2000 | Các bộ `(n, list_ms, set_ms)` và bảng thời gian | Dựng dữ liệu ngoài vùng tính giờ; cùng truy vấn cho hai cách |
| Thoát | Lựa chọn `5` | `Đã đóng công cụ kiểm tra. Tạm biệt!` | EOF hoặc Ctrl+C cũng kết thúc nhẹ nhàng |

Tài khoản giữ dưới dạng chuỗi để bảo toàn số 0 ở đầu. Bỏ dấu cách và dấu gạch ngang, yêu cầu 9–14 chữ số ASCII. `1903 5566 7788` và `1903-5566-7788` cùng thành `190355667788`. Rỗng, toàn dấu phân cách, có chữ, ít hơn 9 hoặc nhiều hơn 14 chữ số báo `Số tài khoản phải gồm 9 đến 14 chữ số`.

Tiền được bỏ khoảng trắng hai đầu, yêu cầu chỉ chứa chữ số và giá trị từ 10000. Rỗng, chữ, âm, số thập phân hoặc dưới 10000 báo `Số tiền phải là số nguyên từ 10000 trở lên`. Kiểm tra tài khoản trước, tiền sau, rồi mới tra cảnh báo. Tiền hợp lệ được định dạng bằng `money`.

Thêm số trùng dù viết khác kiểu báo `Tài khoản đã có trong danh sách cảnh báo`. Lô giữ nguyên thứ tự và số lần xuất hiện của các số bị chặn; không có số bị chặn thì trả list rỗng. Lô rỗng cũng là lỗi tài khoản.

Menu nhận chuỗi 1–5. Rỗng, chữ hoặc số ngoài phạm vi in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi tiếp tục.

## 2. Luồng chương trình

1. Gọi `build_index(make_blacklist())`: chuẩn hóa từng số và tạo set một lần, tự loại trùng. Nếu iterable chứa số sai, hàm phát sinh ValueError.
2. In menu và đọc lựa chọn dưới dạng chuỗi.
3. Chức năng 1: đọc cả tài khoản và tiền; chuẩn hóa tài khoản, kiểm tra tiền, tra `in` trên set, trả thông báo để menu in.
4. Chức năng 2: chuẩn hóa, kiểm tra trùng, thêm vào set, in số vừa thêm và kích thước set. Các lần tra tiếp theo dùng set đã cập nhật.
5. Chức năng 3: tách chuỗi bằng dấu phẩy, lần lượt chuẩn hóa và tra set; đếm tổng, lưu số bị chặn theo thứ tự nhập. Chỉ in khi toàn bộ lô hợp lệ.
6. Chức năng 4: với mỗi n, dựng list số liên tiếp, set tương ứng và q số vắng mặt. Dùng `timeit.timeit` đo riêng hai vòng tra `in`, đổi giây sang mili giây và in bảng. Chi phí vòng lặp giống nhau được tính trong cả hai phép đo; không tính dựng dữ liệu, chuẩn hóa hoặc in.
7. Chức năng 5: chào và thoát; lựa chọn khác báo menu sai.
8. Bắt ValueError, in `Lỗi: <thông báo>` rồi quay lại bước 2. EOF/Ctrl+C kết thúc chương trình.

Hàm nghiệp vụ không gọi `input()` hay `print()`; menu chịu trách nhiệm giao tiếp.

## 3. Số đo trên máy của bạn

Đo ngày 21/12/2026 trên Windows 11, Python 3.12.10 bằng `bench((10000, 20000, 40000))`, mỗi cách tra 2000 số vắng mặt. Đây là số đo một lần chạy thực tế.

| n | list (ms) | set (ms) | Tỉ lệ list / set so với n trước |
|---|---|---|---|
| 10000 | 143.1152 | 0.5664 | — |
| 20000 | 292.3168 | 0.3092 | 2.04 / 0.55 lần |
| 40000 | 632.5146 | 0.3222 | 2.16 / 1.04 lần |

List tăng khoảng gấp đôi khi n gấp đôi. Set vẫn dưới 1 ms trong lần đo này và không tăng tỉ lệ thuận với n. Thời gian set rất ngắn nên tải máy, bộ nhớ đệm và bộ lập lịch có thể làm tỉ lệ dao động; không suy ra set nhanh lên khi dữ liệu tăng. Truy vấn vắng mặt buộc list duyệt hết; truy vấn trúng ở đầu list có thể nhanh hơn.

## 4. Big-O của in trên list và set

Gọi n là số tài khoản cảnh báo, q là số cần tra. Tài khoản dài tối đa 14 chữ số nên coi chi phí băm/so sánh một số là hằng số.

| Công việc | List | Set |
|---|---|---|
| Một lần `in` | Tốt nhất O(1), trung bình/xấu nhất O(n) | Trung bình O(1), xấu nhất O(n) do va chạm băm |
| q lần tra | Trung bình/xấu nhất O(qn) | Trung bình O(q), xấu nhất O(qn) |
| Dựng n phần tử | O(n) | Trung bình O(n), xấu nhất O(n²) |
| Dựng rồi tra q số | Trung bình/xấu nhất O(n + qn) | Trung bình O(n + q), xấu nhất O(n² + qn) |

Cả hai dùng O(n) bộ nhớ; set thường có hệ số bộ nhớ lớn hơn để duy trì bảng băm. Thêm set kể cả kiểm tra trùng trung bình O(1); một lần thêm có thể O(n) khi mở rộng bảng.

Kiểm tra lô dùng set có thời gian trung bình O(q), cộng chi phí đọc chuỗi. Bộ nhớ phụ O(L + k), với L là độ dài chuỗi lô và k là số lượt bị chặn: `split` tạo các mục đầu vào và list kết quả chứa số bị chặn. Không dựng lại set trong mỗi lần tra.

## 5. Kết luận gửi ban quản lý

Nên dùng set chuẩn hóa, tạo một lần và tái sử dụng cho các giao dịch và lô. Số đo cho thấy thời gian list tăng khoảng gấp đôi khi danh sách gấp đôi, trong khi set gần như ổn định ở quy mô đã đo. Chi phí dựng set được trả một lần, phù hợp với việc tra nhiều lần mỗi ngày. Đổi lại, set tốn thêm bộ nhớ và không bảo đảm thứ tự; thứ tự kết quả lô được giữ riêng bằng list.

Đã chạy `python kiem_tra.py`: đạt 5/5 mục, gồm lô 100000 tài khoản trên set 200000 tài khoản trong giới hạn 2 giây và kịch bản menu có dữ liệu sai. Giữ nguyên `kiem_tra.py` và các hàm có sẵn `make_blacklist`, `money`, `show_menu`. Dữ liệu thêm chỉ tồn tại trong phiên chạy vì đề không yêu cầu lưu tệp.
