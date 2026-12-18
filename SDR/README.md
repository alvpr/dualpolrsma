# Dual-polarized RSMA prototype

[Paper on IEEE Xplore](https://ieeexplore.ieee.org/document/11816459) · [Citation and repository overview](../README.md) · [MATLAB simulations](../MATLAB/README.md)

![Dual-polarized RSMA experimental setup](image.png)

## Select an experiment

Each configuration includes a GNU Radio Companion flowgraph (`.grc`) and its generated Python script (`.py`). The suffix identifies the polarization.

| Paper | Horizontal | Vertical |
|---|---|---|
| Case (i) | [Conf1_H.grc](Conf1_H.grc) · [Python](Conf1_H.py) | [Conf1_V.grc](Conf1_V.grc) · [Python](Conf1_V.py) |
| Case (ii) | [Conf2_H.grc](Conf2_H.grc) · [Python](Conf2_H.py) | [Conf2_V.grc](Conf2_V.grc) · [Python](Conf2_V.py) |
| Case (iii) | [Conf3_H.grc](Conf3_H.grc) · [Python](Conf3_H.py) | [Conf3_V.grc](Conf3_V.grc) · [Python](Conf3_V.py) |

## Set up the prototype

1. Install [GNU Radio](https://wiki.gnuradio.org/index.php/InstallingGR) with UHD support. The flowgraphs were created with GNU Radio 3.9.0.0.
2. Build and install the included [gr-demonstrator](gr-demonstrator/) module using the [GNU Radio out-of-tree module instructions](https://wiki.gnuradio.org/index.php/OutOfTreeModules). Use a fresh build directory. The source tree includes build files from the original machine.
3. Open the selected flowgraphs in GNU Radio Companion. Set the device addresses in **UHD: USRP Source** and **UHD: USRP Sink** to match your hardware. Check the gains and output paths before running. Regenerate the Python scripts after editing the flowgraphs.
4. Save captures in a writable location. Relative file names resolve from the working directory. Both `Conf1_V.py` and `Conf2_V.py` write to `cont16xpd16`. Use separate directories or change the file sink names to retain both captures.

### Custom blocks

When porting the prototype to another GNU Radio version, these are the three custom blocks needed by the flowgraphs.

| Block | Function |
|---|---|
| `dispersion_meas` | Estimates error vector magnitude (EVM). |
| `constellation_joint_decoder` | Performs joint maximum-likelihood detection of the two superposed private streams. |
| `crc32_check` | Checks packet CRCs over a specified packet count for the symbol error rate estimate. |

## Power allocation

The **Multiply Const** blocks immediately before the USRP sinks set the common and aggregate private amplitudes. The superposed constellation sets the split between the two private streams.

The default amplitude of 0.5 on each branch leaves headroom within the nominal ±1 sample range. To keep total digital power constant, choose amplitudes satisfying `a_common² + a_private² = 0.5`. For a common power fraction of 90%, the amplitudes are approximately 0.6708 and 0.2236.

Use USRP gain to adjust transmit power. The 25 GHz prototype also used external power amplifiers. Check that the signal chain remains linear when changing the digital amplitudes or gains.

## Demonstration videos

- [Transmitting antenna](https://alvpr.github.io/dualpolrsma/SDR/video_ant.mp4) · [MP4 file](video_ant.mp4)
- [Received constellation](https://alvpr.github.io/dualpolrsma/SDR/video_const.mp4) · [MP4 file](video_const.mp4)
