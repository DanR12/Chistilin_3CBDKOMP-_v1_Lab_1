import math

def solve_task_5():
    print("--- Повна поверхня зрізаного конуса ---")
    R = float(input("Введіть радіус нижньої основи (R): "))
    r = float(input("Введіть радіус верхньої основи (r): "))
    H = float(input("Введіть висоту конуса (H): "))
    
    # Твірна зрізаного конуса (l)
    l = math.sqrt(H**2 + (R - r)**2)
    
    # Площа повної поверхні: S = S_бічна + S_нижня_основа + S_верхня_основа
    # S_бічна = pi * (R + r) * l
    s_total = math.pi * (R + r) * l + math.pi * R**2 + math.pi * r**2
    
    print(f"Площа повної поверхні: {s_total:.3f}")

if __name__ == "__main__":
    solve_task_5()