# Множественное наследование

class Flying:
    def fly(self):
        print('Can fly')

class Swimming:
    def swim(self):
        print('Can swim')

class Duck(Flying, Swimming):
    pass

donald = Duck()
donald.fly()
donald.swim()


# миксин - класс который объекты не создает
class InfoMixin:
    def show_info(self):
        print(self.get_info())


class ObjectWithName:
    def __init__(self, name):
        self.name = name


class Product(InfoMixin, ObjectWithName):
    def get_info(self):
        return f"Product:{self.name}"


class Room(InfoMixin, ObjectWithName):
    def get_info(self):
        return f"Помещение:{self.name}"


Product("куртка").show_info()
Room("auditory 4/3").show_info()