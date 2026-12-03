class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        if self.higher_education:
            print(f"My name is {self.name}, I was born in {self.birth_date} 'n I'm a {self.occupation}. I have a higher education")
        else:
            print(f"My name is {self.name}, I was born in {self.birth_date} 'n I'm a {self.occupation}. I don't have a higher education")


isaak_van_omert = Person('Isaak', '1475-01-30', 'Knight', True)
sovieshu_trovi_viktor = Person('Sovieshu', '1860-05-23', 'Emperor', False)
lucrezia_di_borgia = Person('Lucrezia', '1480-04-18', 'Duchess', True)

isaak_van_omert.introduce()
sovieshu_trovi_viktor.introduce()
lucrezia_di_borgia.introduce()