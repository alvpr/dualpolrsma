> **Updated video links** · [Tx antenna](https://alvpr.github.io/dualpolrsma/SDR/video_ant.mp4) · [Rx constellation](https://alvpr.github.io/dualpolrsma/SDR/video_const.mp4). The original links below have moved.

# Dual-Polarized Rate-Splitting Multiple Access Prototype Implementation
 

This folder contains the software-defined radio (SDR) code for the paper:

> Á. Pendás-Recondo, Á. F. Vaquero, J. A. López-Fernández and M. R. Pino, “Dual-Polarized Rate-Splitting Multiple Access for mmWave Communications: A Practical Design and Prototype Implementation,” *IEEE Transactions on Wireless Communications*, vol. 25, pp. 27584–27600, 2026. DOI [10.1109/TWC.2026.3758449](https://doi.org/10.1109/TWC.2026.3758449).

The paper is open access and available here: https://ieeexplore.ieee.org/document/11816459

Part of this work was presented at IEEE GLOBECOM 2026, Macau, China, 7 - 11 December 2026.



![Alt text](image.png)


## Getting Started
You will find the GNU Radio companion flowgraphs (.grc) and Python files for scenarios 1, 2 and 3: Case (i), Case (ii) and Case(iii) in the paper. For instructions on installing GNU Radio check [here](https://wiki.gnuradio.org/index.php/InstallingGR) . To run the flowgraphs you will need to install the out-of-tree module gr-demostrador (for instructions, check [here](https://wiki.gnuradio.org/index.php/OutOfTreeModules)).
Mind that the GNU Radio version is 3.9. Nevertheless, the only blocks needed are demonstrator_crc32_check and disp_meas, and constellation_joint_decoder, which may be installed manually in a different version. The functions of those blocks are (see the paper):
- **Dispersion Meas** -> Estimate EVM.
- **Constellation Joint Decoder** -> JMLD for the superposed constellation of both private streams.
- **CRC32 Check** -> Check CRC32 field of a given number of packets and estimate SER.

You will also have to change the ursp address in the blocks UHD:USRP Source and UHD:USRP Sink to match the address of your hardware.

## Power Allocation Considerations

In the examples, power allocation between the common and private streams is applied immediately before the UHD: USRP Sink block using Multiply Const blocks. The power allocation between the two private streams is determined when defining the superposed constellation. Note that it is preferable to use values within the range -+1 between GNU Radio and the USRP. For this reason, the default multiplication factor is 0.5 rather than 1. To maintain constant transmit power, the sum of the squares of both values must equal 0.5 (see Cases 2 and 3). For example, the values are 0.6708 and 0.2236 when the common stream is allocated 90% of the total power.

Note that the actual transmit power can be adjusted by modifying the gain of the USRP devices (in our implementation at 25 GHz, additional power amplifiers were used). However, ensure that the hardware does not introduce nonlinear amplification effects when the range of the digital samples is modified for a given stream (for instance, when adjusting power allocation digitally as described before).

## Implementation Videos

- [Watch Video Tx. Antenna](https://alvpr.github.io/dualpolrsma/video_ant.mp4)
- [Watch Video Rx. Constellation](https://alvpr.github.io/dualpolrsma/video_const.mp4)

