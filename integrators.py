"""Модуль реалізації класів чисельного інтегрування."""
def converter(f):
    """Creates a function which can  handle 0/0 indeterminacy and give an error when f(x) is complex valued"""
    def function(x):
        try:
            a=f(x) 
        except ZeroDivisionError:
            try: 
                a=(f(x + 10**-7) + f(x - 10**-7)) / 2
            except ZeroDivisionError :
                try: 
                    a=(f(x + 10**-7))
                except ZeroDivisionError:
                    a=(f(x - 10**-7))
        if not isinstance(a, complex):
            return a
        #idk but the program should stop here
    return function

                
class BaseIntegrator:
    """Базовий клас для чисельного обчислення визначених інтегралів."""

    order = 1
    method_name = "Базовий метод"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        if self.validate_bounds(a,b):
            self.b = b #upper bound
            self.a = a #lower bound
            self.func = func
        else:
            print("Incorrect bounds")

    @classmethod
    def from_dict(cls, func, params):
        """Альтернативний конструктор для створення інтегратора зі словника."""

        return cls(func, **params)

    @staticmethod
    def validate_bounds(a, b):
        """Перевіряє коректність меж інтегрування."""
        return a < b

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів."""
        raise NotImplementedError

    def adaptive_integrate(self, eps=1e-4, initial_n=2):
        """Знаходить інтеграл із заданою точністю eps за правилом Рунге."""
        n=initial_n+initial_n%2
        f = self.func
        self.func = converter(f)
        try:
            while True:
                I1 = self.integrate(n)
                I2 = self.integrate(n:=2*n)
                delta = abs(I1-I2) / (2**self.order - 1)
                if delta <= eps: break 
            I = I2 + (I2 - I1)/(2**self.order - 1)
            return I, n, delta
        
        finally: 
            self.func = f
        

    def __str__(self):
        """Повертає рядкове представлення об'єкта інтегратора."""
        return f"{self.method_name} on an interval [{self.a}; {self.b}] (Order of precision: O(h^{self.order}))"


class RectangleIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою середніх прямокутників."""

    order = 2
    method_name = "Формула прямокутників"

    def __init__(self, func, a, b):
        super().__init__(func, a, b)

    def integrate(self, n):
        f = self.func
        a = self.a
        b = self.b

        h = (b - a) / n
        fx = (f((a + i*h) + h/2) for i in range(0,n))
        
        return h * (sum(fx))


class TrapezoidIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою трапецій."""

    order = 2
    method_name = "Формула трапецій"

    def __init__(self, func, a, b):
        super().__init__(func, a, b)

    def integrate(self, n):
        f = self.func
        a = self.a
        b = self.b

        h = (b - a) / n
        fx = (f(a + i*h) for i in range(1,n))
        
        return h * (sum(fx) + (f(a) + f(b)) / 2)


class SimpsonIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою Сімпсона."""

    order = 4
    method_name = "Формула Сімпсона"

    def __init__(self, func, a, b):
        super().__init__(func, a, b)

    def integrate(self, n):
        f = self.func
        a = self.a
        b = self.b
        if n%2:
            print("n can not be odd")
        else:        
            h = (b - a) / n
            fx_even = (f(a + i*h) for i in range(2,n-1,2))
            fx_odd = (f(a + i*h) for i in range(1,n,2))

            I = h/3 * (f(a) + f(b) + (4*sum(fx_odd) + 2*sum(fx_even)))
            return I