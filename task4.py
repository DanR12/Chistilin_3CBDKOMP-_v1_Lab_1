import math

def solve_task_3():
    print("--- Бічна поверхня піраміди ---")
    V = float(input("Введіть об'єм піраміди (V): "))
    h = float(input("Введіть висоту піраміди (h): "))
    
    # Знаходимо сторону основи (a). V = (1/3) * a^2 * h
    a_squared = (3 * V) / h
    a = math.sqrt(a_squared)
    
    # Знаходимо апофему піраміди (l) за теоремою Піфагора
    l = math.sqrt(h**2 + (a / 2)**2)
    
    # Площа бічної поверхні правильної піраміди (4 трикутники)
    s_lateral = 2 * a * l
    
    print(f"Площа бічної поверхні: {s_lateral:.3f}")

if __name__ == "__main__":
    solve_task_3()