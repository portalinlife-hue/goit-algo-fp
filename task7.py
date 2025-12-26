import random

def monte_carlo_simulation(num_rolls=1000000):
    sums_count = {i: 0 for i in range(2, 13)}

    for _ in range(num_rolls):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        total = dice1 + dice2
        sums_count[total] += 1

    print(f"{'Сума':<5} | {'Імовірність (Монте-Карло)':<25} | {'Імовірність (Теорія)':<20}")
    print("-" * 55)

    theoretical_probs = {
        2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11, 6: 13.89,
        7: 16.67, 8: 13.89, 9: 11.11, 10: 8.33, 11: 5.56, 12: 2.78
    }

    for s in range(2, 13):
        prob = (sums_count[s] / num_rolls) * 100
        print(f"{s:<5} | {prob:<25.2f}% | {theoretical_probs[s]:<20}%")

if __name__ == "__main__":
    monte_carlo_simulation()