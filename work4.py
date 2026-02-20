sich = input("Введіть текст:")
sikan = input("Введіть перший символ")
zubkov = input("Введіть другий символ")
start = sich.find(sikan)
end = sich.find(zubkov)

# Перевіряємо, чи символи існують
if start != -1 and end != -1 and start <= end:
    result = sich[:start] + sich[end+1:]
    print(result)
else:
    print("Неможливо виконати видалення")