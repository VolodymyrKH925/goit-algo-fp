items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


def greedy_algorithm(items: dict, budget: int):
    ratio_items = []

    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        ratio_items.append((name, data["cost"], data["calories"], ratio))
    
    ratio_items.sort(key = lambda x: x[3], reverse=True)

    total_calories = 0
    total_cost = 0
    chosen = []

    for name, cost, calories, _ in ratio_items:
        if total_cost + cost  <= budget:
            chosen.append(name)
            total_cost += cost
            total_calories += calories
    
    return chosen, total_calories, total_cost


def dynamic_programming(items: dict, budget: int):
    names = list(items.keys())
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        item_name = names[i - 1]
        cost = items[item_name]["cost"]
        calories = items[item_name]["calories"]

        for w in range(budget + 1):
            if cost <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - cost] + calories
                )
            else:
                dp[i][w] = dp[i - 1][w]
    
    res_calories = dp[n][budget]
    w = budget
    chosen = []

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            item_name =  names[i - 1]
            chosen.append(item_name)
            w -= items[item_name]["cost"]

    chosen.reverse()

    total_cost = sum(items[name]["cost"] for name in chosen)

    return chosen, res_calories, total_cost



budget = 100

greedy_result = greedy_algorithm(items, budget)
dp_result = dynamic_programming(items, budget)

print("\nGready Result:")
print("Страви:", greedy_result[0])
print("Калорії:", greedy_result[1])
print("Вартість:", greedy_result[2])

print("\nDynamic Programming result")
print("Страви:", dp_result[0])
print("Калорії:", dp_result[1])
print("Вартість:", dp_result[2])