# Hệ thống quản lý hóa đơn Rikkei Coffee

class CoffeeOrder:
    # Class Attribute
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    # Thêm món
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Property chỉ đọc
    @property
    def total_amount(self):
        return self.__total_amount

    # Tính tổng tiền sau VAT
    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    # Class Method cập nhật VAT
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate
            
# Tạo hóa đơn

order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món

order_table1.add_item(50000)
order_table2.add_item(30000)

print("===== Trước khi đổi VAT =====")
print(order_table1.total_amount)
print(order_table2.total_amount)

# Thử sửa trực tiếp tổng tiền

try:
    order_table1.total_amount = 0
except AttributeError:
    print("\nKhông thể sửa trực tiếp total_amount!")

# Cập nhật VAT cho toàn hệ thống

CoffeeOrder.update_vat_rate(0.08)

print("\n===== Sau khi đổi VAT =====")

print(f"VAT Bàn 1: {order_table1.vat_rate}")
print(f"VAT Bàn 2: {order_table2.vat_rate}")

print(f"Tổng tiền Bàn 1 sau VAT: {order_table1.calculate_final_bill()} VNĐ")
print(f"Tổng tiền Bàn 2 sau VAT: {order_table2.calculate_final_bill()} VNĐ")