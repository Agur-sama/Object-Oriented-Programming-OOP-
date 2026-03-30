from safe import VaultTrain

vault = VaultTrain()
vault.shuffle()  

chosen_indices = set() 

while True:
    try:
        print(f"\nдоступно {vault.size()}")
        user_input = input("номер сейфа (от 1 до 56) или 'выход' для завершения: ").strip()

        if user_input.lower() == 'выход':
            break

        if not user_input.isdigit():
            print("выход")
            continue

        index = int(user_input) - 1  

        if index in chosen_indices:
            print("сейф выбран")
            continue

        safe = vault.get(index)
        print(f"Вы выбрали {safe}")

        chosen_indices.add(index)

        if len(chosen_indices) == vault.size():
            print("\nВы выбрали все сейфы!")
            break

    except IndexError:
        print("такого сейфа нет")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


