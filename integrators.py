"""Модуль реалізації класів чисельного інтегрування."""

class BaseIntegrator:
    """Базовий клас для чисельного обчислення визначених інтегралів."""

    order = 1
    method_name = "Базовий метод"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        self.b = b #upper bound
        self.a = a #lower bound
        self.func = func

    @classmethod
    def from_dict(cls, func, params):
        """Альтернативний конструктор для створення інтегратора зі словника."""

        return cls(func, **params)

    @staticmethod
    def validate_bounds(a, b):
        """Перевіряє коректність меж інтегрування."""

        return a<b

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів."""
        raise NotImplementedError

    def adaptive_integrate(self, eps=1e-4, initial_n=2):
        """Знаходить інтеграл із заданою точністю eps за правилом Рунге."""

        n=initial_n + initial_n%2 
        #Only even numbers!

        while True:
            I1=self.integrate(n)
            I2=self.integrate(n:=2*n)
            delta=abs(I1-I2)/(2**self.order-1)
            if delta <= eps: break 

        I=I2 + (I2-I1)/(2**self.order - 1)
        return I, n, delta

    def __str__(self):
        """Повертає рядкове представлення об'єкта інтегратора."""
        return f"{self.method_name} on an interval [{self.a}; {self.b}] (Order of precision: O(h^{self.order}))"


class RectangleIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою середніх прямокутників."""

    order = None
    method_name = "Формула прямокутників"

    def __init__(self, func, a, b):
        pass

    def integrate(self, n):
        pass


class TrapezoidIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою трапецій."""

    order = 2
    method_name = "Формула трапецій"

    def __init__(self, func, a, b):
        super().__init__(func,a,b)

    def integrate(self, n):
        f = self.func
        a = self.a
        b = self.b
    
        h = (b - a) / n
        fx = (f(a + i*h) for i in range(1,n))
        
        return h * (sum(fx) + (f(a)+f(b))/2)


class SimpsonIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою Сімпсона."""

    order = None
    method_name = "Формула Сімпсона"

    def __init__(self, func, a, b):
        pass

    def integrate(self, n):
        pass
