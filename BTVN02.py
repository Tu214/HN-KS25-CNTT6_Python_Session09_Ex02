# (1) Phân tích lỗi

# 1. Sau khi chạy express_orders.insert(0, "GE100-FAST"):
#    -> "GE100-FAST" được thêm vào đầu (index 0). Các phần tử cũ bị đẩy lùi sang phải 1 vị trí.
#    -> Danh sách thành: ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]

# 2. Dòng express_orders[1] = "GE102-UPDATED" sửa nhầm "GE101":
#    -> Vì sau khi insert phần tử hỏa tốc vào đầu, "GE101" bị đẩy từ index 0 sang index 1.
#    -> Lúc này, "GE102-WRONG" đã chuyển sang nằm ở INDEX 2.

# 3. Dòng express_orders.pop(3) không xóa đúng đơn bị hủy:
#    -> Vì index của các phần tử thay đổi sau các bước trước. Index 3 lúc này là "GE103-CANCEL" (lệnh này vô tình đúng index nhưng dùng sai bản chất nghiệp vụ).
#    -> Cách xóa đúng bằng remove(): express_orders.remove("GE103-CANCEL")

# 4. Phương thức pop() không truyền index:
#    -> Sẽ mặc định lấy và xóa phần tử ở CUỐI danh sách.

# 5. Dòng current_order = express_orders.pop() lấy sai đơn hàng:
#    -> Vì nó lấy phần tử cuối cùng ("GE104"), trong khi đơn cần giao đầu tiên phải ở đầu danh sách.
#    -> Lệnh đúng để lấy đơn đầu tiên: current_order = express_orders.pop(0)

# 6. Các dòng cần sửa lại để chương trình chạy đúng nghiệp vụ:
#    -> Sửa dòng cập nhật mã: express_orders[2] = "GE102-UPDATED" (hoặc sửa trước khi insert).
#    -> Sửa dòng xóa đơn hủy: express_orders.remove("GE103-CANCEL")
#    -> Sửa dòng lấy đơn đầu tiên: current_order = express_orders.pop(0)


# (2) Sửa lỗi
# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# 1. Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# 2. Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# 3. Sửa mã đơn hàng bị nhập sai (Lúc này "GE102-WRONG" đang ở index 2)
express_orders[2] = "GE102-UPDATED"

# 4. Xóa đơn hàng bị khách hủy bằng phương thức remove()
express_orders.remove("GE103-CANCEL")

# 5. Lấy đơn hàng đầu tiên ra để bắt đầu giao (Sử dụng pop(0))
current_order = express_orders.pop(0)

# In kết quả kiểm tra
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)