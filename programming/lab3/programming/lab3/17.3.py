def zaglavnye(spisok):
    novyi_spisok = []
    for stroka in spisok:
        novyi_spisok.append(stroka.title())
    return novyi_spisok


spisok = ["я учусь в чувашском государственном университете"]
print(zaglavnye(spisok))
