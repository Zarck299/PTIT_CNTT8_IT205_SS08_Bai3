# Phân tích
# Phân tích Input / Output
# Chức năng 1: Nhập dữ liệu đơn hàng và xem báo cáo thống kê
# - Input
# + sender_name (str)
# + sender_phone (str)
# + pickup_address (str)
# + receiver_name (str)
# + receiver_phone (str)
# + delivery_address (str)
# + delivery_note (str)
# - Output
# + Tên người gửi chuẩn hóa
# + Tên người nhận chuẩn hóa
# + Địa chỉ lấy hàng chuẩn hóa
# + Địa chỉ giao hàng chuẩn hóa
# + Ghi chú giao hàng chuẩn hóa
# + Độ dài ghi chú
# + Số lượng từ trong ghi chú
# + Ghi chú chữ thường
# + Ghi chú chữ hoa
# + Chức năng 2: Chuẩn hóa mã đơn hàng
# Input
# order_code
# Output: mã đơn hàng đã chuẩn hóa
# Chức năng 3: Ẩn số điện thoại
# Input
# sender_phone
# receiver_phone
# Output
# SĐT người gửi: 098*****21
# SĐT người nhận: 097*****32
# Chức năng 4: Tìm kiếm và thay thế từ khóa
# Input
# keyword_old
# keyword_new
# Output
# Số lần xuất hiện
# Ghi chú sau khi thay thế
# Chức năng 5
# Output
# Thoát chương trình

# Giải pháp:
# Chuẩn hóa dữ liệu
# strip()
# title()
# lower()
# upper()
# split()
# join()
# Tìm kiếm và thay thế
# count()
# replace()
# Kiểm tra mã đơn hàng
# startswith()
# upper()
# Kiểm tra số điện thoại
# isdigit()
# len()
# Ẩn số điện thoại
# phone[:3]
# phone[-2:]

# Pseudocode
# Khởi tạo dữ liệu đơn hàng

# Lặp vô hạn

#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu không phải số:
#         Thông báo lỗi
#         quay lại menu

#     Nếu không nằm trong khoảng 1-5:
#         Thông báo lỗi
#         quay lại menu

#     Nếu chọn 1:
#         Nhập dữ liệu đơn hàng

#         Kiểm tra các trường không được rỗng

#         Chuẩn hóa dữ liệu

#         Hiển thị báo cáo

#     Nếu chọn 2:
#         Nhập mã đơn hàng

#         Chuẩn hóa:
#             strip()
#             upper()
#             thay khoảng trắng bằng "-"
#             thêm "GRAB-" nếu chưa có

#         Hiển thị kết quả

#     Nếu chọn 3:
#         Kiểm tra số điện thoại

#         Nếu hợp lệ:
#             Ẩn số điện thoại

#         Nếu không hợp lệ:
#             Thông báo lỗi

#     Nếu chọn 4:
#         Nếu chưa có ghi chú:
#             Thông báo lỗi

#         Ngược lại:
#             Nhập từ khóa cần tìm
#             Nhập từ khóa thay thế

#             Nếu tồn tại:
#                 Đếm số lần xuất hiện
#                 Thay thế
#                 Hiển thị kết quả

#             Nếu không tồn tại:
#                 Thông báo không tìm thấy

#     Nếu chọn 5:
#         Thoát chương trình

#Phần code:
sender_name = ""
sender_phone = ""
pickup_address = ""

receiver_name = ""
receiver_phone = ""
delivery_address = ""

delivery_note = ""
def check_empty(value, field_name):
    if value.strip() == "":
        print(f"{field_name} không được bỏ trống")
        return False
    return True
def validate_phone(phone):

    if not phone.isdigit():
        return False, "Số điện thoại không hợp lệ"

    if len(phone) != 10:
        return (
            False,
            "Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự"
        )

    return True, "Hợp lệ"
def mask_phone(phone):
    return phone[:3] + "*****" + phone[-2:]
while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB =====")
    print("1. Nhập dữ liệu đơn hàng")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ").strip()
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue
    if choice == 1:
        sender_name = input("Tên người gửi: ")
        if not check_empty(sender_name, "Tên người gửi"):
            continue
        sender_phone = input("SĐT người gửi: ")
        if not check_empty(sender_phone, "SĐT người gửi"):
            continue
        pickup_address = input("Địa chỉ lấy hàng: ")
        if not check_empty(pickup_address, "Địa chỉ lấy hàng"):
            continue
        receiver_name = input("Tên người nhận: ")
        if not check_empty(receiver_name, "Tên người nhận"):
            continue
        receiver_phone = input("SĐT người nhận: ")
        if not check_empty(receiver_phone, "SĐT người nhận"):
            continue
        delivery_address = input("Địa chỉ giao hàng: ")
        if not check_empty(delivery_address, "Địa chỉ giao hàng"):
            continue
        delivery_note = input("Ghi chú giao hàng: ")
        if not check_empty(delivery_note, "Ghi chú giao hàng"):
            continue
        sender_name_clean = sender_name.strip().title()
        receiver_name_clean = receiver_name.strip().title()
        pickup_address_clean = " ".join(
            pickup_address.strip().split()
        )
        delivery_address_clean = " ".join(
            delivery_address.strip().split()
        )

        delivery_note_clean = delivery_note.strip()

        print("\n===== BÁO CÁO ĐƠN HÀNG =====")

        print(
            f"Tên người gửi: {sender_name_clean}"
        )

        print(
            f"Tên người nhận: {receiver_name_clean}"
        )

        print(
            f"Địa chỉ lấy hàng: {pickup_address_clean}"
        )

        print(
            f"Địa chỉ giao hàng: {delivery_address_clean}"
        )

        print(
            f"Ghi chú giao hàng: {delivery_note_clean}"
        )

        print(
            f"Độ dài ghi chú: {len(delivery_note_clean)}"
        )

        print(
            f"Số lượng từ: {len(delivery_note_clean.split())}"
        )

        print(
            "\nGhi chú chữ thường:"
        )
        print(
            delivery_note_clean.lower()
        )

        print(
            "\nGhi chú chữ hoa:"
        )
        print(
            delivery_note_clean.upper()
        )
    elif choice == 2:

        order_code = input(
            "Nhập mã đơn hàng: "
        )

        if order_code.strip() == "":
            print(
                "Mã đơn hàng không được bỏ trống"
            )
            continue

        normalized_code = (
            order_code.strip()
            .upper()
        )

        normalized_code = "-".join(
            normalized_code.split()
        )

        if not normalized_code.startswith("GRAB-"):
            normalized_code = (
                "GRAB-" + normalized_code
            )

        print("\nMã đơn hàng ban đầu:")
        print(order_code)

        print("\nMã đơn hàng chuẩn hóa:")
        print(normalized_code)
    elif choice == 3:

        sender_valid, sender_msg = (
            validate_phone(sender_phone)
        )

        receiver_valid, receiver_msg = (
            validate_phone(receiver_phone)
        )

        if not sender_valid:
            print(
                f"SĐT người gửi: {sender_msg}"
            )
            continue

        if not receiver_valid:
            print(
                f"SĐT người nhận: {receiver_msg}"
            )
            continue

        print(
            f"SĐT người gửi: {mask_phone(sender_phone)}"
        )

        print(
            f"SĐT người nhận: {mask_phone(receiver_phone)}"
        )
    elif choice == 4:
        if delivery_note.strip() == "":
            print(
                "Chưa có ghi chú giao hàng để tìm kiếm"
            )
            continue

        keyword_old = input(
            "Nhập từ khóa cần tìm: "
        )

        keyword_new = input(
            "Nhập từ khóa thay thế: "
        )

        count_keyword = (
            delivery_note.count(
                keyword_old
            )
        )

        if count_keyword > 0:

            new_note = (
                delivery_note.replace(
                    keyword_old,
                    keyword_new
                )
            )

            print(
                f"Số lần xuất hiện của từ khóa: {count_keyword}"
            )

            print(
                "\nGhi chú giao hàng sau khi thay thế:"
            )

            print(new_note)

            delivery_note = new_note

        else:
            print(
                "Không tìm thấy từ khóa trong ghi chú giao hàng"
            )
    elif choice == 5:

        print("Thoát chương trình")
        break