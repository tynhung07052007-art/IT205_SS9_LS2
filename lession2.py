# Phân tích lỗi
# Sau khi chạy express_orders.insert(0, "GE100-FAST")  
# Thì "GE100-FAST" được chèn vào đầu danh sách, các phần tử cũ bị đẩy sang phải.
# Danh sách trở thành: ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"].

# Vì sao dòng express_orders[1] = "GE102-UPDATED" sửa nhầm "GE101"?  
# Sau khi chèn "GE100-FAST" vào đầu, "GE101" nằm ở vị trí index 1. Do đó lệnh này sửa "GE101" thay vì "GE102-WRONG".

# Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index nào?  
# "GE102-WRONG" nằm ở index 2.

# Vì sao dòng express_orders.pop(3) không xóa đúng đơn hàng bị hủy?  
# pop(3) xóa phần tử tại vị trí index 3, nhưng sau khi chèn thêm phần tử, vị trí của "GE103-CANCEL" đã thay đổi. Kết quả là xóa nhầm phần tử khác.

# Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() như thế nào?
# express_orders.remove("GE103-CANCEL")

# Phương thức pop() không truyền index sẽ lấy phần tử ở đâu?  
# Mặc định pop() lấy phần tử cuối cùng trong danh sách.

# Vì sao dòng current_order = express_orders.pop() lấy sai đơn hàng đang giao?  
# Vì nó lấy phần tử cuối cùng "GE104", thay vì phần tử đầu tiên "GE100-FAST".

# Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao, cần viết lệnh như thế nào?
# current_order = express_orders.pop(0)

# Muốn chương trình cho ra kết quả đúng, cần sửa lại những dòng nào?
# Sửa dòng cập nhật đơn hàng sai: thay vì express_orders[1] = ..., 
# phải sửa đúng index hoặc dùng express_orders[express_orders.index("GE102-WRONG")] = "GE102-UPDATED".
# Sửa dòng xóa đơn hàng hủy: dùng remove("GE103-CANCEL").
# Sửa dòng lấy đơn hàng đầu tiên: dùng pop(0) thay vì pop().


# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")
# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")
# Sửa mã đơn hàng bị nhập sai
express_orders[express_orders.index("GE102-WRONG")] = "GE102-UPDATED"
# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")
# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
