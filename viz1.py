import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# -----------------------
# Parameters
# -----------------------
f = 1.0
w = 2 * np.pi * f
t_max = 2
dt = 0.01
t_vals = np.arange(0, t_max, dt)

def clarke(ia, ib, ic):
    i_alpha = ia
    i_beta = (1/np.sqrt(3)) * (ia + 2*ib)
    return i_alpha, i_beta


def main():
    print("hello")
    fig = plt.figure(figsize=(10, 5))

    ax1 = plt.subplot(1, 2, 1)
    ax2 = plt.subplot(1, 2, 2)

    ax1.set_xlim(0, t_max)
    ax1.set_ylim(-1.5, 1.5)

    ax2.set_xlim(-1.5, 1.5)
    ax2.set_ylim(-1.5, 1.5)
    ax2.set_aspect('equal')

    line_a, = ax1.plot([], [], label="Ia")
    line_b, = ax1.plot([], [], label="Ib")
    line_c, = ax1.plot([], [], label="Ic")
    ax1.legend()

    vector_line, = ax2.plot([], [], lw=2)
    point, = ax2.plot([], [], 'ro')

    ia_hist, ib_hist, ic_hist, time_hist = [], [], [], []

    def update(i):
        t = t_vals[i]

        ia = np.sin(w * t)
        ib = np.sin(w * t - 2*np.pi/3)
        ic = np.sin(w * t + 2*np.pi/3)

        ia_hist.append(ia)
        ib_hist.append(ib)
        ic_hist.append(ic)
        time_hist.append(t)

        i_alpha, i_beta = clarke(ia, ib, ic)

        line_a.set_data(time_hist, ia_hist)
        line_b.set_data(time_hist, ib_hist)
        line_c.set_data(time_hist, ic_hist)

        vector_line.set_data([0, i_alpha], [0, i_beta])
        point.set_data([i_alpha], [i_beta])

        return line_a, line_b, line_c, vector_line, point

    FuncAnimation(fig, update, frames=len(t_vals), interval=30)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()