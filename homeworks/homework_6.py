class Streamer:
    def live(self):
        return "Запускаю стрим! Подписывайтесь, ставьте лайки!"

    def earn(self):
        return "Заработал 500 донатов за 2 часа"


class TikToker:
    def live(self):
        return "Снимаю трендовый тик-ток под песню месяца!"

    def viral(self):
        return "Набрал 3 миллиона просмотров за сутки!"


class Mutant:
    def live(self):
        return "Я... я свечусь в темноте... это мой вайб..."

    def superpower(self):
        return "Летаю и стреляю лазерами из глаз"


class GlowStreamer(Streamer, Mutant):
    # У персонажа главная особенность стрим, поэтому Streamer стоит первым.
    # Метод live() будет взят из Streamer согласно порядку их расположения (MRO).
    # Если поставить Mutant первым, live() будет взят из Mutant. И вместо приглашения
    # стример расскажет о своих способностях.

    def ultimate_content(self):
        return f"Стример {self.earn()}. Его фраза '{self.superpower()}' завирусилась"


class ViralCyborg(TikToker, Mutant):
    # Популярный киборг(?), потому что снимает тик токи, поэтому TikToker стоит первым.
    # Метод live() будет взят из TikToker согласно порядку их расположения (MRO).
    # Если поставить Mutant первым, live() будет взят из Mutant и вместо приветствия
    # тик токер расскажет о своих способностях.

    def ultimate_content(self):
        return f"Киборг {self.viral()}, фраза '{self.superpower()}' звучала из его уст круче"

# class ViralCyborg(Mutant, TikToker):
#     pass
    # Теперь "Популярный киборг" во-первых мутант и
    # вместо тик-ток тренда расскажет о своем свечении.

class DonateMage(Streamer, TikToker):
    # Маг доната(?) стримит (наверное под таким ником?). Популярный стример и посему и тики токи снимает (чисто мое мнение)
    # Метод live() будет взят из Streamer согласно порядку их расположения (MRO).
    # Если поставить TikToker первым, live() будет взят из него и маг скажет свою
    # фразу с тик тока, вместо приглашения в стрим.


    def ultimate_content(self):
        return f"Маг донатов тоже {self.earn()}, он {self.viral()}"


glow = GlowStreamer()
viral = ViralCyborg()
donate = DonateMage()

print(GlowStreamer.mro())
print(glow.live())
print(glow.ultimate_content())

print(ViralCyborg.mro())
print(viral.live())
print(viral.ultimate_content())

print(DonateMage.mro())
print(donate.live())
print(donate.ultimate_content())
