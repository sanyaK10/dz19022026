robertocarlos = input("Введіть текст")
aniagbosso = robertocarlos.lower()
clean_aniagbosso = ""
for dovbyk in aniagbosso:
    if dovbyk.isalpha():
        clean_aniagbosso += dovbyk
raul = clean_aniagbosso[::-1]
if clean_aniagbosso == raul:
    print("паліндром")
else:
    print("не паліндром(")