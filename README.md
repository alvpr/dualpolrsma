# Dual-Polarized Rate-Splitting Multiple Access for mmWave Communications

This repository accompanies the open-access paper

> Á. Pendás-Recondo, Á. F. Vaquero, J. A. López-Fernández and M. R. Pino, “Dual-Polarized Rate-Splitting Multiple Access for mmWave Communications: A Practical Design and Prototype Implementation,” *IEEE Transactions on Wireless Communications*, vol. 25, pp. 27584–27600, 2026. DOI [10.1109/TWC.2026.3758449](https://doi.org/10.1109/TWC.2026.3758449).

[Read the paper on IEEE Xplore](https://ieeexplore.ieee.org/document/11816459)

Part of this work was presented at IEEE GLOBECOM 2026 in Macau, China, December 7–11, 2026.

## Choose a starting point

| Goal | Start here | Requirements |
|---|---|---|
| Reproduce Figures 1–7 or explore other channels, constellations and power allocations | [MATLAB simulations](MATLAB/README.md) | MATLAB, tested with R2025b |
| Run the prototype for experimental Cases (i)–(iii) | [SDR implementation](SDR/README.md) | GNU Radio 3.9, the included custom module and USRP hardware |

## MATLAB simulations

Open [MATLAB](MATLAB/) in MATLAB and run `reproduce` for all seven figures or `reproduce([1 5])` for a selection. The [plots and numerical results](MATLAB/figures/) are available to inspect without running the simulations.

## SDR prototype

The [SDR directory](SDR/) contains the GNU Radio Companion flowgraphs, Python scripts and custom signal processing blocks. See the [setup instructions](SDR/README.md) for hardware addresses, power allocation and demonstration videos.

### Implementation Videos

- [Watch Video Tx. Antenna](https://alvpr.github.io/dualpolrsma/SDR/video_ant.mp4)
- [Watch Video Rx. Constellation](https://alvpr.github.io/dualpolrsma/SDR/video_const.mp4)

The [SDR-only snapshot](https://github.com/alvpr/dualpolrsma/tree/sdr-only) preserves the original file paths.
