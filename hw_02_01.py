import numpy as np
import scipy.integrate as spi

# 1. Визначення функції та меж інтегрування
def f(x):
    """Визначена функція для інтегрування."""
    return x ** 2


# --- Обчислення методом Монте-Карло ---
def monte_carlo_integration(f, a, b, N):
    # Знаходимо максимальне значення функції на інтервалі [a, b] для визначення висоти прямокутника.
    # Оскільки f(x) = x^2 зростає на цьому інтервалі, максимум буде в точці b.
    max_y = f(b)

    # Генеруємо N випадкових точок (x, y) в межах прямокутника,
    # що обмежує область інтегрування.
    # x_rand генерується в діапазоні [a, b]
    # y_rand генерується в діапазоні [0, max_y]
    x_rand = np.random.uniform(a, b, N)
    y_rand = np.random.uniform(0, max_y, N)

    # Рахуємо кількість точок, що потрапили під криву f(x)
    points_under_curve = np.sum(y_rand <= f(x_rand))

    # Площа прямокутника, в якому генерувалися точки
    rect_area = (b - a) * max_y

    # Обчислюємо значення інтеграла
    # Інтеграл ≈ (Площа прямокутника) * (Частка точок під кривою)
    monte_carlo_result = rect_area * (points_under_curve / N)
    print(f"--- Метод Монте-Карло ---")
    print(f"Кількість точок: {N}")
    print(f"Результат: {monte_carlo_result}\n")
    return monte_carlo_result


# --- Перевірка за допомогою SciPy quad ---
def scipy_quad_integration(f, a, b):
    """ Використовуємо функцію quad для точного аналітичного розрахунку
    інтеграла функції f на інтервалі [a, b]. """
    result, error = spi.quad(f, a, b)
    return result, error

def main():
    a = 0  # Нижня межа інтегрування
    b = 2  # Верхня межа інтегрування
    #N = 1_000_000  # Кількість випадкових точок для методу Монте-Карло
    Ns = [100, 1_000, 10_000, 100_000, 1_000_000] 
    for density in Ns:
        print(f"\nResults for points amount = {density}")
        monte_carlo_result = monte_carlo_integration(f, a, b, density)
    
    quad_result, error = scipy_quad_integration(f, a, b)

    print(f"--- Аналітичний розрахунок (SciPy quad) ---")
    print(f"Результат: {quad_result}")
    print(f"Похибка: {error}\n")

    # Порівняння результатів
    difference = abs(monte_carlo_result - quad_result)
    print(f"--- Порівняння ---")
    print(f"Різниця між методами: {difference:.6f}")

if __name__ == "__main__":
    main()
