try:
    with open("матрица.txt", "r", encoding="utf-8") as f:
        matrica = []
        for stroka in f:
            matrica.append(stroka.split())
    for stroka in matrica:
        stroka[0], stroka[4] = stroka[4], stroka[0]
    with open("результат.txt", "w", encoding="utf-8") as f:
        for stroka in matrica:
            f.write(" ".join(stroka) + "\n")
    print("Готово!")
except FileNotFoundError:
    print("Файл не найден")
