def calculate_total(scores):
    return sum(scores)

players = []

while True:
    try:
        count = int(input("Введите положительное целое количество игроков: "))
        if count <= 0:
            print("Ошибка: количество должно быть положительным числом.")
            continue
        break
    except ValueError:
        print("Ошибка: введите целое число.")

used_names_lower = []

for i in range(count):
    print(f"\nВвод данных для игрока {i + 1}")

    while True:
        name = input("Введите имя игрока: ").strip()
        if not name:
            print("Ошибка: имя не может быть пустым. Повторите ввод.")
        elif name.lower() in used_names_lower:
            print("Ошибка: игрок с таким именем уже существует. Повторите ввод.")
        else:
            used_names_lower.append(name.lower())
            break

    scores = []
    for j in range(3):
        while True:
            try:
                score = int(input(f"Введите результат {j + 1} (от 0 до 100): "))
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Ошибка: результат должен быть в диапазоне от 0 до 100.")
            except ValueError:
                print("Ошибка: введите целое число.")


    player_data = {"name": name, "scores": tuple(scores)}
    players.append(player_data)

sorted_players = sorted(
    players,
    key=lambda p: calculate_total(p["scores"]),
    reverse=True
)

print("\nТаблица результатов")
for p in sorted_players:
    total = calculate_total(p["scores"])
    print(f"{p['name']}: результаты {p['scores']}, итого: {total}")

all_totals = [calculate_total(p["scores"]) for p in players]

average_score = round(sum(all_totals) / len(all_totals), 2)

max = max(all_totals)

winners = [p["name"] for p in players if calculate_total(p["scores"]) == max]

print(f"\nСредний итоговый балл: {average_score}")
print(f"Максимальная сумма: {max}")
print(f"Победители: {', '.join(winners)}")

high = [p["name"] for p in players if calculate_total(p["scores"]) >= 200]
print(f"Игроки, набравшие не менее 200 баллов: {high}")
