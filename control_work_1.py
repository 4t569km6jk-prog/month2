class Animal:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age

    def make_sound(self):
        # print(f"{self.__name} making sound: {sound}")
        pass

class Dog(Animal):
    def make_sound(self):
        print(f"{self.get_name()} make sound: Woof!")

class Cat(Animal):
    def make_sound(self):
        print(f"{self.get_name()} make sound: Meow!")

dog = Dog("Macarena", 4)
cat = Cat("L'amour", 3)
print(dog.get_name())
print(cat.get_name())

dog.make_sound()
cat.make_sound()

dog.set_age(14)
print(dog.get_age())
cat.set_age(16)
print(cat.get_age())
