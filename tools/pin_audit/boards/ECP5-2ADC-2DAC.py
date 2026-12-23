"""pin_audit.py config for ECP5-2ADC-2DAC rev A (the ordered build, netlist of 2026-10-10, the same commit as the
schematics).

The tables live in the project, ECP5-2ADC-2DAC/tools/pin_tables.py, and are imported here unchanged except:
'if-tied:' entries (an op-amp input checked only where it is tied to a rail) are dropped, since this engine checks
every listed pin.  The project's own scripts, tools/check_power_pins.py and tools/check_pairs.py, run the same
tables plus four checks this engine does not have:
  - op-amp supply spans;
  - which pins an internal regulator's output may feed;
  - the RTL8211F's I/O-voltage straps;
  - chip-to-FPGA lines against the LPF, the analog chains' signs, and logic levels.
The results are in ECP5-2ADC-2DAC/bringup/PIN_AUDIT.md.

    python3 tools/pin_audit/pin_audit.py tools/pin_audit/boards/ECP5-2ADC-2DAC.py -v
"""
import os
import sys

_PROJECT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'ECP5-2ADC-2DAC')
sys.path.insert(0, os.path.join(_PROJECT, 'tools'))
import pin_tables as _T              # noqa: E402

NETLIST = os.path.abspath(os.path.join(_PROJECT, 'build', 'netlist.net'))
RAILS = dict(_T.RAILS)
PARTS = {value: {pin: e for pin, e in table.items() if not e[0].startswith('if-tied:')} for value, table in _T.PARTS.items()}
PASSTHRU = dict(_T.PASSTHRU)
SERIES_C = set(_T.SERIES_C)
PAIRS = list(_T.PAIRS)
NOT_IC = set()
