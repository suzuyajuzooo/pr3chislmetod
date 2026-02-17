import math

# Функция уравнения
def func(x):
    return (x + 1)**3 + math.log(x)


# Производная функции
def derivative_func(x):
    return 3*(x + 1)**2 + 1/x


# Метод Ньютона
def newton_method(func, derivative_func, initial_guess, max_iterations, epsilon):
    
    x = initial_guess
    iterations = 0
    
    while iterations < max_iterations:
        fx = func(x)
        dfx = derivative_func(x)
        
        if abs(fx) < epsilon:
            return x, iterations
        
        if dfx == 0:
            raise ValueError("Производная равна нулю.")
        
        x = x - fx / dfx
        iterations += 1
    
    raise ValueError("Достигнуто максимальное число итераций.")


# Основная часть
if __name__ == "__main__":
    
    epsilon = 0.001
    initial_guess = 0.5
    max_iter = 100
    
    root, iterations = newton_method(
        func, derivative_func, initial_guess, max_iter, epsilon
    )
    
    print("Метод Ньютона:")
    print("Корень уравнения:", root)
    print("Количество итераций:", iterations)
