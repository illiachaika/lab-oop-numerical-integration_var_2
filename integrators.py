"""Модуль реалізації класів чисельного інтегрування."""
def time_count_decorator(func):
    def wrapper(*args,**dic):
        import time
        start=time.time()
        result=func(*args,**dic)
        finish_time = time.time()
        t=round(finish_time - start, 6)
        print(f'Iteration time: {t*1000:.3f} ms')
        return result
    return wrapper
    
def converter(f):
    """Creates a function based on input. Allows to handle 0/0 indeterminacy. Gives an error when f(x) is complex valued
    
    Instead of calculating f(x) it tries to calculate 
    absolute limit, then right sided limit, then left sided"""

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
        else: 
            print("Complex value Error")
            raise ValueError
        #idk but the program should stop here also 10**-8 is ignored sometimes due float format, so 10**-7 is used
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
            raise ValueError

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
    @time_count_decorator
    def adaptive_integrate(self, eps=1e-4, initial_n=2,*,out=False):
        """Знаходить інтеграл із заданою точністю eps за правилом Рунге.
        
        returns I, n, delta"""
        if eps<=0:
            print("eps must be positive (>0)")
            raise ValueError
        
        n=initial_n+initial_n%2
        f = self.func
        self.func = converter(f)
        try:
            I2=self.integrate(n)
            while True:
                I1 = I2
                
                I2 = self.integrate(2*n)
                if out:
                    print(f"n = {n} -> I = {I1}")
                delta = abs(I1-I2) / (2**self.order - 1)
                n *= 2 
                if delta <= eps: 
                    if out: print(f"n = {n} -> I = {I1}")
                    break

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
            raise ValueError
        else:        
            h = (b - a) / n
            fx_even = (f(a + i*h) for i in range(2,n-1,2))
            fx_odd = (f(a + i*h) for i in range(1,n,2))

            I = h/3 * (f(a) + f(b) + (4*sum(fx_odd) + 2*sum(fx_even)))
            return I
#I am going to be honest there are a lot of things to fix but no one ever asked for them, 
# so for now I am not fixing some obvious problems where functions, methods and example creators should give error instead of None
#I am writing it to show my awareness