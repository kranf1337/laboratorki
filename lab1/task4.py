a = int(input("Введите общее количество строк (a): "))
b = int(input("Введите количество строк на странице (b): "))
pages = a // b
remaining = a % b
print(f"Полных страниц: {pages}")
print(f"Осталось строк: {remaining}")
