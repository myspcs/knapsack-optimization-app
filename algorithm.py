def solve_bounded_knapsack(products, budget):
    budget = int(budget)

    expanded_items = []

    for product in products:
        for _ in range(product["quantity"]):
            expanded_items.append({
                "name": product["name"],
                "price": int(product["price"]),
                "importance": int(product["importance"])
            })

    dp = [0] * (budget + 1)
    selected = [[] for _ in range(budget + 1)]

    for item in expanded_items:
        price = item["price"]
        importance = item["importance"]

        for current_budget in range(budget, price - 1, -1):
            new_value = dp[current_budget - price] + importance

            if new_value > dp[current_budget]:
                dp[current_budget] = new_value
                selected[current_budget] = selected[current_budget - price] + [item]

    best_items = selected[budget]

    grouped = {}

    for item in best_items:
        name = item["name"]

        if name not in grouped:
            grouped[name] = {
                "name": name,
                "price": item["price"],
                "quantity": 0,
                "importance": item["importance"]
            }

        grouped[name]["quantity"] += 1

    total_cost = sum(item["price"] * item["quantity"] for item in grouped.values())
    total_importance = sum(item["importance"] * item["quantity"] for item in grouped.values())

    return {
        "selected_items": list(grouped.values()),
        "total_cost": total_cost,
        "remaining_budget": budget - total_cost,
        "total_importance": total_importance
    }