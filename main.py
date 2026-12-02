"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    print()
    print("1. toàn bộ kèm tổng giá trị")
    print("2. k voucher phát gần nhất")
    try:
        choose = int(input("Chọn cách xem: "))
    except ValueError:
        print("Lựa chọn không hợp lệ.")
        return 
    match choose:
        case 1:
            if not vouchers:
                print("Lô voucher đang trống.")
                return
            for index, v in enumerate(vouchers, start=1):
                print(f"{index}. {v[0]} | {v[1]}k")
            print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
            return 
        case 2:
            try:
                k = int(input("Số voucher: "))
            except ValueError:
                print("Lỗi: Số voucher phải là số nguyên dương")
                return
            if k <= 0:
                print("Lỗi: Số voucher phải là số nguyên dương")
                return 
            for v in reversed(vouchers[-k:]):
                print(f"{v[0]} | {v[1]}k")
            return

        case _:
            print("Lựa chọn không hợp lệ.")
            return
        
    # raise NotImplementedError


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print()
    print("1. Giải pháp 1")
    print("2. Giải pháp 2")
    try:
        choose = int(input("Chọn giải pháp: "))
    except ValueError:
        print("Lựa chọn không hợp lệ.")
        return 
    match choose:
        case 1:
            result = find_duplicates_v1(vouchers)
            if not result:
                print("Không có mã trùng.")
                return 
            parts = [f"{v} ({dup} lần)" for v, dup in result]
            print(f"Mã trùng: "+ ", ".join(parts))
            return 
        case 2:
            result = find_duplicates_v2(vouchers)
            if not result:
                print("Không có mã trùng.")
                return 
            parts = [f"{v} ({dup} lần)" for v, dup in result]
            print(f"Mã trùng: "+ ", ".join(parts))
            return

        case _:
            print("Lựa chọn không hợp lệ.")
            return
    # raise NotImplementedError


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    # raise NotImplementedError
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, m1, m2 in rows:
        print(f"{n} | {m1:.2f} | {m2:.2f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    while True:
        show_menu()
        try:
            choose = int(input("Chọn chức năng (1-5): "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        match choose:
            case 1:
                view_menu(vouchers)
            case 2:
                code_txt = input("Mã voucher: ")
                value_txt = input("Giá trị (nghìn đồng): ")
                try: 
                    result = issue(vouchers, code_txt, value_txt)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    print(f"Đã phát {result[0]} trị giá {result[1]}k. Lô có {len(vouchers)} voucher.")
            case 3:
                duplicate_menu(vouchers)
            case 4:
                benchmark_menu()
            case 5:
                print("Đã khóa lô voucher. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
    # raise NotImplementedError


if __name__ == "__main__":
    vouchers = make_vouchers()
    main()
