class Animal:
    def move(self):
        print("животное двигается")


class Swimming(Animal):
    def move(self):
        print("умею плавать")
        super().move() #? dont undr

class Flying(Animal):
    def move(self):
        print("умею летать")
        super().move()  # ? dont undr

class Duck(Swimming, Flying):
    def move(self):
        print("утка умеет летать и плавать")
        super().move() #? dont undr

donald = Duck()
donald.move()
# MRO - method resolution order - порядок поиска метода
print(Duck.__mro__)
print(Duck.mro)
fish = Swimming()
fish.move()
print(Swimming.mro())
