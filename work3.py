shevchenko = input("Введіть текст:")
kroos = shevchenko.split()
for ronaldinho in range(len(kroos)):
    if kroos[ronaldinho].lower() == "messi" or kroos[ronaldinho].lower() == "ronaldo":
        kroos[ronaldinho] = kroos[ronaldinho].upper()
for zinchenko in kroos:
    print(zinchenko,end = "")
