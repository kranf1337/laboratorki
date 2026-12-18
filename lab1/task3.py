price = int(input("Введите стоимость книги: "))
discount = int(input("Введите скидку в процентах: "))
saving = round(price * discount / 100)
final_price = price - saving
print(f"Итоговая цена: {final_price} руб.")
print(f"Экономия: {saving} руб.")
