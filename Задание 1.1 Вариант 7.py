import math

def solve_quadratic(a, b, c):
    print(f"Уравнение: {a}x^2 + {b}x + {c} = 0")
    D = b**2 - 4*a*c
    print(f"Дискриминант: D = {D}")
    
    if D < 0:
        print("Нет действительных корней")
        return None, None

    sqrt_D = math.sqrt(D)
    x1 = (-b + sqrt_D) / (2*a)
    x2 = (-b - sqrt_D) / (2*a)
    
    if x1 < x2:
        x1, x2 = x2, x1
    
    print(f"\nКорни уравнения:")
    print(f"x1 = {x1}")
    print(f"x2 = {x2}")
    
    print(f"\nПроверка по теореме Виета:")
    summa = x1 + x2
    proizvedenie = x1 * x2
    print(f"x1 + x2 = {summa} (должно быть -b/a = {-b/a})")
    print(f"x1 * x2 = {proizvedenie} (должно быть c/a = {c/a})")
    
    return x1, x2

def main():
    print("Введите коэффициенты уравнения ax^2 + bx + c = 0")
    a = float(input("a = "))
    b = float(input("b = "))
    c = float(input("c = "))
    
    print()
    solve_quadratic(a, b, c)

if __name__ == "__main__":
    main()
