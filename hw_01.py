from collections import defaultdict
from typing import List, Dict
import timeit

# === Алгоритми ===

def find_coins_greedy(amount: int, coins: List[int]) -> Dict[int, int]:
    if amount < 0:
        raise ValueError("Cума не може бути негативна")
    result = {}
    for coin in coins:
        count, amount = divmod(amount, coin)
        if count:
            result[coin] = count
    return result

def find_coins_greedy_optimized(amount: int, coins: List[int]) -> Dict[int, int]:
    coins = sorted(coins, reverse=True)
    result = {}
    for coin in coins:
        if amount == 0:
            break
        count, amount = divmod(amount, coin)
        if count:
            result[coin] = count
    if amount != 0:
        raise ValueError("Суму не можна видати цими монетами")
    return result

def find_min_coins(amount: int, coins: List[int]) -> Dict[int, int]:
    if amount < 0:
        raise ValueError("Cума не може бути негативною")
    dp = [(float("inf"), -1)] * (amount + 1)
    dp[0] = (0, 0)
    for i in range(1, amount + 1):
        best = (float("inf"), -1)
        for coin in coins:
            if coin <= i:
                prev_count, _ = dp[i - coin]
                if prev_count + 1 < best[0]:
                    best = (prev_count + 1, coin)
        dp[i] = best
    if dp[amount][0] == float("inf"):
        raise ValueError(f"Неможливо видати суму {amount} цими монетами")
    result = defaultdict(int)
    rem = amount
    while rem > 0:
        coin = dp[rem][1]
        if coin <= 0:
            raise RuntimeError("Невірна монета під час відновлення")
        result[coin] += 1
        rem -= coin
    return dict(result)

# === Бенчмарк через timeit ===

def _bench(amount: int, coins: List[int], greedy_runs: int = 200, dp_runs: int = 5) -> dict:
    tg = timeit.timeit(lambda: find_coins_greedy(amount, coins), number=greedy_runs)
    tg_opt = timeit.timeit(lambda: find_coins_greedy_optimized(amount, coins), number=greedy_runs)
    td = timeit.timeit(lambda: find_min_coins(amount, coins), number=dp_runs)
    return {
        "amount": amount,
        "coins": coins,
        "greedy_avg": tg / greedy_runs,
        "greedy_opt_avg": tg_opt / greedy_runs,
        "dp_avg": td / dp_runs,
        "greedy_total": tg,
        "greedy_opt_total": tg_opt,
        "dp_total": td,
        "greedy_runs": greedy_runs,
        "dp_runs": dp_runs,
    }

def display_benchmark_with_timeit(amount: int):
    coin_sets = [
        [50, 25, 10, 5, 2, 1],  # Стандартний
        [10, 6, 1],              # Нестандартний
        [7, 3, 1],              # Ще один нестандартний
    ]

    print(f"\n Бенчмарк (через timeit) для суми: {amount} коп.\n")

    for coins in coin_sets:
        print(f"=== Монети: {coins} ===")

        # Попередній запуск — щоб побачити результат
        try:
            greedy_result = find_coins_greedy(amount, coins)
        except Exception as e:
            greedy_result = f" {e}"

        try:
            greedy_opt_result = find_coins_greedy_optimized(amount, coins)
        except Exception as e:
            greedy_opt_result = f" {e}"

        try:
            dp_result = find_min_coins(amount, coins)
        except Exception as e:
            dp_result = f" {e}"

        # Вимірювання часу
        bench = _bench(amount, coins)

        print(f"[Жадібний]         Результат: {greedy_result}")
        print(f"                  Середній час: {bench['greedy_avg']:.8f} сек (×{bench['greedy_runs']})")

        print(f"[Опт. жадібний]    Результат: {greedy_opt_result}")
        print(f"                  Середній час: {bench['greedy_opt_avg']:.8f} сек (×{bench['greedy_runs']})")

        print(f"[Динамічний]       Результат: {dp_result}")
        print(f"                  Середній час: {bench['dp_avg']:.8f} сек (×{bench['dp_runs']})")

        print(f"🔢 Сумарно: greedy={bench['greedy_total']:.6f} | greedy_opt={bench['greedy_opt_total']:.6f} | dp={bench['dp_total']:.6f}")
        print()


if __name__ == "__main__":
    try:
        amount = int(input("Введіть суму (у копійках): "))
        if amount < 0:
            raise ValueError("Сума не може бути від’ємною.")
        display_benchmark_with_timeit(amount)
    except ValueError as e:
        print(f"Помилка: {e}")