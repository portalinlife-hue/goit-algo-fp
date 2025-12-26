items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

def greedy_algorithm(items, budget):
    # Рахуємо співвідношення калорій до ціни для кожної страви
    item_list = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        item_list.append({
            "name": name,
            "cost": data["cost"],
            "calories": data["calories"],
            "ratio": ratio
        })
    
    # Сортуємо: найвигідніші (найбільше калорій за 1 грн) йдуть першими
    item_list.sort(key=lambda x: x["ratio"], reverse=True)
    
    chosen_items = []
    total_calories = 0
    current_budget = budget
    
    for item in item_list:
        if current_budget >= item["cost"]:
            chosen_items.append(item["name"])
            total_calories += item["calories"]
            current_budget -= item["cost"]
            
    return chosen_items, total_calories

def dynamic_programming(items, budget):
    # Перетворюємо словник у список для зручності
    item_names = list(items.keys())
    costs = [items[name]["cost"] for name in item_names]
    calories = [items[name]["calories"] for name in item_names]
    n = len(item_names)
    
    # Створюємо таблицю K[n+1][budget+1]
    # K[i][w] буде зберігати макс. калорії для перших i страв з бюджетом w
    K = [[0 for w in range(budget + 1)] for i in range(n + 1)]

    # Заповнюємо таблицю
    for i in range(n + 1):
        for w in range(budget + 1):
            if i == 0 or w == 0:
                K[i][w] = 0
            elif costs[i-1] <= w:
                # Вибираємо максимум: або беремо страву, або ні
                K[i][w] = max(calories[i-1] + K[i-1][w-costs[i-1]], K[i-1][w])
            else:
                K[i][w] = K[i-1][w]

    # Відновлюємо набір страв (йдемо з кінця таблиці)
    chosen_items = []
    w = budget
    for i in range(n, 0, -1):
        if K[i][w] != K[i-1][w]: # Якщо значення змінилося, значить ми взяли цю страву
            chosen_items.append(item_names[i-1])
            w -= costs[i-1]

    return chosen_items, K[n][budget]

if __name__ == "__main__":
    budget = 100
    
    # Жадібний
    greedy_result, greedy_cal = greedy_algorithm(items, budget)
    print(f"Жадібний алгоритм (Бюджет {budget}):")
    print(f"Вибрано: {greedy_result}, Калорії: {greedy_cal}")
    
    print("-" * 30)
    
    # Динамічний
    dp_result, dp_cal = dynamic_programming(items, budget)
    print(f"Динамічне програмування (Бюджет {budget}):")
    print(f"Вибрано: {dp_result}, Калорії: {dp_cal}")