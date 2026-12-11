# ООП - Объектно ориентированное программирование
# Функции внутри класса называются методами

#  Pass - пропустить


class MyCar:
    # методы:
    # initialize (__init__) - конструктор, инициализатор
    def __init__(self, marka, color):
        # свойства объекта
        self.marka = marka
        self.color = color

    def drive_to(self, destination):
        print(f'Машина марки {self.marka} едет в сторону {destination}')

    def change_color(self, new_color):
        self.color = new_color

if __name__ == '__main__':
    car1 = MyCar('Audi', 'red')
    car2 = MyCar('BMW', 'black')
    print(car1, car2)
    print(f'Car 1: {car1.color}, {car1.marka}')
    print(f'Car 2: {car2.color}, {car2.marka}')

    car2.drive_to('Токмок')
    car1.change_color('blue')  #dont understand
    car2.horse_power = 100
    print(f'Car 1: {car1.color}, {car1.marka}')
    print(f'Car 2: {car2.horse_power}, {car2.marka}')




    # создать класс для персонажа и 1-2 объекта на его основе
    class Character:
        def __init__(self, name, age, power, energy):
            self.name = name
            self.age = age
            self.power = power
            self.energy = energy

        def fight(self, enemy):
            print(f'Character {self.name} fight with {enemy}')

        def change_energy(self, new_energy):
            self.energy = new_energy

    Anny = Character("Anny", 24, 'muscle', 100)
    Freddy = Character("Freddy", 24, 'fire', 110)
    print(f'First Character: n:{Anny.name}, a:{Anny.age}, p:{Anny.power}, e:{Anny.energy}')
    print(f'Second Character: n:{Freddy.name}, a:{Freddy.age}, p:{Freddy.power}, e:{Freddy.energy}')

    Anny.fight('Lewis')
    Anny.change_energy(70)
    print(f'Anny after fight: p:{Anny.power}, e:{Anny.energy}')
