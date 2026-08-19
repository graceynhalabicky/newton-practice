
x_t_1 = 5

ep = .01

def f_x(x):
    return ((x ** 4) / 4) - (x ** 3) - x

def deriv(x):
    return (f_x(x + ep) - f_x(x)) / ep

def newton(x_t_1):
    x_t = x_t_1 - deriv(f_x(x_t_1)) / deriv(deriv(f_x(x_t_1)))
    return x_t

x_t = newton(x_t_1)

while abs(x_t - x_t_1) > .01:
    x_tp1 = newton(x_t)
    x_t_1 = x_t
    x_t = x_tp1
print(x_tp1)
    
                