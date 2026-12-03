TRIP_COST = 20

class TransportCard:
    def __init__(self, owner):
        self._owner = owner
        self._balance = 0

    def get_owner(self):
        return self._owner

    def get_balance(self):
        return self._balance

    def add_money(self, amount):
        if amount <= 0:
            raise ValueError('Amount cannot be negative. Must be greater than zero.')
        self._balance += amount


    def pay_for_trip(self):
        if self._balance < TRIP_COST:
            raise ValueError('Not enough money!')
        self._balance -= TRIP_COST



owner1 = TransportCard('Kim')
owner2 = TransportCard('Uriel')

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
