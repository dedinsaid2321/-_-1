# задание 1
# def tets(answer, correct):
#     if answer == correct:
#         print("Правильно")
#         return 1
#     else:
#         print("Неправильно >:(")
#         return 0

# print("Тест по математике")

# score = 0

# print("1.Сколько будет 2+2? 1)1 2)4 3)8")
# correct = "2"
# answer = input("Ваш ответ: ")
# score += tets(answer, correct)

# print("2.Решите уравнение: 3,8x – 0,4 = 3x + 1,68. 1)1,2 2)6,2 3)2,6")
# correct = "3"
# answer = input("Ваш ответ: ")
# score += tets(answer, correct)

# print("3.В книге 210 страниц. Коля прочитал 0,4 этой книги. Сколько страниц прочитал Коля? 1)84 2)105 3)75")
# correct = "1"
# answer = input("Ваш ответ: ")
# score += tets(answer, correct)

# print("4.Пешеход двигался со скоростью 4 км в час 3 часа. За сколько часов преодолеет это же расстояние лыжник, если будет двигаться со скоростью 10 км в час? 1)1,2 2)1 3)0,8")
# correct = "1"
# answer = input("Ваш ответ: ")
# score += tets(answer, correct)

# print("5.Костя засаживал 25 грядок морковью. Он засадил 13 грядок. Какую часть работы выполнил Костя? 1)0,36 2)0,12 3)0,52")
# correct = "3"
# answer = input("Ваш ответ: ")
# score += tets(answer, correct)

# print("6.Найдите значение выражения: 7 – 9,18. 1)3,18 2)-2,18 3)2,18")
# correct = "2"
# answer = input("Ваш ответ: ")
# score += tets(answer, correct)

# print("7.Выполните деление: 0,024 : (-0,3). 1)0,8 2)0 3)-0,08")
# correct = "3"
# answer = input("Ваш ответ: ")
# score += tets(answer, correct)

# print("8.Найдите значение выражения: 2 – 0,6 : 0,03. 1)-18 2)0,18 3)8,6")
# correct = "1"
# answer = input("Ваш ответ: ")
# score += tets(answer, correct)

# print("9.Решите уравнение: 1,2x – 2,2 = 0,4x – 0,12. 1)2,6 2)3,12 3)4,8")
# correct = "1"
# answer = input("Ваш ответ: ")
# score += tets(answer, correct)

# print("10.Площадь прямоугольника равна 15 см². Одна его сторона равна 4,5 см. Чему равна длина другой стороны? 1)1см 2)3,33см 3)4см")
# correct = "2"
# answer = input("Ваш ответ: ")
# score += tets(answer, correct)

# print(f"Результат: {score} правильных ответов из 10")

# задание 2

# import math
# def cvadratur():
#     D = b**2 - 4*a*c

#     if D>0:
#         x1 = (-b + math.sqrt(D))/(2*a)
#         x2 = (-b - math.sqrt(D))/(2*a)
#         print("У уравнения 2 корня")
#         print(f"x1 = {x1}")
#         print(f"x2 = {x2}")
#     elif D == 0:
#         x = -b/(2*a)
#         print("У уравнения 1 корень")
#         print(f"x = {x}")
#     else:
#         print("Уравнение не имеет корней")


# print("ax^2 + bx + c = 0")

# a = float(input("Введите коэффициент a:"))
# b = float(input("Введите коэффициент b:"))
# c = float(input("Введите коэффициент c:"))
# cvadratur()

# задание 3

# def num():
#     sum = 0
#     count = 0

#     while True:
#         n = int(input("Введите число:"))
#         if n == 100:
#             break
#         if n % 2 == 0:
#             sum += n
#             count += 1

#     if count == 0:
#         print("Нет четных чисел")
#         return
            
#     itog = sum/count
#     print(f"Среднее: {itog}")

# num()

# задание 4

# def check(words):
#     for word in words:
#         first = word.lower()
#         if first[0] not in ['a', 'b', 'c']:
#             return "NO"
#     return "Yes"


# words = input("Введите слова через пробел: ").split(' ')
# res = check(words)
# print(res)