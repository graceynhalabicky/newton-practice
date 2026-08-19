
x_0 = 1

def f_x(x_0):
    return x_0^2

def deriv(f, x = x_0, ep = .01):
    return (f(x + ep) - f(x)) / ep

def newton(f, xt, x_t1, ep):
    x_t = x_t1 - deriv(f_x(x_t1) / deriv(deriv(f_x(x_t1))
    return x_t
                                         
#while abs(x_t - x_t1) > .001:
    
                