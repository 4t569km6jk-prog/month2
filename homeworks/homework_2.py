class Person:
    def __init__(self, name, birth_date, occupation):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation

    def introduce(self):
        print(f"{self.name} is a {self.occupation}.")


class Classmate(Person):
    def __init__(self, name, birth_date, occupation, group_name):
        super().__init__(name, birth_date, occupation)
        self.group_name = group_name

    def introduce(self):
        print(f"Привет, меня зовут {self.name}, я одноклассник Пён Хва и я {self.occupation}")
        print(f"Учился в группе {self.group_name}.")


class Friend(Person):
    def __init__(self, name, birth_date, occupation, hobby):
        super().__init__(name, birth_date,  occupation)
        self.hobby = hobby

    def introduce(self):
        print(f"Привет, меня зовут {self.name}, я друг Пён Хва.")
        print(f"Я {self.occupation}. А моё хобби {self.hobby}.")

friend1 = Friend("И Чхоль", "15.08.90.", "Секретарь", "бокс")
friend1.introduce()

friend2 = Friend("Хва Сон", "07.09.87.", "Депутат", "проводит время с детьми")
friend2.introduce()

classmate1 = Classmate("Кемпбелл Чо", "31.12.99.", "IT-менеджер", "М-1-18")
classmate1.introduce()

classmate2 = Classmate("Джонатан", "13.05.99.", "Менеджер продаж", "М-1-18")
classmate2.introduce()



