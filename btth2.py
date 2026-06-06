import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def show_labels(products):
    print("--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {id:<10} | Tên: {name:<20} | Giá: {price} VND | Rating: {rating}*"

    for p in products:
        parts = p.split("-")

        if len(parts) < 4:
            print(f"Bỏ qua sản phẩm [{parts[0]}] do sai cấu trúc dữ liệu")
            continue

        id, name, price_raw, rating = parts

        if not price_raw.isdigit():
            print(f"Bỏ qua sản phẩm [{id}] do giá tiền không hợp lệ")
            continue

        price = int(price_raw)
        price_fmt = f"{price:,}"

        data = {
            "id": id,
            "name": name,
            "price": price_fmt,
            "rating": rating
        }

        print(template.format_map(data))

def sort_products(products):
    def sort_key(item):
        parts = item.split("-")

        if len(parts) < 4:
            return (0, float("inf"))

        id, name, price_raw, rating_raw = parts

        try:
            rating = float(rating_raw)
            price = int(price_raw)
        except ValueError:
            return (0, float("inf"))

        return (-rating, price)

    products.sort(key=sort_key)

    print("--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i, p in enumerate(products, 1):
        print(f"{i}. {p}")

def calc_total_value(products):
    prices = []

    for p in products:
        parts = p.split("-")

        if len(parts) < 4:
            continue

        price_raw = parts[2]

        if not price_raw.isdigit():
            print(f"Bỏ qua giá trị không hợp lệ: {price_raw}")
            continue

        prices.append(int(price_raw))

    total = functools.reduce(lambda a, b: a + b, prices, 0)
    print("--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")


def main():
    while True:
        print("""
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
        """)

        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                show_labels(product_list)

            case "2":
                sort_products(product_list)

            case "3":
                calc_total_value(product_list)

            case "4":
                print("Hệ thống đã đóng. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập 1-4.")

main()