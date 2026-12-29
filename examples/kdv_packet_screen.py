"""Check the exact axis-invariant V3.7 update against the predicted KdV packet."""
import argparse
import math
import numpy as np


B0 = 144.0
A0 = 3 * (361-B0)**5 / 19**8
H = 1 / 19
W1 = 15 * (B0-361)**4 / 19**8
W2 = 60 * (B0-361)**3 / 19**8
THETA = math.acos(1-H**2*(A0+B0)/2)
JUMP = 2*math.sin(THETA)/H
INERTIA = 2*A0*math.cos(THETA) + JUMP**2*W1/(W1-1)
CROSS = 24*A0*B0/361
SPEED2 = np.linalg.eigvals(np.diag([1/INERTIA,1/(2*B0)]) @
                          np.array([[CROSS,CROSS],[CROSS,24*B0+CROSS]])).min()
SPEED = math.sqrt(SPEED2)
DIRECTION = CROSS/(SPEED2*2*B0-24*B0-CROSS)
B1 = SPEED*JUMP/(W1-1)
A1 = -W1*B1
RHS_A = 2*SPEED2*math.cos(THETA) - 24*B0*(1+DIRECTION)**2/361
RHS_B = 2*SPEED2*DIRECTION**2 - 24*DIRECTION**2 - 24*A0*(1+DIRECTION)**2/361
B2 = (RHS_B-RHS_A-W2*B1**2)/(W1-1)
A2 = RHS_A-B2
CUBIC_ACTION = (A0*H**2*JUMP*SPEED**3 + 6*A1*SPEED2*math.cos(THETA) +
                6*B1*SPEED2*DIRECTION**2 - W2*B1**3 - 72*B1*DIRECTION**2 -
                72*(A1*B0+A0*B1)*(1+DIRECTION)**2/361)
ALPHA = -CUBIC_ACTION/(2*SPEED*(INERTIA+2*B0*DIRECTION**2))


def dispersion():
    k, s = 0.0, SPEED2/6
    ca, si, g = math.cos(THETA), math.sin(THETA)**2, 2/361
    ch = 2*B0*W1
    radial = 4*A0*B0*(W1-1)
    r = 2+g*A0-s
    phase = (g*B0-ca*s)*r-A0*B0*g*g
    linear = 2*A0*r+ch*(g*B0-ca*s)-4*A0*B0*g
    correction = linear*phase + si*s*(s*ch-4/H**2*r)*r
    eff = INERTIA/(2*A0)
    ds = -correction/(radial*(eff*(2*s-(2+g*A0))-g*B0))
    return -(36*ds-s/2+H**2*(6*s)**2/12)/(2*SPEED)


BETA = dispersion()


def initial(x):
    return 0.8*np.cos(x) + 0.3*np.sin(2*x)


def potential(x):
    return 0.8*np.sin(x) - 0.15*np.cos(2*x)


def lap(x):
    return 12*(np.roll(x, 1)+np.roll(x, -1)-2*x)


def force(p, q):
    a, b = np.abs(p)**2, np.abs(q)**2
    area = lap(p*q)/361
    return -(a+b)*p+q.conj()*area, -(a+3*(b-361)**5/19**8)*q+lap(q)+p.conj()*area


def launch(n, j):
    ep = 2*math.pi/n
    x = ep*(np.arange(n)-SPEED*j*H)
    z = ep**2*initial(x)
    phi = ep*potential(x)
    p = np.sqrt(A0+A1*z+A2*z*z/2)*np.exp(1j*(THETA*j+phi))
    q = np.sqrt(B0+B1*z+B2*z*z/2)*np.exp(1j*DIRECTION*phi)
    return p, q


def kdv_readout(x, t, alpha):
    n = 96
    mode = np.rint(np.fft.fftfreq(n)*n).astype(int)
    z = np.fft.fft(initial(2*np.pi*np.arange(n)/n))
    cut = abs(mode) > 20
    z[cut] = 0
    steps = max(1, math.ceil(t/0.0004))
    dt = t/steps

    def rhs(data):
        u = np.fft.ifft(data).real
        result = 1j*BETA*mode**3*data-0.5j*alpha*mode*np.fft.fft(u*u)
        result[cut] = 0
        return result

    for _ in range(steps):
        a = rhs(z)
        b = rhs(z+dt*a/2)
        c = rhs(z+dt*b/2)
        d = rhs(z+dt*c)
        z = z+dt*(a+2*b+2*c+d)/6
    return (np.exp(1j*np.outer(x, mode)) @ z/n).real


def run(n, slow):
    ep = 2*math.pi/n
    ticks = round(slow/(H*ep**3))
    used_slow = ticks*H*ep**3
    p0, q0 = launch(n, -1)
    p, q = launch(n, 0)
    for _ in range(ticks):
        fp, fq = force(p, q)
        p0, p = p, 2*p-p0+H*H*fp
        q0, q = q, 2*q-q0+H*H*fq

    u = np.angle(np.roll(p, -1)*np.roll(p, 1).conj())/(2*ep**2)
    v = np.angle(np.roll(q, -1)*np.roll(q, 1).conj())/(2*ep**2)
    x = ep*(np.arange(n)-SPEED*ticks*H)
    f = kdv_readout(x, used_slow, ALPHA)
    residuals = [np.linalg.norm(u-kdv_readout(x,used_slow,a))/math.sqrt(n)
                 for a in (ALPHA, 0, -ALPHA)]
    regulator = np.linalg.norm(v-DIRECTION*f)/math.sqrt(n)
    print(n, ticks, used_slow, *residuals, regulator, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--slow", type=float, default=0.3)
    parser.add_argument("--sizes", nargs="+", type=int, default=[64, 96, 128, 160, 192])
    args = parser.parse_args()
    print("speed alpha beta", SPEED, ALPHA, BETA, flush=True)
    print("n ticks slow kdv_err linear_err opposite_err chi_err", flush=True)
    for size in args.sizes:
        run(size, args.slow)
