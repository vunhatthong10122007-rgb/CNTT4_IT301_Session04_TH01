# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | không | danh sách hóa đơn | Danh sách rỗng |
| 2 | int | thêm hóa đơn thành công | số tiền không trong khoảng 1000-5000000 và không phải số nguyên  |
| 3 | int | hiển thị số đơn trong ngưỡng cần tìm | ngưỡng phải là số nguyên dương  |
| 4 | không | hiển thị hóa đơn có số tiền lớn nhất | |
| 5 | không | thoát chương trình |  |

## 2. Luồng chương trình
- hiển thị menu sau mỗi lần chọn chức năng nếu chọn 5 thì thoát chương trình 
    - chọn 1: duyệt qua danh sách hiển thị bill
    - chọn 2: cho người dùng nhập sau đó thêm vào cuối danh sách hiển thị thành công
    - chọn 3: nhập ngưỡng máy tính cầm đi so sánh với các kết quả đếm hóa đơn trong ngưỡng đó
    - chọn 4: so các phần từ với nhau cái nào lớn nhất thì hiển thị 

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | bills rỗng -> trả về 0 | bills[0] // 10000 + total_points(bills[1:]) | Mỗi lần gọi cắt bỏ phần tử đầu (bills[1:]), độ dài giảm 1 cho đến khi rỗng |
| count_big | bills rỗng -> trả về 0 | Cộng 1 (nếu bills[0] >= threshold) với count_big(bills[1:], threshold) | Mỗi lần gọi cắt bỏ phần tử đầu (bills[1:]), độ dài giảm 1 cho đến khi rỗng |
| largest | bills rỗng -> None; còn 1 phần tử -> bills[0] | So sánh bills[0] với largest(bills[1:]) lấy giá trị lớn hơn | Mỗi lần gọi độ dài giảm 1 cho đến khi còn 1 phần tử |
