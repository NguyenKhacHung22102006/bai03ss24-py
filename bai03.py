import re

class MemberCard:
    point_value_vnd = 1000  # Class Attribute

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.fullmatch(r"RC\d{2}", card_id))

    @classmethod
    def update_point_value(cls, new_value):
        if isinstance(new_value, int) and new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    def earn_points(self, bill_amount):
        if bill_amount <= 0:
            print("Hóa đơn không hợp lệ!")
            return

        earned = bill_amount // 10000
        self.__points += earned

        print(f"Khách hàng: {self.name}")
        print(f"Hóa đơn: {bill_amount:,} VNĐ")
        print(f"Số điểm được tích: {earned}")
        print(f"Tổng điểm hiện tại: {self.__points}")

        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            print("Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")

        print(f"Hạng thẻ hiện tại: {self.__tier}")

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            print("Số điểm không hợp lệ!")
            return

        if points_to_use > self.__points:
            print("Không thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print("Điểm cũ được giữ nguyên:")
            print(f"Số điểm sau giao dịch: {self.__points}")
            return

        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd

        print(f"Đã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")


cards_database = []

def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None


while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm")
    print("6. Thoát")

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        if not cards_database:
            print("Danh sách trống!")
        else:
            for i, card in enumerate(cards_database, 1):
                print(f"{i}. Mã: {card.card_id} | Tên: {card.name} | Điểm: {card.points} | Hạng: {card.tier}")

    elif choice == "2":
        print("\n--- ĐĂNG KÝ THẺ MỚI ---")
        card_id = input("Nhập mã thẻ: ")

        if not MemberCard.is_valid_card_id(card_id):
            print("Mã thẻ không hợp lệ! (Phải dạng RCxx)")
            continue

        if find_card(card_id):
            print("Mã thẻ đã tồn tại!")
            continue

        name = input("Nhập tên khách hàng: ")
        card = MemberCard(card_id, name)
        cards_database.append(card)

        print("\nĐăng ký thành công!")
        print(f"Mã thẻ: {card.card_id}")
        print(f"Tên khách hàng: {card.name}")
        print(f"Điểm ban đầu: {card.points}")
        print(f"Hạng thẻ: {card.tier}")

    elif choice == "3":
        print("\n--- KHÁCH MUA HÀNG ---")
        card_id = input("Nhập mã thẻ: ")
        card = find_card(card_id)

        if not card:
            print("Không tìm thấy thẻ!")
            continue

        try:
            amount = int(input("Nhập tổng tiền: "))
        except:
            print("Dữ liệu không hợp lệ!")
            continue

        card.earn_points(amount)

    elif choice == "4":
        print("\n--- ĐỔI ĐIỂM ---")
        card_id = input("Nhập mã thẻ: ")
        card = find_card(card_id)

        if not card:
            print("Không tìm thấy thẻ!")
            continue

        try:
            pts = int(input("Nhập điểm muốn dùng: "))
        except:
            print("Dữ liệu không hợp lệ!")
            continue

        card.redeem_points(pts)

    elif choice == "5":
        print("\n--- CẬP NHẬT TỶ GIÁ ---")
        print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")

        try:
            new_val = int(input("Nhập tỷ giá mới: "))
        except:
            print("Dữ liệu không hợp lệ!")
            continue

        if MemberCard.update_point_value(new_val):
            print("Cập nhật thành công!")
            print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
        else:
            print("Giá trị không hợp lệ!")

    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ!")