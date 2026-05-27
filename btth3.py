total_invoice = int(input("Nhập số lượng hóa đơn trong ca: "))
max = None
min = None
for i in range(1,total_invoice +1):
    value_invoice = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    if i == 1 :
        max = value_invoice
        min = value_invoice
    else :
        if value_invoice > max :
            max = value_invoice
        if value_invoice < min:
            min = value_invoice

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min} VND")

