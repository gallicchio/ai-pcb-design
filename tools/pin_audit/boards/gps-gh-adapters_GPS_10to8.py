"""Pin audit config: gps-gh-adapters, HOLYBRO 10 TO CUBE 8 (GPS_10to8) rev A, gps-gh-adapters.

Netlist: hardware/GPS_10to8/checks/netlist.net, exported 2026-10-09T14:45:58, after GPS_10to8.kicad_sch (14:45:56);
both committed in 7f5dd26 "Ready to upload", tagged revA, nothing under hardware/ changed since.  The ordered revision.

The board's only IC is U1 XC6206P332MR.  Data sheets: gps-gh-adapters/datasheets/txt/.
Port pinouts, by number (the signal names in the netlist are the generator's own, so they are matched by pin number):
  10-pin "Full GPS plus Safety Switch Port", DS-009_Pixhawk_Connector_Standard.txt:124-152: 1 VCC +5V, 2 TX (OUT),
    3 RX (IN), 4 I2C1 SCL, 5 I2C1 SDA, 6 SAFETY SWITCH IN, 7 SAFETY LED, 8 VDD_3V3, 9 BUZZER, 10 GND.
  8-pin Cube GPS1 (P107, JST_GH_V8), ProfiCNC_The-Cube_CarrierBoard_REV_C_Schematic_Prints.txt:~818-892: 1
    VDD_5V_PERIPH, 2 SERIAL3_TX, 3 SERIAL3_RX, 4 I2C_1_SCL, 5 I2C_1_SDA, 6 SAFETY, 7 IO-LED_SAFET_PROT, 8 GND.
  TX/RX are named from the flight controller's side on both.
"""
import os

DSX = 'XC6206P332MR_C5446.txt'
NETLIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'gps-gh-adapters', 'hardware', 'GPS_10to8', 'checks', 'netlist.net')

RAILS = {
    'GND': (0.0, 0.0),
    # the flight controller's GPS-port supply: DS-009 line 131 "1 (red) VCC +5V".  Tolerance: MEMORY (not checked
    # against a data sheet): a Pixhawk/Cube peripheral 5 V rail is 5 V +/-10 %; on USB power alone it can sit nearer 4.6 V.
    '+5V': (4.5, 5.5),
    # U1 XC6206P332MR: VOUT(E) 3.234-3.366 V at 30 mA (XC6206 line 244, +/-2 % grade); this board draws a few mA
    # (the GPS's safety switch and LED on pin 8), so up to ~18 mV higher by the load regulation (line 243, 60 mV max
    # over 1-100 mA): 3.21-3.39 V.
    '+3V3_LDO': (3.21, 3.39),
}
# /VDD_3V3 (10-pin pin 8) = +3V3_LDO through D1 B5819W (anode on +3V3_LDO, cathode on /VDD_3V3).  The data sheet gives
# VF only at 1 A (B5819W_C8598.txt:57-58, "B5819W IF=1A 0.6"); at the few mA here it is typically 0.15-0.3 V, so
# /VDD_3V3 ~ 3.0-3.2 V (the README says "about 3.05 V"), bounded below by 3.21 - 0.6 = 2.61 V.  It feeds no IC on this
# board, so it is not in RAILS (the pair walker stops at rails).

PARTS = {
    'XC6206 3.3V': {
        '3': ('VIN', 1.8, 6.0, DSX + ':75 "SOT-23 3 ... VIN Power Input" ; :175 "Input Voltage VIN 1.8 - 6.0 V"'),
        '2': ('VOUT', 3.21, 3.39, DSX + ':76 "SOT-23 2 ... VOUT Output" ; :244 "3.3 3.234 3.366" (+/-2 %) with load '
                                  'regulation (:243, 60 mV over 1-100 mA): the rail it makes'),
        '1': ('VSS', 0, 0, DSX + ':74 "SOT-23 1 ... VSS Ground"'),
    },
}

# ---- every signal, 10-pin GPS port (J1) to the Cube's 8-pin GPS1 (J2), by pin number -------------------------------
_SIG = {'TX': 2, 'RX': 3, 'SCL': 4, 'SDA': 5, 'SAFETY_SW': 6, 'SAFETY_LED': 7}
PAIRS = []
for name, p in _SIG.items():
    PAIRS.append(('%s: 10-pin %d -> 8-pin %d' % (name, p, p), ('J1', str(p)), ('J2', r'_%d$' % p),
                  ('J2', r'_(?!%d$)\d+$' % p)))   # any other numbered pin of J2 (KiCad 10 suffixes the pin number)
