class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount

        self.total_revenue = 0
        self.revenue_type = ""

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount

        if revenue < 0:
            revenue = 0

        self.total_revenue = revenue

    def classify_revenue(self):
        revenue = self.total_revenue

        if revenue < 5000000:
            self.revenue_type = "Thap"
        elif revenue < 20000000:
            self.revenue_type = "Trung binh"
        elif revenue < 50000000:
            self.revenue_type = "Kha"
        else:
            self.revenue_type = "Cao"


class ProductManager:
    def __init__(self):
        self.products = []

    def find_product(self, product_id):
        for product in self.products:
            if product.id == product_id:
                return product
        return None

    def add_product(self):
        product_id = input("Nhap ma san pham: ").strip()

        if product_id == "":
            print("Ma san pham khong duoc rong!")
            return

        if self.find_product(product_id):
            print("Ma san pham da ton tai!")
            return

        name = input("Nhap ten san pham: ").strip()

        if name == "":
            print("Ten san pham khong duoc rong!")
            return

        price = input_float("Nhap gia ban: ", 0)
        quantity = input_int("Nhap so luong da ban: ", 0, 10000)
        discount = input_float("Nhap giam gia: ", 0)

        product = Product(
            product_id,
            name,
            price,
            quantity,
            discount
        )

        self.products.append(product)

        print("Them san pham thanh cong.")

    def show_all(self):
        if len(self.products) == 0:
            print("Danh sach san pham dang rong!")
            return

        print("-" * 120)
        print(
            f"{'Ma SP':<10}"
            f"{'Ten SP':<25}"
            f"{'Gia':<15}"
            f"{'SL Ban':<10}"
            f"{'Giam Gia':<15}"
            f"{'Doanh Thu':<15}"
            f"{'Loai':<15}"
        )
        print("-" * 120)

        for product in self.products:
            print(
                f"{product.id:<10}"
                f"{product.name:<25}"
                f"{product.price:<15,.0f}"
                f"{product.quantity_sold:<10}"
                f"{product.discount:<15,.0f}"
                f"{product.total_revenue:<15,.0f}"
                f"{product.revenue_type:<15}"
            )

    def update_product(self):
        product_id = input(
            "Nhap ma san pham can cap nhat: "
        ).strip()

        product = self.find_product(product_id)

        if product is None:
            print("Khong tim thay san pham can cap nhat!")
            return

        product.price = input_float(
            "Nhap gia moi: ",
            0
        )

        product.quantity_sold = input_int(
            "Nhap so luong moi: ",
            0,
            10000
        )

        product.discount = input_float(
            "Nhap giam gia moi: ",
            0
        )

        product.calculate_revenue()
        product.classify_revenue()

        print("Cap nhat san pham thanh cong!")

    def delete_product(self):
        product_id = input(
            "Nhap ma san pham can xoa: "
        ).strip()

        product = self.find_product(product_id)

        if product is None:
            print("Khong tim thay san pham can xoa!")
            return

        choice = input(
            "Ban co chac muon xoa san pham nay khong? (Y/N): "
        )

        if choice in ["Y", "y"]:
            self.products.remove(product)
            print("Xoa san pham thanh cong!")

        elif choice in ["N", "n"]:
            print("Da huy thao tac xoa!")

        else:
            print("Lua chon khong hop le!")

    def search_product(self):
        keyword = input(
            "Nhap tu khoa tim kiem: "
        ).strip().lower()

        found = False

        print("-" * 120)

        for product in self.products:
            if keyword in product.name.lower():
                found = True

                print(
                    f"{product.id:<10}"
                    f"{product.name:<25}"
                    f"{product.price:<15,.0f}"
                    f"{product.quantity_sold:<10}"
                    f"{product.discount:<15,.0f}"
                    f"{product.total_revenue:<15,.0f}"
                    f"{product.revenue_type:<15}"
                )

        if not found:
            print("Khong tim thay san pham phu hop!")

    def statistics(self):
        if len(self.products) == 0:
            print("Chua co du lieu de thong ke!")
            return

        low = 0
        medium = 0
        good = 0
        high = 0

        for product in self.products:
            if product.revenue_type == "Thap":
                low += 1

            elif product.revenue_type == "Trung binh":
                medium += 1

            elif product.revenue_type == "Kha":
                good += 1

            elif product.revenue_type == "Cao":
                high += 1

        print("-" * 40)
        print(f"{'Loai doanh thu':<20}{'So luong':<10}")
        print("-" * 40)
        print(f"{'Thap':<20}{low}")
        print(f"{'Trung binh':<20}{medium}")
        print(f"{'Kha':<20}{good}")
        print(f"{'Cao':<20}{high}")


def input_float(message, min_value):
    while True:
        try:
            value = float(input(message))

            if value < min_value:
                print("Gia tri khong hop le!")
                continue

            return value

        except ValueError:
            print("Vui long nhap so hop le!")


def input_int(message, min_value, max_value):
    while True:
        try:
            value = int(input(message))

            if value < min_value or value > max_value:
                print(
                    f"Gia tri phai tu {min_value} den {max_value}!"
                )
                continue

            return value

        except ValueError:
            print("Vui long nhap so nguyen hop le!")


def show_menu():
    print("\n================ MENU ================")
    print("1. Hien thi danh sach san pham")
    print("2. Them san pham moi")
    print("3. Cap nhat san pham")
    print("4. Xoa san pham")
    print("5. Tim kiem san pham")
    print("6. Thong ke doanh thu")
    print("7. Thoat")
    print("======================================")


def main():
    manager = ProductManager()

    while True:
        show_menu()

        choice = input(
            "Nhap lua chon cua ban: "
        ).strip()

        if choice == "1":
            manager.show_all()

        elif choice == "2":
            manager.add_product()

        elif choice == "3":
            manager.update_product()

        elif choice == "4":
            manager.delete_product()

        elif choice == "5":
            manager.search_product()

        elif choice == "6":
            manager.statistics()

        elif choice == "7":
            print(
                "Cam on ban da su dung he thong quan ly san pham!"
            )
            break

        else:
            print("Lua chon khong hop le!")


main()