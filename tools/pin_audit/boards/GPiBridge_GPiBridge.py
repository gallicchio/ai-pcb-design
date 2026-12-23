"""Pin audit config: GPiBridge rev A (the full board, SN75160B + SN75161B), GPiBridge.

Netlist: hardware/checks/netlist.net, exported 2026-10-06T21:42:29, one second after GPiBridge.kicad_sch
(21:42:28); both committed in e9c8bba "GPiBridge and GPiBridge Lite rev A: ordered", and nothing under hardware/
has changed since (git log -- hardware/).  So it is the ordered revision.

Data sheets: GPiBridge/datasheets/txt/ (DS = that directory).
Pairs here are traced function by function at each chip (no PASSTHRU through the transceivers), so a bus line that
reached the right GPIO through the wrong SN75161B channel would fail.  GPiBridge_GPiBridge_e2e.py traces the same
lines contact to GPIO through the transceivers' channel pairing.
"""
import os

DS = 'GPiBridge/datasheets/txt/'
NETLIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'GPiBridge', 'hardware', 'checks', 'netlist.net')

RP = 'rp2350-datasheet.txt'
# ---- rails, each derived from its source -------------------------------------------------------------------------
RAILS = {
    'GND': (0.0, 0.0),
    # USB-C receptacle J1, sink with 5.1 k Rd on CC1/CC2 (R4, R5): default USB power.  USB 2.0 section 7.2.1: a host or
    # self-powered hub port gives 4.75-5.25 V at its connector.  MEMORY (not checked against the spec): the USB spec is
    # not on disk.  Cable drop and a bus-powered hub (4.40 V) are below this; Type-C vSafe5V allows 5.5 V above it.
    'VBUS': (4.75, 5.25),
    # U4 XC6206P332MR (fixed 3.3 V, the "2" = +/-2 % grade, DS XC6206 line 555): VOUT(E) 3.234-3.366 V at 30 mA
    # (line 244); load regulation <= 60 mV over 1-100 mA (line 243), ~20 mV for this board's 30-60 mA; line regulation
    # <= 0.25 %/V (line 172) x ~1 V = 8 mV.  So 3.21-3.37 V.  Measured on A1 (BRINGUP_LOG.md line 58): "about 3.24 V".
    '+3V3': (3.21, 3.37),
    # U1's VREG_AVDD, fed from +3V3 through R3 = 33 ohm (C9 4.7 uF): VREG_AVDD draws ~200 uA (hardware-design-with-
    # rp2350.txt line 301), so 0-7 mV below +3V3.  The engine inherits only through <= 10 ohm, hence listed here.
    'Net-(U1-VREG_AVDD)': (3.20, 3.37),
    # U1's own core regulator (VREG_LX -> L1 3.3 uH -> +1V1, VREG_FB on +1V1): its default 1.1 V, +/-3 % in normal mode
    # (rp2350-datasheet.txt line 87035, "voltage deviation -3 +3 % of selected output voltage").
    '+1V1': (1.067, 1.133),
    # the core regulator's switch node: swings 0 .. VREG_VIN (+3V3).
    'Net-(U1-VREG_LX)': (0.0, 3.37),
    # Q1 AO3401A high-side switch from VBUS: RDS(ON) < 60 mOhm at VGS = -4.5 V (AO3401A_C15127.txt line 12; Q2 pulls
    # the gate to VBUS x 4.7k/104.7k, i.e. VGS ~ -4.8 V) x at most 2 x 110 mA (both transceivers' ICC max, drivers low,
    # sn75160b.txt line ~291) + 2 mA for D2 = 13 mV drop.  So VBUS - 0.013 .. VBUS.
    '+5V_GPIB': (4.737, 5.25),
}

_RP_TAB = {
    # RP2350 datasheet: pin numbers from Table 1679 "Power supply pins" (QFN-60 column) and the QFN-60 pinout figure;
    # ranges from Table 1688 "Power Supply Specifications" (recommended, min/max).
    '1':  ('IOVDD', 1.62, 3.63, RP + ':1012 "IOVDD   1" (QFN-60 figure; Table 1679 line 86633 omits pin 1 and lists 54, '
                                'a slip: 54 is QSPI_IOVDD) ; :86985 "IOVDD Digital IO 1.62 1.8 / 3.3 3.63 V"'),
    '11': ('IOVDD', 1.62, 3.63, RP + ':86633 "IOVDD 11, 20, 30, 38, 45, 54" ; :86985 "IOVDD Digital IO 1.62 ... 3.63 V"'),
    '20': ('IOVDD', 1.62, 3.63, RP + ':86633 "IOVDD 11, 20, 30, 38, 45, 54" ; :86985 "1.62 ... 3.63"'),
    '30': ('IOVDD', 1.62, 3.63, RP + ':86633 "IOVDD 11, 20, 30, 38, 45, 54" ; :86985 "1.62 ... 3.63"'),
    '38': ('IOVDD', 1.62, 3.63, RP + ':86633 "IOVDD 11, 20, 30, 38, 45, 54" ; :86985 "1.62 ... 3.63"'),
    '45': ('IOVDD', 1.62, 3.63, RP + ':86633 "IOVDD 11, 20, 30, 38, 45, 54" ; :86985 "1.62 ... 3.63"'),
    '6':  ('DVDD', 1.05, 1.16, RP + ':86632 "DVDD 6, 23, 39" ; :87001 "DVDD Digital core 1.05 1.1 1.16 V"'),
    '23': ('DVDD', 1.05, 1.16, RP + ':86632 "DVDD 6, 23, 39" ; :87001 "DVDD Digital core 1.05 1.1 1.16 V"'),
    '39': ('DVDD', 1.05, 1.16, RP + ':86632 "DVDD 6, 23, 39" ; :87001 "DVDD Digital core 1.05 1.1 1.16 V"'),
    '44': ('ADC_AVDD', 1.62, 3.63, RP + ':86636 "ADC_AVDD 44" ; :87006 "ADC_AVDD ADC 1.62 3.3 3.63 V"'),
    '46': ('VREG_AVDD', 3.135, 3.63, RP + ':86637 "VREG_AVDD 46" ; :87003 "VREG_AVDD Voltage regulator 3.135 3.3 3.63 V"'),
    '47': ('VREG_PGND', 0, 0, RP + ':86639 "VREG_PGND 47 ... Voltage regulator ground"'),
    '48': ('VREG_LX', 0, 5.5, RP + ':86640 "VREG_LX 48 ... switching output (connect to inductor)"; swings 0..VREG_VIN, '
                              'whose max is 5.5 (:87002)'),
    '49': ('VREG_VIN', 2.7, 5.5, RP + ':86642 "VREG_VIN 49" ; :87002 "VREG_VIN Voltage regulator 2.7 3.3 5.5 V"'),
    '50': ('VREG_FB', 0.55, 3.3, RP + ':86654 "VREG_FB 50" ; :1225 "connect to filtered VREG output (e.g. to DVDD" ; '
                                 ':87029 "VOUT (normal mode) regulated output 0.55 1.1 3.3 V"'),
    '53': ('USB_OTP_VDD', 3.135, 3.63, RP + ':86635 "USB_OTP_VDD 53" ; :87004 "USB_OTP_VDD USB PHY & OTP 3.135 3.3 3.63 V"'),
    '54': ('QSPI_IOVDD', 2.97, 3.63, RP + ':86634 "QSPI_IOVDD 54" ; :86988 "QSPI_IOVDD Digital IO 2.97 3.3 3.63 V" '
                                     '"(RP2354 only)" (internal 3.3 V flash)'),
    '61': ('GND', 0, 0, RP + ':86656 "GND - - Ground connection via central exposed pad" (KiCad pad 61)'),
}

PARTS = {
    'RP2354A': _RP_TAB,
    'SN75160B': {
        '20': ('VCC', 4.75, 5.25, 'sn75160b.txt:11 "TE 1 20 VCC" ; :227 "Supply voltage, VCC 4.75 5 5.25 V"'),
        '10': ('GND', 0, 0, 'sn75160b.txt:33-36 pin figure "GND ... 10" (DW package, top view)'),
    },
    'SN75161B': {
        '20': ('VCC', 4.75, 5.25, 'sn75161b.txt:9 "TE 1 20 VCC" ; :370 "Supply voltage, VCC 4.75 5 5.25 V"'),
        '10': ('GND', 0, 0, 'sn75161b.txt:27 "GND 10 11 DC"'),
    },
    'XC6206 3.3V': {
        '3': ('VIN', 1.8, 6.0, 'XC6206P332MR_C5446.txt:75 "SOT-23 3 ... VIN Power Input" ; :175 "Input Voltage VIN 1.8 - 6.0 V"'),
        '2': ('VOUT', 3.21, 3.37, 'XC6206P332MR_C5446.txt:76 "SOT-23 2 ... VOUT Output" ; :244 "3.3 3.234 3.366" '
                                  '(+/-2 %), widened by load/line regulation (:243 60 mV, :172 0.25 %/V): it makes +3V3'),
        '1': ('VSS', 0, 0, 'XC6206P332MR_C5446.txt:74 "SOT-23 1 ... VSS Ground"'),
    },
}

NOT_IC = set()
PASSTHRU = {}

# ---- pairs: connector to chip, by pin function -------------------------------------------------------------------
# USB: J1 (HRO TYPE-C-31-M-12, USB-C pin names A6/B6 = D+, A7/B7 = D-) through R2/R1 27 ohm to U1 USB_DP (52) /
# USB_DM (51) (rp2350-datasheet.txt:86615-86620, Table 1678 "USB_DP 52", "USB_DM 51").
PAIRS = [
    ('USB D+ (A6)', ('J1', 'A6'), ('U1', r'^USB_DP_52$'), ('U1', r'^USB_DM')),
    ('USB D+ (B6)', ('J1', 'B6'), ('U1', r'^USB_DP_52$'), ('U1', r'^USB_DM')),
    ('USB D- (A7)', ('J1', 'A7'), ('U1', r'^USB_DM_51$'), ('U1', r'^USB_DP')),
    ('USB D- (B7)', ('J1', 'B7'), ('U1', r'^USB_DM_51$'), ('U1', r'^USB_DP')),
]
# GPIB: each IEEE-488 contact (IEEE 488.1 contact assignment, as on https://en.wikipedia.org/wiki/IEEE-488, fetched
# 2026-11-16: 1-4 DIO1-4, 5 EOI, 6 DAV, 7 NRFD, 8 NDAC, 9 IFC, 10 SRQ, 11 ATN, 12 SHIELD, 13-16 DIO5-8, 17 REN,
# 18-24 GND) must land on the transceiver's bus pin of the same function, and the GPIO the firmware uses for that
# line (gen/pins.py GPIO table) on the same channel's terminal pin.
# SN75160B channel c: bus Bc = pin c+1, terminal Dc = pin 20-c (sn75160b.txt:11-37 pin figure); data channels are
# interchangeable, so a DIO line may use any channel provided Bc and Dc carry the same line.
# SN75161B: bus 2 REN, 3 IFC, 4 NDAC, 5 NRFD, 6 DAV, 7 EOI, 8 ATN, 9 SRQ; terminal 19 REN, 18 IFC, 17 NDAC,
# 16 NRFD, 15 DAV, 14 EOI, 13 ATN, 12 SRQ; 11 DC, 1 TE (sn75161b.txt:9-27).  The function matters: DC steers ATN,
# SRQ, REN, IFC and TE steers EOI, DAV, NDAC, NRFD (function table, sn75161b.txt:~95-110).
# RP2350 GPIO pin numbers: Table 1674 (rp2350-datasheet.txt:86491-86516).
_DIO = {  # line: (contact, SN75160B channel used, GPIO)
    'DIO1': (1, 4, 4), 'DIO2': (2, 3, 5), 'DIO3': (3, 2, 6), 'DIO4': (4, 1, 7),
    'DIO5': (13, 8, 0), 'DIO6': (14, 7, 1), 'DIO7': (15, 6, 2), 'DIO8': (16, 5, 3),
}
_RP_PIN = {0: 2, 1: 3, 2: 4, 3: 5, 4: 7, 5: 8, 6: 9, 7: 10, 8: 12, 9: 13, 10: 14, 11: 15, 12: 16, 13: 17, 14: 18,
           15: 19, 16: 27, 17: 28, 19: 31, 20: 32, 21: 33, 22: 34, 23: 35, 24: 36, 25: 37}   # Table 1674
for line, (contact, ch, gp) in _DIO.items():
    PAIRS.append(('%s contact %d -> U2 B%d' % (line, contact, ch), ('J2', str(contact)),
                  ('U2', r'^B%d_%d$' % (ch, ch + 1)), ('U3', r'.')))
    PAIRS.append(('%s GPIO%d -> U2 D%d' % (line, gp, ch), ('U1', str(_RP_PIN[gp])),
                  ('U2', r'^D%d_%d$' % (ch, 20 - ch)), ('U3', r'.')))
_CTL = {  # line: (contact, SN75161B bus pin, terminal pin, GPIO)
    'EOI': (5, 7, 14, 8), 'DAV': (6, 6, 15, 9), 'NRFD': (7, 5, 16, 10), 'NDAC': (8, 4, 17, 11),
    'IFC': (9, 3, 18, 12), 'SRQ': (10, 9, 12, 15), 'ATN': (11, 8, 13, 14), 'REN': (17, 2, 19, 13),
}
for line, (contact, bus, term, gp) in _CTL.items():
    PAIRS.append(('%s contact %d -> U3 %s bus' % (line, contact, line), ('J2', str(contact)),
                  ('U3', r'^%s_%d$' % (line, bus)), ('U2', r'.')))
    PAIRS.append(('%s GPIO%d -> U3 %s terminal' % (line, gp, line), ('U1', str(_RP_PIN[gp])),
                  ('U3', r'^%s_%d$' % (line, term)), ('U2', r'.')))
# the transceivers' control inputs, by function, from the GPIOs gen/pins.py gives them
PAIRS += [
    ('SN75160B TE <- GPIO24 TE_DATA', ('U1', '36'), ('U2', r'^TE_1$'), ('U3', r'.')),
    ('SN75160B PE <- GPIO20 PE', ('U1', '32'), ('U2', r'^PE_11$'), ('U3', r'.')),
    ('SN75161B TE <- GPIO25 TE_CTRL', ('U1', '37'), ('U3', r'^TE_1$'), ('U2', r'.')),
    ('SN75161B DC <- GPIO19 DC', ('U1', '31'), ('U3', r'^DC_11$'), ('U2', r'.')),
    # the debug connectors (Raspberry Pi 3-pin debug connector spec, debug-connector-specification.txt:34-36:
    # "1 RX ... SC", "3 TX ... SD"; RX/TX from the target's side, :26-28) through 100 ohm
    ('SWD SC (J3.1) -> SWCLK', ('J3', '1'), ('U1', r'^SWCLK_24$'), ('U1', r'SWDIO')),
    ('SWD SD (J3.3) -> SWDIO', ('J3', '3'), ('U1', r'^SWDIO_25$'), ('U1', r'SWCLK')),
    # UART0: GPIO16 = UART0 TX, GPIO17 = UART0 RX (rp2350-datasheet.txt:1306, :1309, function F2)
    ('UART RX (J4.1, into target) -> GPIO17', ('J4', '1'), ('U1', r'^GPIO17_28$'), ('U1', r'^GPIO16')),
    ('UART TX (J4.3, out of target) -> GPIO16', ('J4', '3'), ('U1', r'^GPIO16_27$'), ('U1', r'^GPIO17')),
    # crystal: Y1 pin 1 to XIN (21), pin 3 through R6 1 k to XOUT (22) (Table 1676, :86650ff "XIN 21", "XOUT 22")
    ('crystal Y1.1 -> XIN', ('Y1', '1'), ('U1', r'^XIN_21$'), ('U1', r'^XOUT')),
    ('crystal Y1.3 -> XOUT', ('Y1', '3'), ('U1', r'^XOUT_22$'), ('U1', r'^XIN')),
]
