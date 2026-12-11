#

class Visitor:
    # атрибуты класса
    organisation_name = "Geeks"
    counter = 0

    def __init__(self, name):
        if not Visitor.validate_name(name):
            raise ValueError("Invalid name")
        self.name = name
        Visitor.counter += 1

    def introduce(self ):
        # print(self)
        print(f"Hi, my name is {self.name}, and I visit a {Visitor.organisation_name}.")

    @classmethod
    def get_counter(cls, smth):
        # print(cls)
        return cls.counter
#     cls - class, ссылка на сам класс. Вместо cls можно Visitor, но по случаю или чё...

    # альтернативный конструктор
    @classmethod
    def from_text(cls, text):
        Visitor(text.strip())

    @staticmethod # можно использовать вне класса
    def validate_name(name):
        if name.strip():
            return True # строка name прошла проверку
        return False # строка name не прошла проверку


print(Visitor.counter) # 0: объектов ещё нет
igor = Visitor("Igor")
almaz = Visitor.from_text("  Almaz  ")
print(Visitor.counter)
almaz.introduce()
print(almaz.name == almaz.name.strip())
print(Visitor.get_counter)

# dude = Visitor("Dude")
# natasha = Visitor.from_text("  Natasha    ")
# print(Visitor.counter)
# natasha.introduce()
# print(natasha.name == natasha.name.strip())
# print(Visitor.get_counter("hi"))
