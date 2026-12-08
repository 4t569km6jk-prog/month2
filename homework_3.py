TRIP_COST = 20

class TransportCard:
    def __init__(self, owner):
        self.__owner = owner
        self.__balance = 0

    def get_owner(self):
        return self.__owner

    def get_balance(self):
        return self.__balance

    def add_money(self, amount):
        if amount <= 0:
            raise ValueError("Amount cannot be negative. Must be greater than zero.")
        self.__balance += amount


    def pay_for_trip(self):
        if self.__balance < TRIP_COST:
            raise ValueError("Not enough money!")
        self.__balance -= TRIP_COST



owner1 = TransportCard("Kim")
owner2 = TransportCard("Uriel")

owner1.add_money(100)

print(owner1.get_owner())
print(owner1.get_balance())

owner1.pay_for_trip()
print(owner1.get_balance())

try:
    owner2.pay_for_trip()
except ValueError as error:
    print(error)

try:
    owner1.add_money(-50)
except ValueError as error:
    print(error)
