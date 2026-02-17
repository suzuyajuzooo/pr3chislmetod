import math

# Функция уравнения
def func(x):
    return (x + 1)**3 + math.log(x)


# Метод половинного деления
def bisection_method(func, left_bound, right_bound, epsilon):
    
    if func(left_bound) * func(right_bound) > 0:
        raise ValueError("На данном интервале корень не отделён.")
    
    iterations = 0
    
    while (right_bound - left_bound) / 2 > epsilon:
        midpoint = (left_bound + right_bound) / 2
        iterations += 1
        
        if func(midpoint) == 0:
            return midpoint, iterations
        
        if func(left_bound) * func(midpoint) < 0:
            right_bound = midpoint
        else:
            left_bound = midpoint
    
    root = (left_bound + right_bound) / 2
    return root, iterations


# Основная часть
if __name__ == "__main__":
    
    epsilon = 0.001
    left = 0.1     # x > 0 (из-за ln(x))
    right = 1
    
    root, iterations = bisection_method(func, left, right, epsilon)
    
    print("Метод половинного деления:")
    print("Корень уравнения:", root)
    print("Количество итераций:", iterations)
