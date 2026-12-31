# Tools that worked

A catalog of scripts that did a job on a real board, with a pointer to the best copy of each.
The code stays in the board repositories: an agent starting a board copies what fits, adapts
it, and is free to write something better. Nothing here is obligatory. The catalog was made on
2026-12-22 by reading the repositories, not by running them: try a tool before trusting it.

Paths are written `Repository/path/file.py`. The repositories are expected to be cloned beside
this one; all those cited are public at `https://github.com/gallicchio/<Repository>`. The boards are
described in [../boards/README.md](../boards/README.md). When a board improves a tool, move its
pointer here and say what improved ([MAINTAINING.md](../MAINTAINING.md)).

**"Proven by"**, strongest first:

- **works**: it made, checked or brought up a board that was ordered and works.
- **ordered**: it ran in the build of a board that was ordered and is not yet tested.
- **gate**: it gates the build or release of a board not yet ordered. "Fault planted" means it
  was seen to fail on a fault put there to test it.
- **written**: no board behind it. One with a self-test outranks one never seen to run.

**"Bound to its board?"** *generic* runs on any board; *tables* is a generic engine with
per-board tables; *specific* was written for one board, so copy the method.

In the tables TXR is DroneChirp-TXR, FMC is CostasLink-FMC, Z2 is CostasLink-PYNQ-Z2,
OWL is OWLternatingCurrent, AMOD is AMOD-and-RFMOD, GPSDO is GPSDO-PYNQ-Z2, and RC2.1 and RC3
are TXR's release candidates.

## Where to start

- **Two lineages.** *S*: `make.py` and `scripts/`, hand-planned copper, the silkscreen is the
  schematic: ai_unleashes_chaos, op-amp-pcb, motor-pid, AMOD-and-RFMOD, earth-nmr-pcb (the
  newest copies of several scripts). *G*: `build.py` with `gen/`, `tools/` and `mfg/`, planned
  copper plus a grid router: ECP5-2ADC-2DAC, GPiBridge, OWLternatingCurrent, gps-gh-adapters,
  and the same directories and file names in CostasLink-PYNQ-Z2, CostasLink-FMC,
  DroneChirp-TXR (no `build.py`) and DroneChirp-ECP5. GPSDO-PYNQ-Z2 is a line of its own.
- **Smallest complete project to copy:** `gps-gh-adapters` (G: 25 scripts, two boards, one
  build). For a board whose silkscreen is its schematic: `op-amp-pcb`, built and working.
- **Fullest release chain:** `CostasLink-PYNQ-Z2/mfg/make_release.py` is one script, and its
  boards were ordered and work. `OWLternatingCurrent/mfg/make_release.py` refuses the most.
  `DroneChirp-TXR/mfg/` adds JLCPCB's preview computed and a planted fault for every gate; it
  has not yet made an order.
- **Best bring-up bench with a simulated board:** `GPiBridge/bringup/` with `firmware/test/`
  (the firmware compiled for the host as a board on a pseudo-terminal; three boards up). For an
  FPGA: `ECP5-2ADC-2DAC/bringup/`, whose `--sim` is the RTL in iverilog plus fake instruments
  with faults, with a written list of what that dry run does not prove.
- **Best checks:** `DroneChirp-TXR/tools/` and `tools/rc3/` (a planted fault for every gate),
  `CostasLink-FMC/tools/final_checks.py`, and the pin audit that lives here.
- **DroneChirp-TXR and DroneChirp-ECP5:** the files both have under `tools/`, `mfg/` and
  `sim/` are byte-identical, but for a few per-board ones. Rows cite TXR. `gen/`, `mech/`,
  `firmware/` and the routing scripts differ.
- **Split between repositories, and needing a merge:**
  - `kisch.py`: FMC's (2026-12-10) adds sheet pins; meteor-passive-radar's (12-15,
    private) has a mirrored-field fix; neither has both.
  - `footprint_check.py`: TXR (12-18), FMC (12-08) and GPiBridge (11-21, adds slots) have
    not been compared with each other.
  - `jlc_rotation.py`: one method, but each copy's correction table holds its own board's
    parts (FMC, TXR, OWL; GPSDO's are in `mfg/parts_map.py`).
  - The grid router: GPiBridge's is behind working boards; TXR's closed six layers; FMC's
    reads its layers from `stack.py` and has a self-test; DroneChirp-ECP5's larger copy
    (eight layers, a BGA) has closed no board.

## Generators

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| KiCad finder | Finds KiCad 10 and a pcbnew Python; rejects KiCad 9 and empty library folders | `earth-nmr-pcb/scripts/kienv.py` | generic | works. G repos share a 99-line `tools/kienv.py` |
| schematic writer (G) | Junctions that split wires, stable UUIDs; fails on an accidental touch | `CostasLink-FMC/tools/kisch.py` (split, see above) | generic | works: Z2, GPiBridge |
| sheet builder (S) | The other S repos' `selftest_rotation.py` proves its pin transform | `AMOD-and-RFMOD/scripts/schlib.py` | generic | works: the built S boards |
| circuit as a model | Pins typed with supplies and limits; rules on every pin and net in 8 power states; 12 wired faults must each trip one; KiCad's netlist compared pin by pin | `CostasLink-FMC/gen/model.py` | engine generic | gate: caught a rail that followed VADJ under live inputs |
| part definitions | Each citation found on its datasheet line; pins and limits against a second witness | `CostasLink-FMC/tools/compare_parts.py` | generic | gate: FMC |
| one table per fact | Parts with LCSC codes, datasheet pins with supply ranges, order settings. GPSDO's `gen/jlc.py`: project rules never looser than JLCPCB's | `DroneChirp-TXR/gen/parts.py`, `pintables.py`, `board_info.py` | tables | gate: TXR. DroneChirp-ECP5 overlays them (`gen/*_board.py`) |
| library vendoring | Copies every symbol, footprint and 3D model into `hardware/lib/` | `GPiBridge/gen/library.py` | tables | works |
| tile model, fab footprints | A circuit declared once: netlist, drawing, layout. `gen_footprints.py` draws footprints from JLCPCB's land pattern of the exact part | `AMOD-and-RFMOD/scripts/tiles.py` | tables | ordered: nine boards |
| silkscreen-is-schematic board | Every wire as copper and as silkscreen; no autorouter | `earth-nmr-pcb/scripts/gen_pcb.py` | specific | works: earlier copies made op-amp-pcb, motor-pid |
| board writer, grid router | pcbnew: copper planned from pads, then a grid A* router; byte-stable; DRC exclusions carry reasons | `GPiBridge/gen/board.py` | tables; router generic | works: two variants |
| the same, six layers | Pours, RF lines and fan-outs first, then a 0.1 mm A* with rip-up; `--rework SRC --rip` re-routes named nets and puts the rest back | `DroneChirp-TXR/gen/board.py` | tables; `routes.py` specific | gate: closed RC2.1 and RC3 (995 parts) |
| coupled pairs | Pair router; lanes from JSON boxes; legs matched in delay, not length | `DroneChirp-TXR/gen/pairs.py`, `lanes.py`, `tune.py` | tables | gate: RC3's skew gate passes |
| last copper pass | By KiCad's own connectivity: joins near misses, drops stubs, narrows to clear, adds return vias | `DroneChirp-TXR/gen/tidy.py`, `drcfix.py`, `stitch.py` | tables | gate: RC3. FMC's `gen/tidy.py` is generic |
| repair after the router | Routes one net on a finished board at 0.05 mm, or says which layer walls it in. `post_fixups.py`: silk, paste, rail pours, widths | `CostasLink-FMC/tools/one_net.py`; `ECP5-white-rabbit/tools/onenet.py` (C++ A* over three layers, about a second a net; may lift slow neighbours and lay them again; works on a dump of the built board) | generic | gate: made FMC's release board; the other finished ECP5-white-rabbit after its router |
| placement | Parts placed by walking RF chains, plus hand anchors; `--check` | `DroneChirp-TXR/gen/placement.py` | specific | gate: TXR. FMC's legalizer has thrown parts far |
| BGA escape, pin swap | Escape by ring, buses as non-crossing rivers, balls assigned from the board; proved by placing and routing a pin-plan design | `ECP5-2ADC-2DAC/pcb/river.py`, `escape.py`, `pinswap.py` | specific | works. `DroneChirp-ECP5/gen/bga.py` plans via-in-pad ball by ball: unrouted |
| tiled board | One tile stamped 13 times by coordinates, a 0.5 mm maze router; byte-identical reruns | `GPSDO-PYNQ-Z2/pcb/build_pcb.py` | specific; `maze` generic | works: two orders |
| late pin assignment | Pins chosen from the placed board: ring matching, annealing within function classes | `OWLternatingCurrent/gen/assign.py` | tables | works. Z2's `gen/pin_swap.py` does connector pins |
| panel, coils | Frame, slots, auto-found tabs, mouse bites, fiducials. `coils.py`: multi-layer spirals as net-tie footprints | `OWLternatingCurrent/gen/panel.py` | tables | works |
| silkscreen | Text placed only where free; a label with no place fails the build. Z2's `gen/silk_jacks.py` labels jacks and checks the written board | `gps-gh-adapters/gen/silk.py` | generic | ordered. Largest: `DroneChirp-TXR/gen/silk.py` |
| pin-1 marks | From pad symmetry: can a part be fitted turned, and does its mark survive on the silk | `CostasLink-FMC/gen/pin_marks.py` | generic | gate: found 67 of 80 marks covered |

## Schematic checks

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| ERC and netlist | ERC at every severity; netlist exported with a relative source path | `GPiBridge/tools/sch_check.py` | generic | works: 49 lines, in every G repo |
| text on the sheet | Text over text or wires, or off the sheet. FMC's `tools/sch_text_check.py` asks it of the plotted PDF | `earth-nmr-pcb/scripts/check_schematic.py` | generic | works: a gate in the S repos |
| the circuit written twice | Netlist against a second statement of the circuit; sees joins that ERC passes | `earth-nmr-pcb/scripts/check_circuit.py` | specific (AMOD's: tables) | works: a gate in 5 S repos |
| a redraw changed nothing | Two netlists compared by groups of pins (KiCad's automatic names do not count); two gerber folders by what they draw | `HertzToHeart/tools/netlist_diff.py`, `gerber_diff.py` | generic | works: 210 parts, 15 files |
| what ERC passes | A pin off its wire, a part shorted or half-connected, a net swallowed by a rail, a chip without power, two drivers | `GPSDO-PYNQ-Z2/gen/check_netlist.py`, `check_paths.py` | generic | works: two orders |
| net check | One-pin nets, named paths walked hop by hop, pads with no net, FPGA balls against the plan | `DroneChirp-TXR/tools/net_check.py` + config | tables | gate: fault planted. Smaller ones: Z2, OWL (works) |
| same circuit after a redraw | Netlist compared with a baseline; a frozen netlist with its diff | `DroneChirp-TXR/tools/netlist_same.py`, `netlist_freeze.py` | generic | gate: both DroneChirp boards |
| house rules, measured | 19 rules on a netlist, placement or board: decoupling distance, jack DC path, resistor power, floating controls, fiducials | `DroneChirp-TXR/tools/rules_check.py` | tables | gate: found RC2.1's fix list |

## Board checks

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| run every gate | 33 steps; scans all output for FAIL, UNREACHED, OVER; exits 1. TXR's `tools/rc3/gates.sh` keeps a verdict apart from a tool error (exit 0, 1, 2) | `CostasLink-FMC/tools/final_checks.py` | step list | gate: FMC's release board |
| prove every gate | One real fault planted per release gate; the gate must fail and name it | `DroneChirp-TXR/mfg/gate_proofs.py` | tables | gate: 8 of 8 proved. FMC's `tools/gate_selftest.py` came after four gates measured nothing |
| DRC | KiCad DRC at every severity, with parity; `--placement` gates a planned board | `DroneChirp-TXR/tools/pcb_check.py` | generic | gate: fault planted. GPiBridge's lists reviewed exclusions apart (works) |
| layout rules on routed copper | 27 rules against limits; `--compare A B`; `checks_proof.py` plants one fault a rule | `DroneChirp-TXR/tools/rc3/checks.py` | specific | gate: every rule turned by its fault |
| nets in pieces, necks | KiCad's own count of nets in pieces; shorts at 0; narrow same-net joins found and widened | `DroneChirp-ECP5/tools/route_kicad_pieces.py`, `route_fix_necks.py` | generic | gate: each added after a miss |
| thin joins | Nets joined only by touching edges; `--weld` | `CostasLink-FMC/tools/thin_joins.py` | generic | gate: found 162 that DRC passed |
| parts near their pins | Bypass, feedback, switch-node and hot-loop parts within 5, 6, 4 and 1.5 mm | `CostasLink-FMC/tools/pin_distance.py` | generic | gate: found bypasses 15 to 20 mm off |
| vias in pads, mask dams | A via hole within 0.15 mm of an SMD pad, same net included. FMC's `tools/mask_dams.py`: a 0.10 mm dam between nets' pads. DroneChirp-ECP5's tool of the same name reads the plots and also asks 0.09 mm from an opening to other copper | `GPiBridge/tools/via_in_pad.py` | generic | gate: found about 10 |

## Pin, polarity and connector audits

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| power pins, pair polarity, rails, diodes | See "Tools that live here" below | `tools/pin_audit/` in this repository | tables | gate: TXR's copy, fault planted. About 50 boards audited |
| pairs as laid | Same layers and vias, 0.10 mm match, 60 % coupled; polarity from connector to chip | `CostasLink-FMC/tools/pair_check.py` | tables | gate: FMC, corrected 2026-12-16 |
| symbol pins, second source | Symbol pin names against EasyEDA's. `ai_unleashes_chaos/scripts/check_pinout.py` uses the datasheet and KiCad's library | `AMOD-and-RFMOD/scripts/check_pinouts.py` | generic | ordered: caught a wrong array pinout |
| connector orientation | Against the pads of an independent working board | `GPiBridge/tools/check_plug.py` | specific | works |
| FMC interface | One table makes `docs/INTERFACES.md` and an XDC per carrier; carrier maps from two sources compared; FRU EEPROM image | `CostasLink-FMC/gen/fmc_pins.py` | any FMC card | gate: FMC; no hardware |
| every path of a switch matrix | Reads the board file only: each route through each switch by pin, what every throw leads to, every control line from the shift registers; fails when one differs from the firmware's table | `BenchRF/tools/path_walk.py` | specific | gate: five planted faults caught; not built |

## SI, PI and RF checks

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| launches, fast vias | Measured in the plotted Gerbers: launches, the stripline reference, a ground via by every fast via | `DroneChirp-TXR/tools/launch_check.py` | tables | gate: fault planted. Z2's caught 1.8 mm antipads meant as 4 mm |
| RF detour | Routed length against the shortest tree: RF nets fail over 1.5x. Beside FMC's copy: `rf_width.py`, `ref_plane.py`, `ref_clear.py` | `DroneChirp-TXR/tools/detour_check.py` | generic | gate: fault planted; from faults measured on Z2 |
| pair and lane skew | Skew in ps as routed, at eps_eff corners; `--gate` | `DroneChirp-TXR/sim/pair_skew.py` | tables | gate: fault planted; RC3 0 over |
| power integrity | Copper dump; DC drop and current density; PDN impedance; ground-cavity modes at clock harmonics | `DroneChirp-TXR/sim/pi/` | tables | gate: RC3; closed-form self-test |
| rail resistance | Resistance to every supply pin; track current against IPC-2221 | `CostasLink-FMC/tools/rail_drop.py` | tables | gate: FMC; two faults found in the tool later |
| RF survey | RF rules measured on the board: detours, stubs, chokes, pour vias, CPW geometry. Flags only | `AMOD-and-RFMOD/scripts/rf_survey.py` | generic | ordered: run before the order |
| as-laid cascade of a switch matrix | From the routed copper: ground under and beside every RF line, leakage between routes that are on together, loss and match of every route; `gen/busplan.py --order` puts bus tracks in the order that leaks least | `BenchRF/sim/aslaid/cascade.py` | specific | gate: BenchRF; not measured |

## Manufacturing

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| release, one script | The whole package. Refuses on codes, stock, DRC, labels, simulated placement, machine paths | `CostasLink-PYNQ-Z2/mfg/make_release.py` | parts table | works: ordered 2026-10-17 |
| release, most refusals | Refuses also on a description that disagrees with the value, unfilled zones, stale DRC | `OWLternatingCurrent/mfg/make_release.py` | tables | works. GPiBridge's is newer |
| release, in parts | The gates first, then the package and notes that carry the open items | `DroneChirp-TXR/mfg/make_release.py` | tables | gate: RC2.1 and RC3, none uploaded |
| release that checks itself | Asserts its files agree (do-not-fit, BOM against CPL, Gerber set); exit 3 means draft. `annotate_bom.py`: price, stock, query time | `GPSDO-PYNQ-Z2/mfg/build_release.py` | tables | works: rev B ordered from it |
| CPL rotation | KiCad angle to CPL rotation: bottom mirror, then a per-part correction | `CostasLink-FMC/mfg/jlc_rotation.py` (split, see above) | tables | works: read on several ordered boards |
| rotation fit | Fits JLCPCB's land pattern at each quarter turn; checks the table and the datum | `earth-nmr-pcb/scripts/check_rotations.py` | tables | ordered: on AMOD found SOT-23s turned 180 |
| ordered part on our footprint | The ordered part's EasyEDA land pattern against our footprint: holes, pads, origin. Prints "?" and passes where JLCPCB has no drawing: add the next row | `DroneChirp-TXR/mfg/footprint_check.py` (split, see above) | generic | works: an earlier copy caught a wrong part code |
| every footprint compared with its part | Fails, by name, each footprint that nothing has compared; lays a part's own terminals (maker's outline drawing) on the pads and says when they are turned by 90 degrees. Reads a board or a library as text | `ai-pcb-design/tools/lands/check_lands.py` | generic, one table | gate: 29 planted cases; fails ECP5-white-rabbit's board of 2026-12-24 both ways |
| placement preview, computed | JLCPCB's drawing placed by the CPL over our pads: pad landing, pin 1, cathode, body side | `DroneChirp-TXR/mfg/preview_check.py` | generic | gate: RC3. Strictest, S form: `op-amp-pcb/scripts/check_overlay.py` (works) |
| package read back | The fab package as an importer reads it; `fit_pdf.py` fits drawings to the page. G form: `gps-gh-adapters/mfg/upload_check.py` | `op-amp-pcb/scripts/check_outputs.py` | tables | works |
| order notes against the order form | Fails when `FABRICATION_NOTES.txt` leaves the form's order, lacks a field, or has a remark over 200 characters | `ai-pcb-design/tools/order_form/check_order_notes.py` | generic | gate: fault planted; found faults in all 15 releases of 2026-12-24 |
| impedance table against the copper | Width, gap and stack-up name of the table sent to the fab, measured on the filled board | `ai-pcb-design/tools/impedance/check_impedance_table.py` | generic | gate: fault planted; found RabbitEars' in the files as ordered, 2026-12-25 |
| order form, cost | Order form field by field, non-defaults marked; cost by quantity from live prices | `DroneChirp-TXR/mfg/fab_notes.py`, `cost_estimate.py` | tables | gate: fees from a real cart |

## Parts and stock

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| JLCPCB stock, datasheets | Stock, price, Basic or Extended, cached with the fetch time; no key. `fetch_datasheets.py` keeps text copies of the PDFs | `DroneChirp-TXR/tools/jlc_api.py`, `find_part.py` | generic | works: earlier copies, ordered boards |

## Rendering and visual review

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| pictures to look at | Schematic pages to PNG, a crop, what is near a point (`sch_crop.py`, `sch_where.py`); board layers (`render_pcb.py`) | `DroneChirp-TXR/tools/render_sch.py` | generic | gate: TXR, daily use |
| copper as text, 3D models | Copper in a window, as text. FMC's `tools/models3d.py`: a 3D model must resolve for every footprint | `GPiBridge/tools/probe.py` | generic | works |

## Simulation

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| lines and 3D windows | 2D FEM line solver; an openEMS model of any board window, parts as lumped elements; launch and via models | `DroneChirp-TXR/sim/em_lib/` | generic | written: closed forms checked against solves |
| RF as laid | Routed RF copper as a circuit against the makers' circuit; a 1 dB gate. TXR's `sim/path_model.py` adds Monte Carlo and a refit | `CostasLink-FMC/sim/aslaid/cascade.py` | devices specific | gate (not met on FMC). Z2's explained a measured 20 to 30 dB loss |
| the circuit as drawn | SPICE deck built from the exported netlist; a gate. `op-amp-pcb/sim/ngspice_lib.py` wraps libngspice (TXR's uses KiCad's bundled one) | `motor-pid/sim/pid_sim.py` | specific | works |
| design arithmetic | Asserted, then JSON that schematic, gateware and documents read. `earth-nmr-pcb/sim/design.py` keeps each value as computed and as fitted | `CostasLink-PYNQ-Z2/sim/budget.py` | specific | works |
| thermal | 2D plate from outline and placement; drift in ps a path. `motor-pid/sim/thermal.py` gates a build on a stalled transistor (works) | `DroneChirp-TXR/sim/thermal.py` | tables | gate: RC3 |
| printed antenna | Parametric openEMS model, cached runs, validation cases | `OWLternatingCurrent/sim/antenna/antsim.py` | edge antennas | written: simulation only |
| coils and magnets | Biot-Savart toolkit with self-tests; its models write firmware tables for host tests | `OWLternatingCurrent/sim/physics/magnetics.py` | generic | works: the levitation |

## Documents

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| claims check | Numbers the documents quote against the build's; an unmatched claim fails. S form: `op-amp-pcb/scripts/gen_docs.py` | `DroneChirp-TXR/tools/doc_check.py` + config | tables | gate: fault planted. Z2's gated a working board |
| generated handbook | `HANDBOOK.md` from the design table; locator pictures checked against the silk. AMOD's `scripts/gen_docs.py` writes one per board | `GPSDO-PYNQ-Z2/gen/handbook.py` | tables | works: two bring-ups |

## Mechanical

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| housing | FreeCAD housing from the board's placement, collision-checked against its STEP | `GPiBridge/enclosure/build.py` | specific | works: rev A housing in use |
| printed parts | OpenSCAD parts from shared numbers; `check.py` re-measures the meshes | `OWLternatingCurrent/print/build.py` | specific | works: third print in use |

## Firmware and gateware

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| firmware on the host | Protocol and pin-layer tests; `sim_board` on a pty, with PyVISA, sigrok and Windows programs (Wine) against it. `gen/firmware_pins.py` makes the pin header | `GPiBridge/firmware/test/Makefile` | pattern | works. A check that skipped itself once hid a total failure |
| firmware against chip models | MCU firmware on a PC against chip models; the carrier vendor's own controller against the simulated pod | `DroneChirp-TXR/firmware/test/Makefile` | tables | written: passes off hardware |
| gateware, Vivado | Lint, synthesis, testbenches, driver against RTL; register map and XDC from one table | `CostasLink-PYNQ-Z2/gateware/Makefile` | tables | works: two boards |
| gateware, open ECP5 | LiteX build over nextpnr seeds, best margin packed. `tools/lpf_compare.py`: built LPF against the board's. `tools/proto.py`: firmware header from one protocol file | `DroneChirp-ECP5/gateware/build.py` | tables | written: timing met, tests pass |
| I2C part drivers | Mock-bus tests of register images and bring-up order | `GPSDO-PYNQ-Z2/gateware/driver/i2c_devices.py` | per part | works |
| tests of the tests | Planted one-line bugs must be caught by testbench and co-simulation | `AMOD-and-RFMOD/gateware/pmodbench/host/test_mutants.py` | pattern | written: simulation only |
| USB WiFi on a PYNQ-Z2 | Modules cross-built for the board's exact kernel; one-command deploy | `zynq-usb-wifi/host-tools/prepare-kernel-tree.sh` | PYNQ-Z2 images | works: two kernels, GPSDO's roof board |

## Bring-up

The benches drive instruments through the owner's separate `lab-instrument-control` drivers,
which are in none of these repositories.

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| steps | One step a call (`run.py [--sim] STEP`); `STATUS.md` rewritten; `--sim` with planted faults; bench claims | `GPiBridge/bringup/steps.py` | pattern | works: three boards up |
| visits | Visits as commands; `simbench.py` fakes checked against the real drivers' signatures, 22 faults | `ECP5-2ADC-2DAC/bringup/bench.py` | specific | works: board A up |
| first-power ramp | Ramp with limits and aborts; simulated electrical faults (`--sim --fault X`) | `OWLternatingCurrent/bringup/steps.py` | specific | works: board 1 up |
| logged bench | Every reading logged with its stage and verdict. `gateware/driver/netbus.py`: one driver over TCP or against the RTL; `serve --sim` is a simulated board | `CostasLink-PYNQ-Z2/bringup/bench.py` | tables | works: daily at bring-up |
| plan as data | Tests packed into visits; visit cards and `VISITS.md` written from `tiles.py` | `AMOD-and-RFMOD/bringup/engine.py` | tables | written: simulation only |
| on the board, unattended | First power-up in the safe order (`bringup.py`); a recorder with supervisor, verification, WiFi watchdog | `GPSDO-PYNQ-Z2/gateware/board/week_record.py` | specific | works: a roof run past 100 h |

## Agent and job helpers

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| build driver | Stops at the first failed gate; `--only`, from a step, `--clean` | `CostasLink-PYNQ-Z2/build.py` | step list | works. OWL's prints which numbered gates it does not hold |
| job in a frozen tree | A long job in a frozen copy of the code, md5s and command kept; seeds gated by load; own process group | `DroneChirp-TXR/tools/rc3/launch.sh`, `campaign.sh` | tables | gate: every RC3 run |
| ordered finish | 16 ordered steps, each step's board kept; `seeded.py` seeds KiCad's UUIDs | `DroneChirp-TXR/tools/rc3/finish.sh` | specific; `seeded.py` generic | gate: RC3, repeated byte for byte |
| two repositories in step | Shared files identical, every file classed; `--diff`, `--push` | `DroneChirp-TXR/tools/parity_check.py` + manifest | tables | gate: daily, both DroneChirp boards |
| no kill by pattern | A Claude Code hook: refuses `pkill`, `killall` and `kill` of what `pgrep` found, in sessions and sub-agents | See "Tools that live here" below | generic | written: 141 own cases, two weeks of every session's commands (78,000), a live refusal |

## Design-review machinery

| tool | does, and what makes it fail | best copy | bound to its board? | proven by |
|---|---|---|---|---|
| start a reviewer | Another model as a sandboxed reviewer in its own directory (Copilot CLI); the brief; a graded reconciliation | `CostasLink-FMC/design-reviews/start_reviewer.sh` | brief per board | gate: FMC round 1, fixes made |
| review round | A dated directory per reviewer; write only there; read no other review before your own. A second round, reconciled: `ECP5-2ADC-2DAC/DESIGN_REVIEW_RESPONSE.md` | `op-amp-pcb/design_reviews/DESIGN_REVIEW_PROMPT.md` | brief per board | works |

## Outside tools to watch

- **[KiCadRoutingTools](https://github.com/drandyhaas/KiCadRoutingTools)**: an open-source router for
  KiCad with BGA fan-out and a bus planner. Not yet tried on one of these boards. What it can and
  cannot do for an FPGA board is in
  [guide/routing/router-and-closure.md](../guide/routing/router-and-closure.md#maze-router-and-rip-up).

## Tools that live here

[`tools/claude_hooks/no_kill_by_pattern.py`](claude_hooks/no_kill_by_pattern.py) is here because it belongs to no board. It is a
Claude Code PreToolUse hook that refuses a Bash command which stops processes by a name or a pattern (`pkill`, `killall`,
`kill $(pgrep ...)`, `pgrep ... | xargs kill`, `kill -9 -1`) and tells the agent what to do instead. Its head says what it
refuses, what it passes, and the three lines of `settings.json` that switch it on.

- **Proven by:** its own 141 cases (`--self-test`); the Bash commands of two weeks of every session on one workstation
  (about 78,000 in 21 projects): the 138 it refuses were read in each of their forms, and so was every command with a search
  in it whose kill it passes, and every command that one version judged differently from the one before; and a real session
  and a real sub-agent of Claude Code 2.1.358, each refused a `pkill` (2026-12-24). On for every session on the owner's
  workstation since that day.
- **Generic.** It reads no board. It lets through anything it cannot parse.

The rule it serves: [agent-ops/jobs-and-sessions.md](../guide/agent-ops/jobs-and-sessions.md#background-jobs-and-pids).

[`tools/impedance/`](impedance/README.md) compares the impedance table in the Gerber zip with the filled copper and the order notes. The rule it serves:
[manufacturing/fab-package-and-order.md](../guide/manufacturing/order-form-and-release.md#order-form-options).

[`tools/pin_audit/`](pin_audit/README.md) is copied here because its original home is a private repository. It was
written on 2026-11-16, after ECP5-2ADC-2DAC rev A came back with an FT2232H's supply pins on
the wrong rail and its D+ and D- swapped, and it reproduces both faults.

- **The engine**, `pin_audit.py CONFIG.py -v`, reads a netlist and a board's table. It fails
  when a supply pin is outside its datasheet range (a pin with no row fails too), when a pair
  changes polarity between connector and chip, on joined rails and on diodes across rails,
  with do-not-fit parts fitted and not.
- **A board's table** holds `RAILS` (derived from their source), `PARTS` (each pin's name,
  range and quoted datasheet line), `PAIRS`, `PASSTHRU` and `DNP`. Example tables for five
  public boards show the form, ECP5-2ADC-2DAC's among them, with connector checks for four.
- **Two briefs** tell an auditing agent how to work: one for this audit, one for checking
  connectors against the standard's drawing from the placed pads, which is how the mirrored
  Pmod sockets were found.

The rule it serves: [verification/gates.md](../guide/verification/gates.md#checks-no-board-ships-without).
