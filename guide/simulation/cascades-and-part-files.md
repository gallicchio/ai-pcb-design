# S-parameter cascades, part files and extraction

Joining solved pieces, makers' files and extracted lines into one chain.

## Whole-chain S-parameter cascade

- **A cascade of windows knows only what one window holds: solve two neighbouring jacks in one window before you quote isolation.**
  BenchRF's chain of 82 windows held one jack each and gave 48 dB between the worst two routes at 6 GHz. Two edge-launch SMA jacks 14 mm apart,
  solved together and driven at one coax, gave -47 dB out of the other's coax at 6 GHz, -60 dB at 3 GHz and -70 dB at 1 GHz, whatever is routed. Add it to the
  chain as amplitudes in the worst phase, and call that row an upper bound. Two such solves differ by up to 2 dB at one frequency, 60 dB down: say so. (BenchRF, 2026-12-24, simulated)
- **Find a leak's way with barriers in the model before you name its cure.** Block all the air above the board half way between the two parts, then all the air round it, then
  cut the board through as well; each run says what the rest carries. On BenchRF twelve what-if ground vias had changed nothing, and the agent wrote "it goes through the air, no
  copper cures it". A day later the barriers showed the reverse at 6 GHz: with all the air blocked the leak fell by 2 dB only, because a 3.3 V plane carried it
  ([the plane's rule](../rf/lines-launches-and-layout.md#ground-supplies-and-isolation)). At 1 GHz it was the air (16 dB less). So ask at each frequency, and at each pair:
  between two jacks on the board's other edge it was the air at 6 GHz too. One failed cure rules out that cure, not the path. (BenchRF, 2026-12-25, simulated)
- **A solved transition goes into the circuit as an S-parameter block, and its S22 is not its S11.** A solve fed from
  the coax gives S11 and S21; for a reciprocal, nearly lossless 2-port, S22 = −S11*·S21/S21*. Taking S22 = S11 put
  the coax plane's phase on the line's side, and the launch's reflection met the LNA's at the wrong angle: 1.85 dB of
  error in the receive chain's gain. (CostasLink-FMC, 2026-11-26)
- **Clip the solved region out of the extraction.** A segment extractor does not see a zone of the signal net (the
  launch's taper) and would see the pad as a 1.2 pF plate; cut the net's copper at the block's port plane. (CostasLink-FMC, 2026-11-26)
- **Join a solved block where the solve's port was, and prove it with the block's delay.** The jack's block came from a solve whose
  port stood 8.4 mm from the board's edge; the chain took over at the end of the drawn launch, 4.8 mm in. So 3.6 mm of line was
  in the solve and in the extraction both, for a month, and moved the as-laid gains by 0.1 to 0.2 dB. The block's group delay
  gives it away in one line: 69 to 72 ps where the launch alone is about 50. Write the port's distance beside the file, and let
  the script that joins compare the two. (CostasLink-FMC, 2026-12-28; found by solving a plain line both ways)
- **Let every circuit solution say where its watts go, element by element, and ask whether each share can be true.** With the solved copper in, an
  amplifier's way out lost 0.4 dB more than before, which looked like honest copper loss. The list gave the copper 6.5 % at 350 MHz, where a line of
  that length takes 1 to 2. The cause was in the joining: a line that leaves a solved window ends in its own impedance, and 1/50 ohm had been taken
  off that port while the mesh had made 46.3 ohm of the line. What remained, 630 ohm to ground, ate the power. Take off what the port really shows.
  Every test of the field solution itself (reciprocity, passivity, a finer mesh) had passed. (a private radio project, 2026-12-31; nodal solution)
- **De-embed a vendor amplifier file's test-board shunts when the board has its own.** Mini-Circuits' PMA3 files were
  measured on the test board with the reference circuit fitted ("no port extension"): its shunt parts at the pins are
  inside the file. Take them off (Y at each port minus the shunt's admittance, from the maker's measured part file, a
  measured stand-in where that is missing), or the board's own 0.3 pF counts twice: a 2 dB swing in the chain's
  comparison. (CostasLink-FMC, 2026-11-26)
- **Gate a whole chain on absolute gain, not on a difference of ripples.** A reference with lines between its stages
  ripples ±2 dB as the stages' small mismatches beat, at phases that move with every millimetre, and so does the
  board; two ripples compared give either sign. The gate that works: the as-laid gain no more than 1 dB below the
  makers' circuit at the pins less the path's own line loss (0.034 dB/mm at 5.8 GHz for 0.30 / 0.25 mm CPWG on
  0.21 mm of 7628), across the band. Report flatness beside it: a chain flatter than its amplifiers (it misses their
  gain peak by a mild mismatch) is not a fault where there is gain to spare. (CostasLink-FMC, 2026-11-26)
- **An eye from solved copper is only as good as the pins at its ends: look up each part's capacitance.** BenchPower's
  USB eyes had 5 pF at every chip and said "all parts at their worst". The isolator's sheet gives 19 pF at 240 MHz (14 at
  6), the switch's has a maximum beside its typical, and the standard lets a hub have 10. With those, a port with 20 mV
  to spare was 4 mV short. Judge each link by its own template (at a plug, or at a receiver, which needs half), and
  write "usual" and "all at their limit" as two results. (Found by Kimi, 2026-12-23)
- **A section-by-section check with 50 Ω ports misreads sections built round non-50 Ω parts** (an amplifier's 0.3 pF
  output match reads as 8 dB return loss between two 50 Ω ports). Use it to find copper faults (a 30 mm detour at
  67 Ω, a pad), and the cascade with the measured files to judge the chain. (CostasLink-FMC, 2026-11-26)
- **Ask each stretch between two devices for its own match, beside the chain's gain.** The gate on a whole chain asks for gain, and gain hides a reflection: about 10 % of the power turned back at each
  antenna jack cost 0.5 dB, and so passed for a month. That wave goes up the antenna's cable, and the antenna returns a little of it: a copy of every message, 16 dB down with a 14 dB antenna and short cables.
  The check by sections had existed since rev A, was in no gate, and read -300 dB on three sections after a change of the layout: a track that ended on another track's side counted as open. **A reading that no board can give is a
  fault of the check: chase it.** The cure moved no copper. The DC block and the amplifier's shunt coil are the match's two free values (100 → 1.5 pF, 18 → 2.7 nH: 11 → 22 dB of return loss). (CostasLink-FMC, 2026-12-29, simulated)
- **Calibrate the solver on the maker's own evaluation board before you let it move a power stage's match.** A stage that wants 2 to 5 Ω sees 0.2 nH as a shift of 5 to 8 % in frequency, and a
  lumped port at its pin adds about that much. A solve of a board as laid put a 3.0 GHz match (TQP7M9103, SOT-89) at 2.7 GHz and 10 dB of gain at the band's end, against 15 dB from the line
  model that had placed the parts. The data sheet has the maker's stack-up, line, land pattern, part distances and measured results for two bands: drawn from it and solved with the same ports (half a
  million cells, 23 s a port), both came out 0.2 GHz low too. One number, 0.2 to 0.26 nH taken off at the input pin, brought both to within 1.3 dB of the measured gain, and with it the board's
  match was at 2.93 GHz: one capacitor from 0.6 to 0.5 pF, no copper moved (a private radar receiver board, 2026-12-24).
- **The 50 Ω copper is laid first and never moved, so check it before the routing finishes.** Pour the planned copper's
  ground fills into a copy (`rf_board.py`) and run the cascade: a placement change is checked in five minutes, not
  after a three-hour routing. It found the demodulator 25 mm from its chain's end, the lines into fine-pitch pins
  falling back to 0.15 mm, the RF detector placed on the line, and the 45 mm interstage line. (CostasLink-FMC, 2026-11-26)
- **The as-laid chain's shortfall, localised by sections.** Terminating one section at a time in 50 ohm (jack to
  first LNA; PA to jack) and leaving out one shunt part at a time found in ten minutes what two days of whole-chain
  numbers had not: the PA's output shunt capacitor, copied from the maker's test board, costs 0.4 to 1.0 dB on a
  board whose own pad and line are already that capacitance. A maker's matching part is for the maker's board;
  make it a place and let the as-laid model say whether to fit it. (CostasLink-FMC, 2026-11-27)

## Part files and extraction traps

- **An amplifier's S-parameter file may already hold the parts of its application circuit.** The maker measures the part on
  its test board, with the trim capacitors and bias coils fitted (the header or a footnote names the board). Joining it
  to a solve of your layout with those same parts in counts them twice: 0.7 dB too low here. Leave the trims out of the
  solve you cascade, keep them in the one you judge alone. (a private radar receiver board, 2026-12-23)
- **Compare copper, not hashes, after a rebuild.** A refill starts its polygons at another corner, so a hash of the
  coordinates calls every window new. Carry a solved window over when the symmetric difference of the copper is nil on
  every layer and the vias are the same: 21 of 25 windows were. (a private radar receiver board, 2026-12-23)
- **Use the makers' measured passive files, and look at them before using them.** Murata's (SimSurfing: series-through,
  fixture removed, 50 MHz-20 GHz) showed: the LQW15AN 39 nH self-resonates at 5.0 GHz and the 27 nH at 5.6 (kilohms
  in band: good chokes); the LQW18AN 33 nH and the LQG15HS 18 nH are capacitive throughout 5-6.5 GHz; a GJM 1.5 pF
  block's series resonance is 7.45 GHz, not the 5.8 GHz guessed from 0.5 nH. Coilcraft's site answers scripts with a
  browser check: ask for its zips by hand (docs/TO_FETCH.md). (CostasLink-FMC, 2026-11-26)
- **Coilcraft's files end just above each part's self-resonance; its SPICE note says how to go on.** The 0402CS and
  0603CS S-parameter files and the lumped models in Document 158-1 stop at an "upper limit" (0402CS-39N 5.2 GHz,
  0603CS-33N 3.7 GHz), below a 5.8 GHz band. The model, Z = R2 + [(R1 + 1/jωC) ∥ (k√f + jωL)] (R1 is the capacitor
  branch's loss, not a shunt), reproduces the files to the digit, so it can carry the part above the limit: say
  "extrapolated" beside any result that leans on it. (CostasLink-FMC: at 5.8 GHz the makers' 0603CS-33N is 472 Ω
  capacitive, this board's Murata LQW18AN33N 481 Ω.) (CostasLink-FMC, 2026-11-26)
- **Never fill a missing part file with a self-resonance from memory.** Mine had the 0402CS-39N at 2.4 GHz and the
  0603CS-33N at 2.35; Coilcraft's data put them at 4.58 and 3.08. A part with no maker's data is a fetch-list item,
  not a guess. (CostasLink-FMC, 2026-11-26)
- **Two extraction traps.** A line that stops 0.1 mm short of a neck touches it through their round ends, and KiCad
  calls that joined; an extractor that joins only coincident ends calls it open (every section −300 dB). And a
  value parser that reads "1p5" as 1e-125 and "0p3" as 0: the letter is the decimal point. (CostasLink-FMC, 2026-11-26)
- **A maker's S-parameter file beyond the part's rated band is one sample, not a guarantee.** No 90 degree hybrid for 300 to 1300 MHz was on sale at the
  usual shops; the nearest small ones are rated 225 to 1000, 410 to 860 and 500 to 1000 MHz. In their files one still worked to 1300 MHz and two turned
  into a plain wire near 1200. Compare candidates over your whole band from the files, choose, and measure one over the whole band before any board uses
  it. (a private radio project, 2026-12-30; from makers' files)
  The widest rating was not the best choice: the part sold for 500 to 1000 MHz was the best of three over 300 to 1300, because its middle lies higher,
  and the widest was no better than none above 1100. (a private radio project, 2026-12-30; from makers' files)
