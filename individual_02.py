n = input("Введите количество поставок: ")
try:
    n = int(n)
    if n < 0:
        print("Ошибка: количество поставок не может быть отрицательным")
    else:
        products = {}

        for _ in range(n):
            name = input("Название товара: ").strip()
            quantity_input = input("Количество единиц: ")
            try:
                quantity = int(quantity_input)
            except ValueError:
                print("Ошибка: количество должно быть целым числом")
                continue

            if not name:
                print("Ошибка: название товара не может быть пустым")
                continue

            if quantity < 0:
                print("Ошибка: количество не может быть отрицательным")
                continue

            if name in products:
                products[name] += quantity
            else:
                products[name] = quantity

        # Ввод порога k
        k_input = input("Введите порог k: ")
        try:
            k = int(k_input)
        except ValueError:
            print("Ошибка: введите целое неотрицательное число для k")
        else:
            if k < 0:
                print("Ошибка: порог k не может быть отрицательным")
            else:
                selected = {name: qty for name, qty in products.items() if qty < k}

                if products:
                    max_quantity = max(products.values())
                    max_products = sorted(
                        name for name, qty in products.items() if qty == max_quantity
                    )
                else:
                    max_products = []

                print("\nНакопленный словарь товаров:")
                for name in sorted(products):
                    print(f"{name}: {products[name]}")

                print("\nТовары с количеством строго меньше k:")
                if selected:
                    for name in sorted(selected):
                        print(f"{name}: {selected[name]}")
                else:
                    print("Совпадений нет")

                print("\nТовары с наибольшим итоговым количеством:")
                if max_products:
                    for name in max_products:
                        print(f"{name}: {max_quantity}")
                else:
                    print("Нет данных")
except ValueError:
    print("Ошибка: введите целое неотрицательное число")