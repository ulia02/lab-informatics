import os
import datetime
from PIL import Image, ImageFilter 

os.chdir(os.path.dirname(os.path.abspath(__file__))) 

file = input("Введите название файла (image1.jpg или image2.png): ")

in_0 = f"Lab2_Media/data/input/{file}"
out_0 = ""
log_0 = "Lab2_Media/logs/history.txt"
out_name = "Не сохранено"
filter_name = "Не выбран"
status = ""

try:
    if file == "image2.png":
        raise PermissionError

    img = Image.open(in_0)
    while True:

        choice = input("Какую коррекцию вы хотите применить? (1 - Фильтр Гаусса, 2 - Гамма-коррекция, 3 - обе коррекции):  ")
        if choice in ["1", "2", "3"]:
            break
        print("Ошибка! Выберите '1', '2' или '3' ")

    if choice == "1":
        img = img.filter(ImageFilter.GaussianBlur(radius=3))
        filter_name = "Фильтр Гаусса"
    elif choice == "2":
        img = img.point(lambda x: ((x / 255.0) ** (1/1.5)) * 255.0)
        filter_name = "Гамма-коррекция"
    elif choice == "3":
        img = img.filter(ImageFilter.GaussianBlur(radius = 2))
        img = img.point(lambda x: ((x / 255.0) ** (1/1.5)) * 255.0)
        filter_name = "Фильтр Гаусса + Гамма-коррекция"
    

    now = datetime.datetime.now()
    time = now.strftime("%Y%m%d_%H%M%S")

    out_name = f"result_{time}.jpg"
    out_0 = f"Lab2_Media/data/output/{out_name}"

    img.convert('RGB').save(out_0)

    print(f"Успешно обработано! Файл сохранен как: {out_name}")
    status = "Успешно"

except PermissionError:
    print(f"Ошибка: нет прав на чтение файла {file}. К сожалению файл не получится изменить( ")
    status = "Ошибка доступа"

except FileNotFoundError:
    print("Файл не найден")
    status = "Ошибка: файл не найден"

except Exception as e:
    print("Произошла непредвиденная ошибка: ", e)
    status = "Ошибка"

now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open(log_0, 'a', encoding='UTF-8') as log_file:
    log_file.write(f"[{now_str}] Исходный файл: {file} | Фильтр: {filter_name} | Результат: {out_name} | Статус: {status}\n")
    

print("Запись в журнал добавлена")