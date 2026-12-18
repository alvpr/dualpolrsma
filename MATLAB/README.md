# Dual-polarized RSMA · MATLAB simulations for Figures 1–7

> Á. Pendás-Recondo, Á. F. Vaquero, J. A. López-Fernández and M. R. Pino, “Dual-Polarized Rate-Splitting Multiple Access for mmWave Communications: A Practical Design and Prototype Implementation,” *IEEE Transactions on Wireless Communications*, vol. 25, pp. 27584–27600, 2026. DOI [10.1109/TWC.2026.3758449](https://doi.org/10.1109/TWC.2026.3758449).

This package computes the achievable sum rates in Figures 1–7. For the experimental cases, see the [SDR implementation](../SDR/README.md). The MATLAB simulations are independent of the prototype. No radio hardware, measurements, saved input curves or additional toolboxes are required.

## Run

Open this directory in MATLAB (tested with R2025b). Each command below is an independent example.

```matlab
reproduce                  % All seven figures
reproduce([1 5])           % Just Figures 1 and 5
reproduce(6,65536)         % More Monte Carlo samples
```

Each run replaces the selected PNG, vector PDF and MAT files in `figures/`. To inspect or change a plot without recomputing the rates, use

```matlab
s = load('figures/Fig2.mat');
p = s.panels(2);           % Fig. 2(b)
disp(p.labels)             % Row order in p.rates
plot(p.x,p.rates.')
legend(p.labels)
```

To run a new experiment, edit the corresponding case in `simulateFigure.m` or call `panels = simulateFigure(3)` to return the results in memory. In the constellation vector, positive orders denote square QAM, negative orders denote PAM, and 1 disables a stream. The second private PAM stream is rotated by 90 degrees.

## Figure settings

| Figure | Scenario |
|---|---|
| [1](figures/Fig1.pdf) | 4-QAM common and two orthogonal BPSK private streams. Equal SXPD of 20, 10 and 3 dB in panels (a)–(c). |
| [2](figures/Fig2.pdf) | Same channels with 16-QAM common and two orthogonal 4-PAM private streams. |
| [3](figures/Fig3.pdf) | SXPD of 20 and 10 dB. Only user 1 has a private stream, with 4-QAM and a 16-QAM common stream. |
| [4](figures/Fig4.pdf) | User 2 is 10 dB weaker and receives 90% of private power with SIC. In (b), non-SIC uses only private 16-QAM streams with 95% of power assigned to user 2. |
| [5](figures/Fig5.pdf) | Figure 1 constellations at 15 dB SNR, sweeping equal SXPD from 0 to 20 dB. |
| [6](figures/Fig6.pdf) | Proposed SIC and polarization replicas at 10 dB SXPD. The common power fractions are 0.8, 0.9 and 0.95 as printed in the legend. The caption refers to Fig. 2(b), whose legend instead gives 0.5, 0.8 and 0.9. |
| [7](figures/Fig7.pdf) | Equal time shares for two pairs. Similar pairs use Fig. 2(a) and Fig. 1(c) constellations. Mixed pairs use Fig. 3 constellations at 20 and 3 dB SXPD. |

## Agreement with the paper

The supplied run reproduces the trends in all 12 panels. Across the panels, the mean absolute difference from the final manuscript's vector plots ranged from 0.008 to 0.021 bps/Hz, averaging over curves and visible grid points in each panel. The comparison excludes two clipped endpoints in Fig. 5. The simulation computes every curve from the model. The manuscript plots were used only to check the results.

## Rate calculation

`pairRates.m` takes the common power fraction γ₀ and the fraction β of private power assigned to user 2. The private fractions are γ₁ = (1 − γ₀)(1 − β) and γ₂ = (1 − γ₀)β. The sum rate is the smaller of the two common rates plus both private rates. The Common benchmark uses a single QAM constellation with the same total number of input bits.

With SIC, the common decoder averages over all candidate private symbol pairs. After cancellation the private decoder accounts for the other private symbol. With non-SIC, cross-polar leakage enters the noise variance. In Fig. 6 the replica scheme divides power equally between polarizations and sums both received branches.

The Monte Carlo calculation cycles evenly through transmitted symbol combinations and sums over every candidate combination in the likelihood. It uses 32,768 samples per operating point by default, with a fixed seed and shared random draws across curves. Choose a multiple of 256 to keep all symbol combinations equally represented. Independent runs with a different seed or sample count can give slightly different rates.
