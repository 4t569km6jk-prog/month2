from abc import ABC, abstractmethod

class File(ABC):
    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def get_file_info(self):
        pass


class TextFile(File):
    def open(self):
        print("Файл с текстом:")
        print("[Есть три способа выжить в разрушенном мире.]")
        print("[Эта история предназначена лишь для одного читателя.]")
        print("Что, если однажды история, которую ты читал годами, перестанет быть вымыслом?")

    def get_file_info(self):
        print("Инфо о тексте:")
        print("Веб-новелла: Всеведущий читатель (전지적 독자 시점)")
        print("Жанры: фэнтези, приключения, экшен, драма, психологическая фантастика, постапокалипсис.")
        print("Автор: Sing Shong (싱숑).")


class ImageFile(File):
    def open(self):
        print("Файл с изображением:")
        print(" (\\_/) ")
        print(" ( •.•)")
        print(" / >🥕")

    def get_file_info(self):
        print("Инфо:")
        print("Зайчик с морковкой")


class AudioFile(File):
    def open(self):
        print("Аудиофайл ▶  ▂▅▇▆▅▃▂▅▇▇▅▃▂▅▆▇▆▅▃▂  ")

    def get_file_info(self):
        print("Инфо:")
        print("МЧС ПРЕДУПРЕЖДАЕТ!")
        print("В связи с прошедшими и ожидаемыми осадками с 4 по 6 декабря 2026 года в"
              " горных районах Кыргызстана ожидаются сход снежных лавин и снежные заносы"
              " на следующих участках автодорог:Автодорога Бишкек – Ош: на 121–138 км, перевал Тоо-Ашуу,"
              " и на 198–250 км, перевал Ала-Бел и ущелье Чычкан")


class VideoFile(File):
    def open(self):
        print("Видеофайл:")
        print(" *Video in the file* ")

    def get_file_info(self):
        print("Инфо:")
        print(" *Info about the video* ")


class ArchiveFile(File):
    def open(self):
        print(" *Архивированный файл* ")


files = [
    TextFile(),
    ImageFile(),
    AudioFile(),
    VideoFile(),
    # ArchiveFile(), - ошибка потому что здесь реализован только один из обязательных методов
]

for file in files:
    file.open()
    file.get_file_info()


