def vydelenie(tekst, **slova):
    for slovo in slova.values():
        tekst = tekst.replace(slovo, "[" + slovo + "]")
    return tekst


tekst = "Я изучаю Python и программирование"
print(vydelenie(tekst, a="Python", b="программирование"))
