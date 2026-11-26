"""Головний модуль запуску чисельного інтегрування."""

import math

from integrators import (
    RectangleIntegrator,
    SimpsonIntegrator,
    TrapezoidIntegrator,
)


def target_function(x):
    return math.sin(x**4+2*x**3+x**2)/x


def main():
    """Точка входу програми."""
    print("Введіть межі інтегрування")

    while True:
        a = float(input("Нижня границя:"))
        b = float(input("Верхня границя:"))
        if RectangleIntegrator.validate_bounds(a,b):
            break

        else:
            print("Границі були введені некоректно.\n" \
            "Нижня границя має бути меншою за верхню." \
            "Спробуйте ще раз.")
    e = float(input("Введіть потрібну точність інтегрування:"))

    class_list=(RectangleIntegrator, TrapezoidIntegrator, SimpsonIntegrator)
    integrator_list=[i(target_function,a,b) for i in class_list]

    print("\n-----------------------------------------------------\n")
    
    for method in integrator_list:
        print(f"  {method.__str__()}")
        I_m,n_m, delta_m=method.adaptive_integrate(out=True, eps=e)
        print(f'Уточнений результат: {I_m:.7f} (n_min = {n_m}, похибка ≈ {delta_m:.4e})')
        print("\n-----------------------------------------------------\n")

if __name__ == "__main__":
    main()
