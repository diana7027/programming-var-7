import math

def golden_section_max(f, a, b, eps):
    gr = (math.sqrt(5) - 1) / 2
    
    x1 = b - gr * (b - a)
    x2 = a + gr * (b - a)
    f1 = f(x1)
    f2 = f(x2)
    iters = 0
    
    while (b - a) > eps:
        iters += 1
        if f1 > f2:
            b = x2
            x2 = x1
            f2 = f1
            x1 = b - gr * (b - a)
            f1 = f(x1)
        else:
            a = x1
            x1 = x2
            f1 = f2
            x2 = a + gr * (b - a)
            f2 = f(x2)
    
    x_max = (a + b) / 2
    return x_max, f(x_max), iters

def main():
    f = lambda x: math.exp(-x**2)    
    a = -2
    b = 2
    eps = float(input("Введите точность: "))
    
    x_max, f_max, iters = golden_section_max(f, a, b, eps)
    
    print(f"\nФункция: f(x) = e^(-x^2)")
    print(f"Интервал: [{a}, {b}]")
    print(f"Точность: {eps}")
    print(f"\nМаксимум в точке: x = {x_max:.6f}")
    print(f"f(x) = {f_max:.6f}")
    print(f"Количество итераций: {iters}")

if __name__ == "__main__":
    main()
