import random
from collections import defaultdict
import matplotlib.pyplot as plt

def monte_carlo_dice_simulation(rolls = 1000000):
    results = defaultdict(int)

    for _ in range(rolls):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        total = dice1 + dice2
        results[total] +=1
    

    probabilities = {s: count / rolls for s, count in results.items()}

    return results, probabilities


def print_probability_table(probabilities):
    print("Сума | Ймовірність (Monte-Carlo)")
    print("-" * 30)
    for s  in range(2, 13):
        print(f"{s:4} | {probabilities.get(s, 0):.4f}")


def plot_probabilities(probabilities):
    sums = list(range(2, 13))
    probs = [probabilities.get(s, 0) for s in sums]

    plt.figure(figsize=(15, 8))
    plt.bar(sums, probs)
    plt.xlabel("Сума")
    plt.ylabel("Ймовірність")
    plt.title("Ймовірність сум при киданні двох кубиків (Monte-Carlo)")
    plt.grid(axis="y")
    plt.show()



if __name__ == "__main__":
    rolls = 1000000

    results, probabilities = monte_carlo_dice_simulation(rolls)

    print(f"Кількість симуляцій кидків: {rolls}\n")

    print_probability_table(probabilities)

    plot_probabilities(probabilities)