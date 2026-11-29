import random

# Loendi loomine
fruits = ["apple", "banana", "cherry"]
print("Algne loend:", fruits)

# Elemendi lugemine ja loendi pikkus
print("Esimene puuvili:", fruits[0])
print("Puuviljade arv:", len(fruits))

# Elementide lisamine
fruits.append("mango")
fruits.insert(1, "pear")
print("Pärast lisamist:", fruits)

# Teise loendi elementide lisamine
fruits.extend(["orange", "plum"])
print("Ühendatud loend:", fruits)

# Elemendi otsimine ja asendamine
fruit = input("Sisesta otsitav puuvili: ")

if fruit in fruits:
    print(fruit, "on loendis.")
    print("Selle indeks:", fruits.index(fruit))
else:
    print(fruit, "ei ole loendis.")

banana_index = fruits.index("banana")
fruits[banana_index] = "kiwi"
print("Pärast asendamist:", fruits)

# Elemendi eemaldamine
fruit = input("Sisesta eemaldatav puuvili: ")

if fruit in fruits:
    fruits.remove(fruit)
    print("Uuendatud loend:", fruits)
else:
    print("Sellist puuvilja loendis ei ole.")

# Loendi läbimine tsükliga
for fruit in fruits:
    print(fruit)

# Sorteerimine
fruits.sort()
print("Kasvav järjekord:", fruits)

fruits.sort(reverse=True)
print("Kahanev järjekord:", fruits)

# Järjekorra ümberpööramine
fruits.reverse()
print("Ümberpööratud järjekord:", fruits)

# Loendi kopeerimine
fruits_copy = fruits.copy()
fruits_copy.append("peach")
print("Originaal:", fruits)
print("Koopia:", fruits_copy)

# Juhuslikud valikud
print("Juhuslik puuvili:", random.choice(fruits))
print("Juhuslik arv 1–10:", random.randint(1, 10))
# Viimane element
print("Viimane puuvili:", fruits[-1])

# Esinemiste arv ja puudumise kontroll
print("Õunte arv:", fruits.count("apple"))
print("Kas banana puudub?", "banana" not in fruits)

# Teine viis loendi kopeerimiseks
new_list = list(fruits)

# Juhuslik järjekord
random.shuffle(new_list)
print("Segatud koopia:", new_list)

# Elemendi eemaldamine indeksi järgi
removed = new_list.pop(1)
print("Eemaldatud element:", removed)
print("Alles jäänud:", new_list)

# Koopia tühjendamine
new_list.clear()
print("Tühjendatud koopia:", new_list)