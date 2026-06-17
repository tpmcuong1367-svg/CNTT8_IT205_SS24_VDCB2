class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if amount > 0:
            self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

card1 = MemberCard("Le Van C", 100)

card1.points = -50  
print(f"Điểm sau khi gán sai: {card1.points}")

card1.points = 150
print(f"Điểm sau khi gán đúng: {card1.points}")

check = MemberCard.is_eligible_for_voucher(250000)
print(f"Hóa đơn 250k có được tặng Voucher không? {check}")