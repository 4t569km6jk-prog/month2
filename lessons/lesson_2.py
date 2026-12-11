from lessons.lesson_1 import MyCar
# Наследование

# Родительский класс, суперкласс, предок
# class Car:
#     def __init__(self, marka, color):
#         # свойства объекта
#         self.marka = marka
#         self.color = color
#
#     def drive_to(self, destination):
#         print(f'Машина марки {self.marka} едет в сторону {destination}')
#
#     def change_color(self, new_color):
#         self.color = new_color

# Дочерние классы, потомки, подклассы
class ElectroCar(MyCar):
    def __init__(self, marka, color, battery=0):
        super().__init__(marka, color)
        self.battery = battery

#переопределение
    def drive_to(self, destination):
        if self.battery > 10:
            # super().drive_to(destination)
            self.battery -= 10
            print(f'Электро-машина марки {self.marka} едет в сторону {destination}')
        else:
            print(f'Мало заряда, не могу поехать в {destination}')

# новый метод
    def charge_battery(self):
        print('Идёт заряд...')
        self.battery = 100

class SportCar(MyCar):
    pass
if __name__ == '__main__':
    tesla = ElectroCar('Tesla', 'blue')
    print(tesla.marka, tesla.color, tesla.battery)
    tesla.drive_to('Bishkek')