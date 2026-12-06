from scipy import integrate
import scipy.interpolate as interpolate
import numpy as np
import matplotlib.pyplot as plt


def integrationN(f, low_lim, up_lim):

    N_sample = np.logspace(5, 11, 7, base = 2, dtype= int) #sample from 2**5 to 2**10
    print(N_sample)

    I, err = integrate.quad(f, low_lim, up_lim, epsabs=1.e-10, epsrel=1.e-10)
    print(I)
    print(err)

    #integration on the sample points with different number of points
    I_sampled=[]
    for N in N_sample:
        x_points = np.linspace(-5, 5, N)
        func = np.exp(-x_points**2)

        I_sampled.append(integrate.simpson(func, x=x_points))

    I_sampled=np.array(I_sampled)
    diff=np.abs(I_sampled-I) #difference between "real" integration and sampled one
    f_interp = interpolate.interp1d(N_sample, np.log10(diff), kind="cubic")
    N_inter = np.logspace(5, 11, 100, base = 2)

    fig = plt.figure()
    ax = fig.add_subplot(111)
    ax.plot(N_sample, diff, '.', markersize=10)
    ax.plot(N_inter, 10**f_interp(N_inter))
    ax.set_yscale('log')
    ax.set_xlabel("$N$")
    ax.set_ylabel(r"$|I-I_{sampled}|$", fontsize='large')

    ax.minorticks_on()
    return fig