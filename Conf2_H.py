#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Conf2_H
# GNU Radio version: 3.9.0.0

from distutils.version import StrictVersion

if __name__ == '__main__':
    import ctypes
    import sys
    if sys.platform.startswith('linux'):
        try:
            x11 = ctypes.cdll.LoadLibrary('libX11.so')
            x11.XInitThreads()
        except:
            print("Warning: failed to XInitThreads()")

from PyQt5 import Qt
from gnuradio import qtgui
from gnuradio.filter import firdes
import sip
from gnuradio import analog
from gnuradio import blocks
import numpy
from gnuradio import digital
from gnuradio import filter
from gnuradio import gr
from gnuradio.fft import window
import sys
import signal
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
from gnuradio import uhd
import time
from gnuradio.filter import pfb
from gnuradio.qtgui import Range, RangeWidget
from PyQt5 import QtCore
import demonstrator
import numpy as np



from gnuradio import qtgui

class Conf2_H(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "Conf2_H", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("Conf2_H")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except:
            pass
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("GNU Radio", "Conf2_H")

        try:
            if StrictVersion(Qt.qVersion()) < StrictVersion("5.0.0"):
                self.restoreGeometry(self.settings.value("geometry").toByteArray())
            else:
                self.restoreGeometry(self.settings.value("geometry"))
        except:
            pass

        ##################################################
        # Variables
        ##################################################
        self.t2 = t2 = 0
        self.p1 = p1 = 1-t2
        self.sp1 = sp1 = np.sqrt(p1)
        self.p2 = p2 = t2
        self.const_base0 = const_base0 = digital.qam_constellation(16,True,digital.mod_codes.GRAY_CODE,False)
        self.sp2 = sp2 = np.sqrt(p2)
        self.p0 = p0 = const_base0.points()
        self.d = d = sp1/np.sqrt(2)
        self.snr = snr = 40
        self.ptx = ptx = 1
        self.pavg0 = pavg0 = np.sum(np.abs(p0)**2)/len(p0)
        self.const2 = const2 = digital.constellation_calcdist([-1.3416*sp2*1j,    0.4472*sp2*1j, 1.3416*sp2*1j, -0.4472*sp2*1j], [0,1,2,3],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.const1 = const1 = digital.constellation_calcdist([(d + d*1j ), (-d + d*1j), (-d - d*1j), (+d - d*1j)], [0,1,2,3],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.sps = sps = 2
        self.sigma2 = sigma2 = ptx / (10 ** (snr / 10))
        self.points_const = points_const = np.array([i + j for i in const1.points() for j in const2.points()])
        self.pconst0 = pconst0 = p0/np.sqrt(pavg0)
        self.nfilts = nfilts = 32
        self.excess_bw = excess_bw = 0.35
        self.timing_loop_bw = timing_loop_bw = 6.28/200
        self.t0 = t0 = 0.5
        self.sigma = sigma = np.sqrt(sigma2)
        self.samp_rate = samp_rate = 10e6
        self.rrc_taps_tx = rrc_taps_tx = firdes.root_raised_cosine(nfilts, nfilts, 1.0, excess_bw, 11*sps*nfilts)
        self.rrc_taps = rrc_taps = firdes.root_raised_cosine(nfilts, nfilts, 1.0/float(sps), excess_bw, 11*sps*nfilts)
        self.phase_bw = phase_bw = 6.28/200
        self.pavg = pavg = np.sum(np.abs(points_const)**2)/len(points_const)
        self.noise_volt = noise_volt = 0
        self.mod_avg = mod_avg = np.sum(np.abs(points_const))/len(points_const)
        self.hvh = hvh = 0*np.exp(1j * np.pi/4)
        self.hhv = hhv = 0*np.exp(1j * np.pi/8)
        self.gain_tx1 = gain_tx1 = 0
        self.gain_tx0 = gain_tx0 = 1
        self.gain_rx = gain_rx = 25
        self.freqtx = freqtx = 2.5e9
        self.freqrx = freqrx = 2.5e9
        self.eq_gain = eq_gain = 0.0001
        self.dispersion = dispersion = 0.0022
        self.d2 = d2 = sp2*1/np.sqrt(2)
        self.const0 = const0 = digital.constellation_calcdist(pconst0, [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.const = const = digital.constellation_calcdist(points_const, [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.arity = arity = 4
        self.a = a = 0.99
        self.Lp = Lp = 200

        ##################################################
        # Blocks
        ##################################################
        self.controls = Qt.QTabWidget()
        self.controls_widget_0 = Qt.QWidget()
        self.controls_layout_0 = Qt.QBoxLayout(Qt.QBoxLayout.TopToBottom, self.controls_widget_0)
        self.controls_grid_layout_0 = Qt.QGridLayout()
        self.controls_layout_0.addLayout(self.controls_grid_layout_0)
        self.controls.addTab(self.controls_widget_0, 'TX')
        self.controls_widget_1 = Qt.QWidget()
        self.controls_layout_1 = Qt.QBoxLayout(Qt.QBoxLayout.TopToBottom, self.controls_widget_1)
        self.controls_grid_layout_1 = Qt.QGridLayout()
        self.controls_layout_1.addLayout(self.controls_grid_layout_1)
        self.controls.addTab(self.controls_widget_1, 'RX')
        self.top_grid_layout.addWidget(self.controls, 0, 0, 1, 2)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self._phase_bw_range = Range(0.0, 0.1, 0.01, 6.28/200, 200)
        self._phase_bw_win = RangeWidget(self._phase_bw_range, self.set_phase_bw, 'Phase: Bandwidth', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_1.addWidget(self._phase_bw_win, 1, 1, 1, 1)
        for r in range(1, 2):
            self.controls_grid_layout_1.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_1.setColumnStretch(c, 1)
        self._gain_tx1_range = Range(0, 70, 1, 0, 200)
        self._gain_tx1_win = RangeWidget(self._gain_tx1_range, self.set_gain_tx1, 'gain_tx1', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._gain_tx1_win, 0, 1, 1, 1)
        for r in range(0, 1):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._gain_tx0_range = Range(0, 70, 1, 1, 200)
        self._gain_tx0_win = RangeWidget(self._gain_tx0_range, self.set_gain_tx0, 'gain_tx0', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._gain_tx0_win, 0, 0, 1, 1)
        for r in range(0, 1):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._gain_rx_range = Range(0, 70, 1, 25, 200)
        self._gain_rx_win = RangeWidget(self._gain_rx_range, self.set_gain_rx, 'gain_rx', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._gain_rx_win, 1, 1, 1, 1)
        for r in range(1, 2):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._a_range = Range(0, 2, 0.001, 0.99, 200)
        self._a_win = RangeWidget(self._a_range, self.set_a, 'a', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_1.addWidget(self._a_win, 0, 0, 1, 1)
        for r in range(0, 1):
            self.controls_grid_layout_1.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_1.setColumnStretch(c, 1)
        self._timing_loop_bw_range = Range(0.0, 0.1, 0.001, 6.28/200, 200)
        self._timing_loop_bw_win = RangeWidget(self._timing_loop_bw_range, self.set_timing_loop_bw, 'timing_loop_bw', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_1.addWidget(self._timing_loop_bw_win, 0, 1, 1, 1)
        for r in range(0, 1):
            self.controls_grid_layout_1.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_1.setColumnStretch(c, 1)
        self._snr_range = Range(0, 200, 1, 40, 200)
        self._snr_win = RangeWidget(self._snr_range, self.set_snr, 'SNR', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._snr_win, 2, 1, 1, 1)
        for r in range(2, 3):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self.qtgui_sink_x_0 = qtgui.sink_c(
            1024, #fftsize
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "", #name
            True, #plotfreq
            True, #plotwaterfall
            True, #plottime
            True, #plotconst
            None # parent
        )
        self.qtgui_sink_x_0.set_update_time(1.0/10)
        self._qtgui_sink_x_0_win = sip.wrapinstance(self.qtgui_sink_x_0.pyqwidget(), Qt.QWidget)

        self.qtgui_sink_x_0.enable_rf_freq(False)

        self.top_grid_layout.addWidget(self._qtgui_sink_x_0_win, 3, 1, 1, 1)
        for r in range(3, 4):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_const_sink_x_1_0 = qtgui.const_sink_c(
            1024, #size
            "Tx_Constellation V", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_const_sink_x_1_0.set_update_time(0.10)
        self.qtgui_const_sink_x_1_0.set_y_axis(-2, 2)
        self.qtgui_const_sink_x_1_0.set_x_axis(-2, 2)
        self.qtgui_const_sink_x_1_0.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, "")
        self.qtgui_const_sink_x_1_0.enable_autoscale(False)
        self.qtgui_const_sink_x_1_0.enable_grid(True)
        self.qtgui_const_sink_x_1_0.enable_axis_labels(True)


        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "red", "red", "red",
            "red", "red", "red", "red", "red"]
        styles = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        markers = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_const_sink_x_1_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_const_sink_x_1_0.set_line_label(i, labels[i])
            self.qtgui_const_sink_x_1_0.set_line_width(i, widths[i])
            self.qtgui_const_sink_x_1_0.set_line_color(i, colors[i])
            self.qtgui_const_sink_x_1_0.set_line_style(i, styles[i])
            self.qtgui_const_sink_x_1_0.set_line_marker(i, markers[i])
            self.qtgui_const_sink_x_1_0.set_line_alpha(i, alphas[i])

        self._qtgui_const_sink_x_1_0_win = sip.wrapinstance(self.qtgui_const_sink_x_1_0.pyqwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_const_sink_x_1_0_win, 2, 0, 1, 1)
        for r in range(2, 3):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_const_sink_x_1 = qtgui.const_sink_c(
            1024, #size
            "Tx_Constellation H", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_const_sink_x_1.set_update_time(0.10)
        self.qtgui_const_sink_x_1.set_y_axis(-2, 2)
        self.qtgui_const_sink_x_1.set_x_axis(-2, 2)
        self.qtgui_const_sink_x_1.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, "")
        self.qtgui_const_sink_x_1.enable_autoscale(False)
        self.qtgui_const_sink_x_1.enable_grid(True)
        self.qtgui_const_sink_x_1.enable_axis_labels(True)


        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "red", "red", "red",
            "red", "red", "red", "red", "red"]
        styles = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        markers = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_const_sink_x_1.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_const_sink_x_1.set_line_label(i, labels[i])
            self.qtgui_const_sink_x_1.set_line_width(i, widths[i])
            self.qtgui_const_sink_x_1.set_line_color(i, colors[i])
            self.qtgui_const_sink_x_1.set_line_style(i, styles[i])
            self.qtgui_const_sink_x_1.set_line_marker(i, markers[i])
            self.qtgui_const_sink_x_1.set_line_alpha(i, alphas[i])

        self._qtgui_const_sink_x_1_win = sip.wrapinstance(self.qtgui_const_sink_x_1.pyqwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_const_sink_x_1_win, 2, 1, 1, 1)
        for r in range(2, 3):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_const_sink_x_0 = qtgui.const_sink_c(
            1000, #size
            "RX_Constellation H", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_const_sink_x_0.set_update_time(0.10)
        self.qtgui_const_sink_x_0.set_y_axis(-2, 2)
        self.qtgui_const_sink_x_0.set_x_axis(-2, 2)
        self.qtgui_const_sink_x_0.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, "")
        self.qtgui_const_sink_x_0.enable_autoscale(False)
        self.qtgui_const_sink_x_0.enable_grid(True)
        self.qtgui_const_sink_x_0.enable_axis_labels(True)


        labels = ['Rx_Constellation', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "red", "red", "red",
            "red", "red", "red", "red", "red"]
        styles = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        markers = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_const_sink_x_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_const_sink_x_0.set_line_label(i, labels[i])
            self.qtgui_const_sink_x_0.set_line_width(i, widths[i])
            self.qtgui_const_sink_x_0.set_line_color(i, colors[i])
            self.qtgui_const_sink_x_0.set_line_style(i, styles[i])
            self.qtgui_const_sink_x_0.set_line_marker(i, markers[i])
            self.qtgui_const_sink_x_0.set_line_alpha(i, alphas[i])

        self._qtgui_const_sink_x_0_win = sip.wrapinstance(self.qtgui_const_sink_x_0.pyqwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_const_sink_x_0_win, 3, 0, 1, 1)
        for r in range(3, 4):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self._noise_volt_range = Range(0, 2, 0.01, 0, 200)
        self._noise_volt_win = RangeWidget(self._noise_volt_range, self.set_noise_volt, 'Noise Voltage', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._noise_volt_win, 1, 0, 1, 1)
        for r in range(1, 2):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._eq_gain_range = Range(0.0, 0.001, 0.0001, 0.0001, 200)
        self._eq_gain_win = RangeWidget(self._eq_gain_range, self.set_eq_gain, 'Equalizer: rate', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_1.addWidget(self._eq_gain_win, 1, 0, 1, 1)
        for r in range(1, 2):
            self.controls_grid_layout_1.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_1.setColumnStretch(c, 1)
        self.uhd_usrp_source_0_0 = uhd.usrp_source(
            ",".join(("addr0=192.168.10.2", "")),
            uhd.stream_args(
                cpu_format="fc32",
                args='',
                channels=[1],
            ),
        )
        self.uhd_usrp_source_0_0.set_samp_rate(samp_rate)
        # No synchronization enforced.

        self.uhd_usrp_source_0_0.set_center_freq(freqrx, 0)
        self.uhd_usrp_source_0_0.set_antenna("RX2", 0)
        self.uhd_usrp_source_0_0.set_gain(gain_rx, 0)
        self.uhd_usrp_source_0_0.set_auto_dc_offset(True, 0)
        self.uhd_usrp_source_0_0.set_auto_iq_balance(True, 0)
        self.uhd_usrp_sink_0_0 = uhd.usrp_sink(
            ",".join(("addr0=192.168.10.3", "")),
            uhd.stream_args(
                cpu_format="fc32",
                args='',
                channels=[0,1],
            ),
            '',
        )
        self.uhd_usrp_sink_0_0.set_subdev_spec('A:0 B:0', 1)
        self.uhd_usrp_sink_0_0.set_samp_rate(samp_rate)
        # No synchronization enforced.

        self.uhd_usrp_sink_0_0.set_center_freq(freqtx, 0)
        self.uhd_usrp_sink_0_0.set_antenna("TX/RX", 0)
        self.uhd_usrp_sink_0_0.set_gain(gain_tx0, 0)

        self.uhd_usrp_sink_0_0.set_center_freq(freqtx, 1)
        self.uhd_usrp_sink_0_0.set_antenna("TX/RX", 1)
        self.uhd_usrp_sink_0_0.set_gain(gain_tx1, 1)
        self.qtgui_number_sink_0_0_1_0 = qtgui.number_sink(
            gr.sizeof_float,
            0,
            qtgui.NUM_GRAPH_HORIZ,
            1,
            None # parent
        )
        self.qtgui_number_sink_0_0_1_0.set_update_time(0.10)
        self.qtgui_number_sink_0_0_1_0.set_title("Out Rx ")

        labels = ['', '', '', '', '',
            '', '', '', '', '']
        units = ['', '', '', '', '',
            '', '', '', '', '']
        colors = [("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"),
            ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black")]
        factor = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]

        for i in range(1):
            self.qtgui_number_sink_0_0_1_0.set_min(i, -1)
            self.qtgui_number_sink_0_0_1_0.set_max(i, 1)
            self.qtgui_number_sink_0_0_1_0.set_color(i, colors[i][0], colors[i][1])
            if len(labels[i]) == 0:
                self.qtgui_number_sink_0_0_1_0.set_label(i, "Data {0}".format(i))
            else:
                self.qtgui_number_sink_0_0_1_0.set_label(i, labels[i])
            self.qtgui_number_sink_0_0_1_0.set_unit(i, units[i])
            self.qtgui_number_sink_0_0_1_0.set_factor(i, factor[i])

        self.qtgui_number_sink_0_0_1_0.enable_autoscale(False)
        self._qtgui_number_sink_0_0_1_0_win = sip.wrapinstance(self.qtgui_number_sink_0_0_1_0.pyqwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_number_sink_0_0_1_0_win)
        self.qtgui_number_sink_0_0_1 = qtgui.number_sink(
            gr.sizeof_float,
            0,
            qtgui.NUM_GRAPH_HORIZ,
            1,
            None # parent
        )
        self.qtgui_number_sink_0_0_1.set_update_time(0.10)
        self.qtgui_number_sink_0_0_1.set_title("Out Rx H")

        labels = ['', '', '', '', '',
            '', '', '', '', '']
        units = ['', '', '', '', '',
            '', '', '', '', '']
        colors = [("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"),
            ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black")]
        factor = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]

        for i in range(1):
            self.qtgui_number_sink_0_0_1.set_min(i, -1)
            self.qtgui_number_sink_0_0_1.set_max(i, 1)
            self.qtgui_number_sink_0_0_1.set_color(i, colors[i][0], colors[i][1])
            if len(labels[i]) == 0:
                self.qtgui_number_sink_0_0_1.set_label(i, "Data {0}".format(i))
            else:
                self.qtgui_number_sink_0_0_1.set_label(i, labels[i])
            self.qtgui_number_sink_0_0_1.set_unit(i, units[i])
            self.qtgui_number_sink_0_0_1.set_factor(i, factor[i])

        self.qtgui_number_sink_0_0_1.enable_autoscale(False)
        self._qtgui_number_sink_0_0_1_win = sip.wrapinstance(self.qtgui_number_sink_0_0_1.pyqwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_number_sink_0_0_1_win)
        self.qtgui_number_sink_0_0_0 = qtgui.number_sink(
            gr.sizeof_float,
            0,
            qtgui.NUM_GRAPH_HORIZ,
            1,
            None # parent
        )
        self.qtgui_number_sink_0_0_0.set_update_time(0.10)
        self.qtgui_number_sink_0_0_0.set_title("Out Tx V")

        labels = ['', '', '', '', '',
            '', '', '', '', '']
        units = ['', '', '', '', '',
            '', '', '', '', '']
        colors = [("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"),
            ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black")]
        factor = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]

        for i in range(1):
            self.qtgui_number_sink_0_0_0.set_min(i, -1)
            self.qtgui_number_sink_0_0_0.set_max(i, 1)
            self.qtgui_number_sink_0_0_0.set_color(i, colors[i][0], colors[i][1])
            if len(labels[i]) == 0:
                self.qtgui_number_sink_0_0_0.set_label(i, "Data {0}".format(i))
            else:
                self.qtgui_number_sink_0_0_0.set_label(i, labels[i])
            self.qtgui_number_sink_0_0_0.set_unit(i, units[i])
            self.qtgui_number_sink_0_0_0.set_factor(i, factor[i])

        self.qtgui_number_sink_0_0_0.enable_autoscale(False)
        self._qtgui_number_sink_0_0_0_win = sip.wrapinstance(self.qtgui_number_sink_0_0_0.pyqwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_number_sink_0_0_0_win)
        self.qtgui_number_sink_0_0 = qtgui.number_sink(
            gr.sizeof_float,
            0,
            qtgui.NUM_GRAPH_HORIZ,
            1,
            None # parent
        )
        self.qtgui_number_sink_0_0.set_update_time(0.10)
        self.qtgui_number_sink_0_0.set_title("Out Tx H")

        labels = ['', '', '', '', '',
            '', '', '', '', '']
        units = ['', '', '', '', '',
            '', '', '', '', '']
        colors = [("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"),
            ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black")]
        factor = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]

        for i in range(1):
            self.qtgui_number_sink_0_0.set_min(i, -1)
            self.qtgui_number_sink_0_0.set_max(i, 1)
            self.qtgui_number_sink_0_0.set_color(i, colors[i][0], colors[i][1])
            if len(labels[i]) == 0:
                self.qtgui_number_sink_0_0.set_label(i, "Data {0}".format(i))
            else:
                self.qtgui_number_sink_0_0.set_label(i, labels[i])
            self.qtgui_number_sink_0_0.set_unit(i, units[i])
            self.qtgui_number_sink_0_0.set_factor(i, factor[i])

        self.qtgui_number_sink_0_0.enable_autoscale(False)
        self._qtgui_number_sink_0_0_win = sip.wrapinstance(self.qtgui_number_sink_0_0.pyqwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_number_sink_0_0_win)
        self.pfb_arb_resampler_xxx_0_0 = pfb.arb_resampler_ccf(
            sps,
            taps=rrc_taps_tx,
            flt_size=nfilts)
        self.pfb_arb_resampler_xxx_0_0.declare_sample_delay(0)
        self.pfb_arb_resampler_xxx_0 = pfb.arb_resampler_ccf(
            sps,
            taps=rrc_taps_tx,
            flt_size=nfilts)
        self.pfb_arb_resampler_xxx_0.declare_sample_delay(0)
        self.digital_symbol_sync_xx_1 = digital.symbol_sync_cc(
            digital.TED_SIGNAL_TIMES_SLOPE_ML,
            sps,
            0.045,
            1.0,
            1.0,
            1.5,
            1,
            const.base(),
            digital.IR_PFB_MF,
            nfilts,
            rrc_taps)
        self.digital_diff_encoder_bb_0_1 = digital.diff_encoder_bb(16)
        self.digital_diff_encoder_bb_0_0 = digital.diff_encoder_bb(4)
        self.digital_diff_encoder_bb_0 = digital.diff_encoder_bb(4)
        self.digital_diff_decoder_bb_0_0_0_0_1 = digital.diff_decoder_bb(4)
        self.digital_diff_decoder_bb_0_0_0_0_0 = digital.diff_decoder_bb(4)
        self.digital_crc32_bb_0_0_0 = digital.crc32_bb(False, "packet_len", True)
        self.digital_crc32_bb_0_0 = digital.crc32_bb(False, "packet_len", True)
        self.digital_crc32_bb_0 = digital.crc32_bb(False, "packet_len", True)
        self.digital_correlate_access_code_xx_ts_0_1 = digital.correlate_access_code_bb_ts('11100001010110101110100010010011',
          0, 'payload_len')
        self.digital_correlate_access_code_xx_ts_0_0 = digital.correlate_access_code_bb_ts('00011000111000101001111001000101',
          0, 'payload_len')
        self.digital_constellation_receiver_cb_0 = digital.constellation_receiver_cb(const, phase_bw, -0.5, 0.5)
        self.digital_chunks_to_symbols_xx_0_1 = digital.chunks_to_symbols_bc(const0.points(), 1)
        self.digital_chunks_to_symbols_xx_0_0 = digital.chunks_to_symbols_bc(const2.points(), 1)
        self.digital_chunks_to_symbols_xx_0 = digital.chunks_to_symbols_bc(const1.points(), 1)
        self.demonstrator_dispersion_meas_0 = demonstrator.dispersion_meas(const, int(samp_rate), int(samp_rate))
        self.demonstrator_crc32_check_0_0_0_0 = demonstrator.crc32_check(10000, (Lp+4)*4, 1)
        self.demonstrator_crc32_check_0_0 = demonstrator.crc32_check(10000, (Lp+4)*4, 2)
        self.demonstrator_constellation_joint_decoder_0_0_0 = demonstrator.constellation_joint_decoder(const, const, const, 1)
        self.demonstrator_constellation_joint_decoder_0_0 = demonstrator.constellation_joint_decoder(const, const, const, 2)
        self.blocks_vector_source_x_1_0_0 = blocks.vector_source_b([24, 226, 158, 69,0,Lp+4,0,Lp+4], True, 1, [])
        self.blocks_vector_source_x_1_0 = blocks.vector_source_b([225,90,232,147,0,Lp+4,0,Lp+4], True, 1, [])
        self.blocks_vector_source_x_1 = blocks.vector_source_b([225,90,232,147,0,Lp+4,0,Lp+4], True, 1, [])
        self.blocks_unpack_k_bits_bb_0_1 = blocks.unpack_k_bits_bb(2)
        self.blocks_unpack_k_bits_bb_0_0 = blocks.unpack_k_bits_bb(2)
        self.blocks_tagged_stream_to_pdu_0_0_1 = blocks.tagged_stream_to_pdu(blocks.byte_t, 'payload_len')
        self.blocks_tagged_stream_to_pdu_0_0_0 = blocks.tagged_stream_to_pdu(blocks.byte_t, 'payload_len')
        self.blocks_stream_to_tagged_stream_0_0_0 = blocks.stream_to_tagged_stream(gr.sizeof_char, 1, Lp, "packet_len")
        self.blocks_stream_to_tagged_stream_0_0 = blocks.stream_to_tagged_stream(gr.sizeof_char, 1, Lp, "packet_len")
        self.blocks_stream_to_tagged_stream_0 = blocks.stream_to_tagged_stream(gr.sizeof_char, 1, Lp, "packet_len")
        self.blocks_stream_mux_0_0_0 = blocks.stream_mux(gr.sizeof_char*1, [8, Lp+4])
        self.blocks_stream_mux_0_0 = blocks.stream_mux(gr.sizeof_char*1, [8, Lp+4])
        self.blocks_stream_mux_0 = blocks.stream_mux(gr.sizeof_char*1, [8, Lp+4])
        self.blocks_skiphead_0 = blocks.skiphead(gr.sizeof_gr_complex*1, int(samp_rate*2))
        self.blocks_repack_bits_bb_0_1_0_1 = blocks.repack_bits_bb(1, 8, 'payload_len', False, gr.GR_MSB_FIRST)
        self.blocks_repack_bits_bb_0_1_0_0 = blocks.repack_bits_bb(1, 8, 'payload_len', False, gr.GR_MSB_FIRST)
        self.blocks_packed_to_unpacked_xx_0_1 = blocks.packed_to_unpacked_bb(4, gr.GR_MSB_FIRST)
        self.blocks_packed_to_unpacked_xx_0_0 = blocks.packed_to_unpacked_bb(2, gr.GR_MSB_FIRST)
        self.blocks_packed_to_unpacked_xx_0 = blocks.packed_to_unpacked_bb(2, gr.GR_MSB_FIRST)
        self.blocks_null_sink_0_0_1 = blocks.null_sink(gr.sizeof_float*1)
        self.blocks_null_sink_0_0_0 = blocks.null_sink(gr.sizeof_float*1)
        self.blocks_null_sink_0_0 = blocks.null_sink(gr.sizeof_float*1)
        self.blocks_null_sink_0 = blocks.null_sink(gr.sizeof_char*1)
        self.blocks_nlog10_ff_0 = blocks.nlog10_ff(10, 1, 0)
        self.blocks_multiply_const_vxx_0_0 = blocks.multiply_const_cc(0.2236)
        self.blocks_multiply_const_vxx_0 = blocks.multiply_const_cc(0.6708)
        self.blocks_moving_average_xx_0_0_1_0 = blocks.moving_average_ff(100000, 0.00001, 4000, 1)
        self.blocks_moving_average_xx_0_0_1 = blocks.moving_average_ff(100000, 0.00001, 4000, 1)
        self.blocks_moving_average_xx_0_0_0 = blocks.moving_average_ff(100000, 0.00001, 4000, 1)
        self.blocks_moving_average_xx_0_0 = blocks.moving_average_ff(100000, 0.00001, 4000, 1)
        self.blocks_file_sink_0 = blocks.file_sink(gr.sizeof_gr_complex*1, 'c2cosnt4xpd19', False)
        self.blocks_file_sink_0.set_unbuffered(False)
        self.blocks_complex_to_mag_squared_0_0_1_0 = blocks.complex_to_mag_squared(1)
        self.blocks_complex_to_mag_squared_0_0_1 = blocks.complex_to_mag_squared(1)
        self.blocks_complex_to_mag_squared_0_0_0 = blocks.complex_to_mag_squared(1)
        self.blocks_complex_to_mag_squared_0_0 = blocks.complex_to_mag_squared(1)
        self.blocks_add_xx_0 = blocks.add_vcc(1)
        self.analog_random_source_x_0_0_0 = blocks.vector_source_b(list(map(int, numpy.random.randint(0, 256, 10000000))), True)
        self.analog_random_source_x_0_0 = blocks.vector_source_b(list(map(int, numpy.random.randint(0, 256, 10000000))), True)
        self.analog_random_source_x_0 = blocks.vector_source_b(list(map(int, numpy.random.randint(0, 256, 10000000))), True)
        self.analog_agc_xx_0_0_0 = analog.agc_cc(1e-4, mod_avg*a, 1.0)
        self.analog_agc_xx_0_0_0.set_max_gain(65536)



        ##################################################
        # Connections
        ##################################################
        self.msg_connect((self.blocks_tagged_stream_to_pdu_0_0_0, 'pdus'), (self.demonstrator_crc32_check_0_0, 'in'))
        self.msg_connect((self.blocks_tagged_stream_to_pdu_0_0_1, 'pdus'), (self.demonstrator_crc32_check_0_0_0_0, 'in'))
        self.connect((self.analog_agc_xx_0_0_0, 0), (self.blocks_complex_to_mag_squared_0_0_1, 0))
        self.connect((self.analog_agc_xx_0_0_0, 0), (self.digital_symbol_sync_xx_1, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.blocks_stream_to_tagged_stream_0, 0))
        self.connect((self.analog_random_source_x_0_0, 0), (self.blocks_stream_to_tagged_stream_0_0, 0))
        self.connect((self.analog_random_source_x_0_0_0, 0), (self.blocks_stream_to_tagged_stream_0_0_0, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.pfb_arb_resampler_xxx_0, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.qtgui_const_sink_x_1, 0))
        self.connect((self.blocks_complex_to_mag_squared_0_0, 0), (self.blocks_moving_average_xx_0_0, 0))
        self.connect((self.blocks_complex_to_mag_squared_0_0_0, 0), (self.blocks_moving_average_xx_0_0_0, 0))
        self.connect((self.blocks_complex_to_mag_squared_0_0_1, 0), (self.blocks_moving_average_xx_0_0_1, 0))
        self.connect((self.blocks_complex_to_mag_squared_0_0_1_0, 0), (self.blocks_moving_average_xx_0_0_1_0, 0))
        self.connect((self.blocks_moving_average_xx_0_0, 0), (self.qtgui_number_sink_0_0, 0))
        self.connect((self.blocks_moving_average_xx_0_0_0, 0), (self.qtgui_number_sink_0_0_0, 0))
        self.connect((self.blocks_moving_average_xx_0_0_1, 0), (self.qtgui_number_sink_0_0_1, 0))
        self.connect((self.blocks_moving_average_xx_0_0_1_0, 0), (self.blocks_nlog10_ff_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0, 0), (self.uhd_usrp_sink_0_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0_0, 0), (self.uhd_usrp_sink_0_0, 1))
        self.connect((self.blocks_nlog10_ff_0, 0), (self.qtgui_number_sink_0_0_1_0, 0))
        self.connect((self.blocks_packed_to_unpacked_xx_0, 0), (self.digital_diff_encoder_bb_0, 0))
        self.connect((self.blocks_packed_to_unpacked_xx_0_0, 0), (self.digital_diff_encoder_bb_0_0, 0))
        self.connect((self.blocks_packed_to_unpacked_xx_0_1, 0), (self.digital_diff_encoder_bb_0_1, 0))
        self.connect((self.blocks_repack_bits_bb_0_1_0_0, 0), (self.blocks_tagged_stream_to_pdu_0_0_0, 0))
        self.connect((self.blocks_repack_bits_bb_0_1_0_1, 0), (self.blocks_tagged_stream_to_pdu_0_0_1, 0))
        self.connect((self.blocks_skiphead_0, 0), (self.blocks_file_sink_0, 0))
        self.connect((self.blocks_stream_mux_0, 0), (self.blocks_packed_to_unpacked_xx_0_1, 0))
        self.connect((self.blocks_stream_mux_0_0, 0), (self.blocks_packed_to_unpacked_xx_0, 0))
        self.connect((self.blocks_stream_mux_0_0_0, 0), (self.blocks_packed_to_unpacked_xx_0_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_0, 0), (self.digital_crc32_bb_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_0_0, 0), (self.digital_crc32_bb_0_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_0_0_0, 0), (self.digital_crc32_bb_0_0_0, 0))
        self.connect((self.blocks_unpack_k_bits_bb_0_0, 0), (self.digital_correlate_access_code_xx_ts_0_0, 0))
        self.connect((self.blocks_unpack_k_bits_bb_0_1, 0), (self.digital_correlate_access_code_xx_ts_0_1, 0))
        self.connect((self.blocks_vector_source_x_1, 0), (self.blocks_stream_mux_0, 0))
        self.connect((self.blocks_vector_source_x_1_0, 0), (self.blocks_stream_mux_0_0, 0))
        self.connect((self.blocks_vector_source_x_1_0_0, 0), (self.blocks_stream_mux_0_0_0, 0))
        self.connect((self.demonstrator_constellation_joint_decoder_0_0, 0), (self.digital_diff_decoder_bb_0_0_0_0_0, 0))
        self.connect((self.demonstrator_constellation_joint_decoder_0_0_0, 0), (self.digital_diff_decoder_bb_0_0_0_0_1, 0))
        self.connect((self.digital_chunks_to_symbols_xx_0, 0), (self.blocks_add_xx_0, 0))
        self.connect((self.digital_chunks_to_symbols_xx_0_0, 0), (self.blocks_add_xx_0, 1))
        self.connect((self.digital_chunks_to_symbols_xx_0_1, 0), (self.pfb_arb_resampler_xxx_0_0, 0))
        self.connect((self.digital_chunks_to_symbols_xx_0_1, 0), (self.qtgui_const_sink_x_1_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 0), (self.blocks_null_sink_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 1), (self.blocks_null_sink_0_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 2), (self.blocks_null_sink_0_0_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 3), (self.blocks_null_sink_0_0_1, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 4), (self.blocks_skiphead_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 4), (self.demonstrator_constellation_joint_decoder_0_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 4), (self.demonstrator_constellation_joint_decoder_0_0_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 4), (self.demonstrator_dispersion_meas_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 4), (self.qtgui_const_sink_x_0, 0))
        self.connect((self.digital_correlate_access_code_xx_ts_0_0, 0), (self.blocks_repack_bits_bb_0_1_0_0, 0))
        self.connect((self.digital_correlate_access_code_xx_ts_0_1, 0), (self.blocks_repack_bits_bb_0_1_0_1, 0))
        self.connect((self.digital_crc32_bb_0, 0), (self.blocks_stream_mux_0, 1))
        self.connect((self.digital_crc32_bb_0_0, 0), (self.blocks_stream_mux_0_0, 1))
        self.connect((self.digital_crc32_bb_0_0_0, 0), (self.blocks_stream_mux_0_0_0, 1))
        self.connect((self.digital_diff_decoder_bb_0_0_0_0_0, 0), (self.blocks_unpack_k_bits_bb_0_0, 0))
        self.connect((self.digital_diff_decoder_bb_0_0_0_0_1, 0), (self.blocks_unpack_k_bits_bb_0_1, 0))
        self.connect((self.digital_diff_encoder_bb_0, 0), (self.digital_chunks_to_symbols_xx_0, 0))
        self.connect((self.digital_diff_encoder_bb_0_0, 0), (self.digital_chunks_to_symbols_xx_0_0, 0))
        self.connect((self.digital_diff_encoder_bb_0_1, 0), (self.digital_chunks_to_symbols_xx_0_1, 0))
        self.connect((self.digital_symbol_sync_xx_1, 0), (self.digital_constellation_receiver_cb_0, 0))
        self.connect((self.pfb_arb_resampler_xxx_0, 0), (self.blocks_complex_to_mag_squared_0_0, 0))
        self.connect((self.pfb_arb_resampler_xxx_0, 0), (self.blocks_multiply_const_vxx_0_0, 0))
        self.connect((self.pfb_arb_resampler_xxx_0_0, 0), (self.blocks_complex_to_mag_squared_0_0_0, 0))
        self.connect((self.pfb_arb_resampler_xxx_0_0, 0), (self.blocks_multiply_const_vxx_0, 0))
        self.connect((self.uhd_usrp_source_0_0, 0), (self.analog_agc_xx_0_0_0, 0))
        self.connect((self.uhd_usrp_source_0_0, 0), (self.blocks_complex_to_mag_squared_0_0_1_0, 0))
        self.connect((self.uhd_usrp_source_0_0, 0), (self.qtgui_sink_x_0, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("GNU Radio", "Conf2_H")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_t2(self):
        return self.t2

    def set_t2(self, t2):
        self.t2 = t2
        self.set_p1(1-self.t2)
        self.set_p2(self.t2)

    def get_p1(self):
        return self.p1

    def set_p1(self, p1):
        self.p1 = p1
        self.set_sp1(np.sqrt(self.p1))

    def get_sp1(self):
        return self.sp1

    def set_sp1(self, sp1):
        self.sp1 = sp1
        self.set_d(self.sp1/np.sqrt(2))

    def get_p2(self):
        return self.p2

    def set_p2(self, p2):
        self.p2 = p2
        self.set_sp2(np.sqrt(self.p2))

    def get_const_base0(self):
        return self.const_base0

    def set_const_base0(self, const_base0):
        self.const_base0 = const_base0

    def get_sp2(self):
        return self.sp2

    def set_sp2(self, sp2):
        self.sp2 = sp2
        self.set_d2(self.sp2*1/np.sqrt(2))

    def get_p0(self):
        return self.p0

    def set_p0(self, p0):
        self.p0 = p0
        self.set_pavg0(np.sum(np.abs(self.p0)**2)/len(self.p0))
        self.set_pconst0(self.p0/np.sqrt(self.pavg0))

    def get_d(self):
        return self.d

    def set_d(self, d):
        self.d = d

    def get_snr(self):
        return self.snr

    def set_snr(self, snr):
        self.snr = snr
        self.set_sigma2(self.ptx / (10 ** (self.snr / 10)))

    def get_ptx(self):
        return self.ptx

    def set_ptx(self, ptx):
        self.ptx = ptx
        self.set_sigma2(self.ptx / (10 ** (self.snr / 10)))

    def get_pavg0(self):
        return self.pavg0

    def set_pavg0(self, pavg0):
        self.pavg0 = pavg0
        self.set_pconst0(self.p0/np.sqrt(self.pavg0))

    def get_const2(self):
        return self.const2

    def set_const2(self, const2):
        self.const2 = const2

    def get_const1(self):
        return self.const1

    def set_const1(self, const1):
        self.const1 = const1

    def get_sps(self):
        return self.sps

    def set_sps(self, sps):
        self.sps = sps
        self.set_rrc_taps(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0/float(self.sps), self.excess_bw, 11*self.sps*self.nfilts))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0, self.excess_bw, 11*self.sps*self.nfilts))
        self.pfb_arb_resampler_xxx_0.set_rate(self.sps)
        self.pfb_arb_resampler_xxx_0_0.set_rate(self.sps)

    def get_sigma2(self):
        return self.sigma2

    def set_sigma2(self, sigma2):
        self.sigma2 = sigma2
        self.set_sigma(np.sqrt(self.sigma2))

    def get_points_const(self):
        return self.points_const

    def set_points_const(self, points_const):
        self.points_const = points_const
        self.set_mod_avg(np.sum(np.abs(self.points_const))/len(self.points_const))
        self.set_pavg(np.sum(np.abs(self.points_const)**2)/len(self.points_const))

    def get_pconst0(self):
        return self.pconst0

    def set_pconst0(self, pconst0):
        self.pconst0 = pconst0

    def get_nfilts(self):
        return self.nfilts

    def set_nfilts(self, nfilts):
        self.nfilts = nfilts
        self.set_rrc_taps(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0/float(self.sps), self.excess_bw, 11*self.sps*self.nfilts))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0, self.excess_bw, 11*self.sps*self.nfilts))

    def get_excess_bw(self):
        return self.excess_bw

    def set_excess_bw(self, excess_bw):
        self.excess_bw = excess_bw
        self.set_rrc_taps(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0/float(self.sps), self.excess_bw, 11*self.sps*self.nfilts))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0, self.excess_bw, 11*self.sps*self.nfilts))

    def get_timing_loop_bw(self):
        return self.timing_loop_bw

    def set_timing_loop_bw(self, timing_loop_bw):
        self.timing_loop_bw = timing_loop_bw

    def get_t0(self):
        return self.t0

    def set_t0(self, t0):
        self.t0 = t0

    def get_sigma(self):
        return self.sigma

    def set_sigma(self, sigma):
        self.sigma = sigma

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.qtgui_sink_x_0.set_frequency_range(0, self.samp_rate)
        self.uhd_usrp_sink_0_0.set_samp_rate(self.samp_rate)
        self.uhd_usrp_source_0_0.set_samp_rate(self.samp_rate)

    def get_rrc_taps_tx(self):
        return self.rrc_taps_tx

    def set_rrc_taps_tx(self, rrc_taps_tx):
        self.rrc_taps_tx = rrc_taps_tx
        self.pfb_arb_resampler_xxx_0.set_taps(self.rrc_taps_tx)
        self.pfb_arb_resampler_xxx_0_0.set_taps(self.rrc_taps_tx)

    def get_rrc_taps(self):
        return self.rrc_taps

    def set_rrc_taps(self, rrc_taps):
        self.rrc_taps = rrc_taps

    def get_phase_bw(self):
        return self.phase_bw

    def set_phase_bw(self, phase_bw):
        self.phase_bw = phase_bw

    def get_pavg(self):
        return self.pavg

    def set_pavg(self, pavg):
        self.pavg = pavg

    def get_noise_volt(self):
        return self.noise_volt

    def set_noise_volt(self, noise_volt):
        self.noise_volt = noise_volt

    def get_mod_avg(self):
        return self.mod_avg

    def set_mod_avg(self, mod_avg):
        self.mod_avg = mod_avg
        self.analog_agc_xx_0_0_0.set_reference(self.mod_avg*self.a)

    def get_hvh(self):
        return self.hvh

    def set_hvh(self, hvh):
        self.hvh = hvh

    def get_hhv(self):
        return self.hhv

    def set_hhv(self, hhv):
        self.hhv = hhv

    def get_gain_tx1(self):
        return self.gain_tx1

    def set_gain_tx1(self, gain_tx1):
        self.gain_tx1 = gain_tx1
        self.uhd_usrp_sink_0_0.set_gain(self.gain_tx1, 1)

    def get_gain_tx0(self):
        return self.gain_tx0

    def set_gain_tx0(self, gain_tx0):
        self.gain_tx0 = gain_tx0
        self.uhd_usrp_sink_0_0.set_gain(self.gain_tx0, 0)

    def get_gain_rx(self):
        return self.gain_rx

    def set_gain_rx(self, gain_rx):
        self.gain_rx = gain_rx
        self.uhd_usrp_source_0_0.set_gain(self.gain_rx, 0)

    def get_freqtx(self):
        return self.freqtx

    def set_freqtx(self, freqtx):
        self.freqtx = freqtx
        self.uhd_usrp_sink_0_0.set_center_freq(self.freqtx, 0)
        self.uhd_usrp_sink_0_0.set_center_freq(self.freqtx, 1)

    def get_freqrx(self):
        return self.freqrx

    def set_freqrx(self, freqrx):
        self.freqrx = freqrx
        self.uhd_usrp_source_0_0.set_center_freq(self.freqrx, 0)

    def get_eq_gain(self):
        return self.eq_gain

    def set_eq_gain(self, eq_gain):
        self.eq_gain = eq_gain

    def get_dispersion(self):
        return self.dispersion

    def set_dispersion(self, dispersion):
        self.dispersion = dispersion

    def get_d2(self):
        return self.d2

    def set_d2(self, d2):
        self.d2 = d2

    def get_const0(self):
        return self.const0

    def set_const0(self, const0):
        self.const0 = const0

    def get_const(self):
        return self.const

    def set_const(self, const):
        self.const = const

    def get_arity(self):
        return self.arity

    def set_arity(self, arity):
        self.arity = arity

    def get_a(self):
        return self.a

    def set_a(self, a):
        self.a = a
        self.analog_agc_xx_0_0_0.set_reference(self.mod_avg*self.a)

    def get_Lp(self):
        return self.Lp

    def set_Lp(self, Lp):
        self.Lp = Lp
        self.blocks_stream_to_tagged_stream_0.set_packet_len(self.Lp)
        self.blocks_stream_to_tagged_stream_0.set_packet_len_pmt(self.Lp)
        self.blocks_stream_to_tagged_stream_0_0.set_packet_len(self.Lp)
        self.blocks_stream_to_tagged_stream_0_0.set_packet_len_pmt(self.Lp)
        self.blocks_stream_to_tagged_stream_0_0_0.set_packet_len(self.Lp)
        self.blocks_stream_to_tagged_stream_0_0_0.set_packet_len_pmt(self.Lp)
        self.blocks_vector_source_x_1.set_data([225,90,232,147,0,self.Lp+4,0,self.Lp+4], [])
        self.blocks_vector_source_x_1_0.set_data([225,90,232,147,0,self.Lp+4,0,self.Lp+4], [])
        self.blocks_vector_source_x_1_0_0.set_data([24, 226, 158, 69,0,self.Lp+4,0,self.Lp+4], [])




def main(top_block_cls=Conf2_H, options=None):

    if StrictVersion("4.5.0") <= StrictVersion(Qt.qVersion()) < StrictVersion("5.0.0"):
        style = gr.prefs().get_string('qtgui', 'style', 'raster')
        Qt.QApplication.setGraphicsSystem(style)
    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
