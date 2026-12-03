# Инкапсуляция - сокрытие

class BankAccount:
    def __init__(self, name,  balance, secret_code):
        self._name = name
        self.__balance = balance
        self.__secret_code = None
        self.set_secret_code(secret_code)

    #геттер для баланса
    def get_balance(self):
        return self.__balance

    #геттер для кода
    def get_secret_code(self):
        return self.__secret_code

    # сеттер
    def set_secret_code(self, new_secret_code):
        if len(new_secret_code) < 6:
            # print('Слишком короткий пароль')
            raise ValueError('Новый секретный пароль слишком короткий. Минимум 6 символов')
        self.__secret_code = new_secret_code


    # @property
    # def secret_code(self):
    #     return self.__secret_code
    #
    # @secret_code.setter
    # def balance(self, new_secret_code):
    #     if len(new_secret_code) < 6:
    #         # print('Слишком короткий пароль')
    #         raise ValueError('Новый секретный пароль слишком короткий. Минимум 6 символов')
    #     self.__secret_code = new_secret_code


moni_account = BankAccount('Moni', 1_0000, '1234567')
# print(moni_account._name)
# moni_account.__balance = -1-000
# name mangling - искажение имени
# защищенные атрибуты нельзя использовать вне класса, это ошибка
print(moni_account.get_balance())
moni_account._name = 'Adi'
print(moni_account.__dict__)
print(moni_account.get_balance())
print(moni_account.get_secret_code())
print(moni_account.set_secret_code('wahвавta'))
print(moni_account.get_secret_code())
print(moni_account.get_secret_code)
moni_account.set_secret_code = 'asaadsii'
print(moni_account.get_secret_code())  #I dont even understand nothing there