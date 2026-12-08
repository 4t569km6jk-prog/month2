from abc import ABC, abstractmethod
#Абстракция

# абстрактный класс
class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

# конкретные классы
class TelegramNotification(Notification):
    def test(self):
        pass

    # реализация абсю метода
    def send(self, message):
        print(f'Уведомление через TG: {message}')

class EmailNotification(Notification):
    def send(self, message):
        print(f'Уведомление через e-mail: {message}')

# noti1 = Notification()
# noti1.send('Осторожно')
try:
    tg_noti1 = TelegramNotification()
    email_noti1 = EmailNotification()
    tg_noti1.send('Hello')
    for nt in (tg_noti1, email_noti1):
        nt.send('Hello')
except Exception as e:
