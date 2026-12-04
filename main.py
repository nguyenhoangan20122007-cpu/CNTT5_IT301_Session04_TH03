from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()
    if choice == "1":
        code = normalize(input("Mã vận đơn: "))
        if is_valid(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")
    elif choice == "2":
        body = input("9 chữ số đầu: ").strip()
        digit = check_digit(body)
        print(f"Mã đầy đủ: JT{body}{digit}")
    else:
        print("Lựa chọn không hợp lệ.")


def receive_menu(parcels):
    code_text = input("Mã vận đơn: ")
    name = input("Người nhận: ")
    code, recipient = receive(parcels, code_text, name)
    print(f"Đã nhận {code} cho {recipient}. Có {len(parcels)} đơn.")


def batch_menu():
    text = input("Nhập các mã, cách nhau bởi dấu phẩy: ").strip()
    codes = text.split(",") if text else []
    invalid = invalid_codes(codes)
    print(f"Hợp lệ {len(codes) - len(invalid)}/{len(codes)} mã.")
    if invalid:
        print(f"Mã sai: {', '.join(invalid)}")


def print_parcels(parcels, start, stop):
    if start == stop:
        return
    middle = (start + stop) // 2
    print_parcels(parcels, start, middle)
    code, name = parcels[middle]
    print(f"{middle + 1}. {code} | {name}")
    print_parcels(parcels, middle + 1, stop)


def main():
    parcels = make_parcels()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                check_menu()
            elif choice == "2":
                receive_menu(parcels)
            elif choice == "3":
                batch_menu()
            elif choice == "4":
                print_parcels(parcels, 0, len(parcels))
            elif choice == "5":
                print("Đã đóng ca nhận hàng. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
