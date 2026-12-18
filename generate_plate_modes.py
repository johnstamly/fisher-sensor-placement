"""
Generate analytical strain mode shapes for a simply supported rectangular
Kirchhoff plate and save them as T1.mat (x-strain) and T2.mat (y-strain),
in the layout optimal_sensor_placement.py reads.

Mode shapes:   w_mn(x, y) = sin(m*pi*x/a) * sin(n*pi*y/b)
Surface strain (z = h/2):
    eps_x = -z * d2w/dx2 = (h/2) * (m*pi/a)**2 * w_mn
    eps_y = -z * d2w/dy2 = (h/2) * (n*pi/b)**2 * w_mn
Natural frequencies are proportional to (m/a)**2 + (n/b)**2, which sets the mode order.

Output layout (same as the original MATLAB v7.3 files): dataset "T1" / "T2"
of shape (n_modes, n_nodes); the script transposes it to (n_nodes, n_modes).
Nodes are numbered row by row (x fastest), starting at 1 in the script output.
"""
import argparse

import h5py
import numpy as np


def plate_strain_modes(a, b, h, nx, ny, n_modes, max_index=10):
    x = np.linspace(0.0, a, nx)
    y = np.linspace(0.0, b, ny)
    X, Y = np.meshgrid(x, y)  # shape (ny, nx): node k = j*nx + i

    pairs = [(m, n) for m in range(1, max_index + 1) for n in range(1, max_index + 1)]
    pairs.sort(key=lambda mn: (mn[0] / a) ** 2 + (mn[1] / b) ** 2)
    pairs = pairs[:n_modes]

    eps_x, eps_y = [], []
    for m, n in pairs:
        w = np.sin(m * np.pi * X / a) * np.sin(n * np.pi * Y / b)
        eps_x.append((h / 2) * (m * np.pi / a) ** 2 * w.ravel())
        eps_y.append((h / 2) * (n * np.pi / b) ** 2 * w.ravel())
    return np.array(eps_x), np.array(eps_y), pairs


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--a", type=float, default=1.0, help="plate length along x [m]")
    p.add_argument("--b", type=float, default=0.6, help="plate width along y [m]")
    p.add_argument("--h", type=float, default=0.002, help="plate thickness [m]")
    p.add_argument("--nx", type=int, default=21, help="nodes along x")
    p.add_argument("--ny", type=int, default=13, help="nodes along y")
    p.add_argument("--modes", type=int, default=10, help="number of modes to keep")
    args = p.parse_args()

    T1, T2, pairs = plate_strain_modes(args.a, args.b, args.h, args.nx, args.ny, args.modes)
    with h5py.File("T1.mat", "w") as f:
        f.create_dataset("T1", data=T1)
    with h5py.File("T2.mat", "w") as f:
        f.create_dataset("T2", data=T2)

    print(f"Wrote T1.mat / T2.mat: {T1.shape[1]} nodes ({args.nx} x {args.ny}), {T1.shape[0]} modes")
    print("Modes (m, n) in frequency order:", pairs)


if __name__ == "__main__":
    main()
