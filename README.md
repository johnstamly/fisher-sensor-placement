# Fisher Sensor Placement

Optimal dynamic sensor placement on a finite-element model using the Fisher Spectral Radius criterion.
The script picks the minimum number of strain sensors, and their node positions, that capture the modal
information of the structure, using redundancy and convergence criteria.

This continues my earlier [Optimal-Sensor-Placement](https://github.com/johnstamly/Optimal-Sensor-Placement)
work (DOI [10.5281/zenodo.12180851](https://doi.org/10.5281/zenodo.12180851)). The method is from
Loutas & Bourikas (2017) [[1]](#1).

## Requirements

- Python 3.x
- NumPy, h5py, tqdm, PrettyTable

```
pip install -r requirements.txt
```

## Usage

1. Generate the input mode shapes. By default these are analytical strain mode shapes of a simply supported
   rectangular plate (1.0 m × 0.6 m × 2 mm, 21 × 13 nodes, first 10 modes):
   ```
   python generate_plate_modes.py
   ```
   This writes `T1.mat` (x-strain) and `T2.mat` (y-strain), each of shape (modes × nodes).
   Run `python generate_plate_modes.py --help` for the plate size, mesh and mode count options.

2. Run the sensor placement:
   ```
   python optimal_sensor_placement.py
   ```
   and enter the convergence error (e.g. `0.05`) and the initial sensor count when prompted.

Node numbers in the output start at 1 and run row by row (x fastest).

## Output

- Sensor positions (node indices)
- Number of sensors
- Percentage of the final SpRI compared with the whole-model SpRI
- Convergence of the last placed sensor
- Execution time, number of loops, final redundancy threshold Ts and SpRI

## References

<a id="1">[1]</a> Loutas, T. H., & Bourikas, A. (2017). Strain sensors optimal placement for vibration-based
structural health monitoring. The effect of damage on the initially optimal configuration.
*Journal of Sound and Vibration*, 410, 217–230. https://doi.org/10.1016/j.jsv.2017.08.022

## License

[MIT](LICENSE)
