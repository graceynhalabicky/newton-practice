
x_t_1 = 2.95

ep = .0001

def f_x(x):
    return x**2 #((x ** 4) / 4) - (x ** 3) - x

def deriv(x):
    return (f_x(x + ep) - f_x(x)) / ep

def newton(x_t_1):
    x_t = x_t_1 - deriv(f_x(x_t_1)) / deriv(deriv(f_x(x_t_1)))
    return x_t

x_t = newton(x_t_1)

while abs(x_t - x_t_1) > .000000001:
    x_t_1 = x_t
    x_tp1 = newton(x_t)
    print(x_t)                


# CHANGES
Gith*pass6

# Multivariate