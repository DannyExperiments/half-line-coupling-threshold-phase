"""Root check by a decimal Bessel power series. No third-party imports."""
from decimal import Decimal as D, localcontext
from pathlib import Path
from ast import literal_eval

PI = D('3.141592653589793238462643383279502884197169399375105820974944592307816406286')
def normalized_and_derivative(x, nu):
    # Γ(ν+1)(2/x)^ν J_ν(x). Positive normalization preserves its zeros.
    term = total = D(1)
    derivative_times_x = D(0)
    ratio = -x*x/4
    j = 0
    while True:
        j += 1
        term *= ratio/(j*(j+nu))
        total += term
        derivative_times_x += 2*j*term
        if j>x and abs(term)<D('1e-65'):
            return total, derivative_times_x/x

def error(beta,n):
    with localcontext() as ctx:
        ctx.prec=90+int(1.38*n)
        nu = -1/(beta+2)
        shift = nu/2-D(1)/4
        x=(n+shift)*PI
        for _ in range(6):
            value,deriv = normalized_and_derivative(x,nu)
            correction=value/deriv
            x-=correction
            if abs(correction)<D('1e-48'): break
        assert abs(normalized_and_derivative(x,nu)[0])<D('1e-45')
        return abs(x/PI-n-shift)

for line in (Path(__file__).resolve().parent/'EXPECTED.txt').read_text().splitlines():
    beta = D(line.split()[0])
    expected = list(map(D,literal_eval(line.split('errors ')[1])))
    for n,target in zip([20,100,500],expected):
        err = error(beta,n)
        assert abs(err-target)<=max(D('1e-45'),D('5e-5')*target),(beta,n,err,target)
    print('Verified three reported phase errors at beta =',beta,flush=True)
