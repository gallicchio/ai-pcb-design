# Low-latency links, detectors and time transfer

Split from parts-filters-and-links.md on 2026-12-30.

## Latency links and decision thresholds

- **Before choosing a faster host, add up every term of the latency chain for each host, the FPGA's
  sampling included** (CostasLink, Prompt 20, `sim/hosts.py`).  The Icepi Zero's missing 200 Ω
  header resistors save 2 ns over the PYNQ-Z2 only if its inputs sample at 656 Ms/s (GDDRX2); at the
  200 Ms/s its first gateware used, the 5 ns grid gave all of it back and tripled the jitter.  A
  carry-chain TDC (CARRY4, CCU2) beats any sampling grid, on any host, without new hardware.  And
  where a threshold is set by the noise (CFAR), widening the detection filter speeds the rise but
  moves the threshold out: the two nearly cancel, so check before widening.
- **The decision SNR of a zero-IF arm is P / (kTF B), B its baseband noise bandwidth.**
  The I noise is the RF noise of both sidebands, 2B wide, so a sign comparator errs with
  probability Q(√snr), not the textbook Q(√(2 Eb/N0)) with Eb/N0 = snr. CostasLink's
  rates script used the textbook form, and every coherent range was 3 dB optimistic. An
  RF-level simulation (carrier, white noise, ideal mixer, brick-wall B) settles it in ten
  lines.
  The same factor sets what a bench reads. One output of an I/Q demodulator carries 2 kT F G, both sidebands: a bring-up
  plan promised 324 nV/rtHz at the header as "the 2.9 dB noise figure" where 495 is right, and a healthy board would have
  read as 6.6 dB. Its gain is into the data sheet's load as well (ADL5380: 5.8 dB into 450 ohm; 0.9 dB more nearly
  unloaded). (DroneSAR-C, review of 2026-12-24, derived, not measured)
- **A link that idles counts false events per hour, not errors per decision.** Noise
  carries the idle point over a threshold u σ away at Rice's rate, ν0·exp(−u²/2), with
  ν0 ≈ the filter's corner. For one false event an hour at 100 MHz, u = 7.3. A wrong
  message needs only about 3.7 σ, for 1e-4 of the messages sent. Set the idle-side
  threshold from the idle, 7.3 σ out, not halfway to the message. The FPGA finds that
  place by counting each comparator's false events (CFAR, as radar does).
- **For latency, a decision boundary should pass through the idle point, not the
  origin.** The filtered signal moves from the idle point to the message in a straight
  line. A boundary through the idle point, or a threshold set from it, is crossed at a
  fraction of the rise that falls as the SNR rises. A line through the origin (sign(I),
  a phase comparator) is crossed at a fixed fraction whatever the SNR: half the rise for
  a 180° flip. CostasLink's search is `sim/constellations.py`.
- **No receiver decides sooner than t ≥ z²·N0 / P**: the received energy must clear the false-alarm
  threshold z ≈ 7.5 σ (a sequential test at best).  CostasLink's board alone gives 85 ps at the
  bench but 3.1 ns at 3 km; a +20 dB PA makes that 31 ps.  At range, transmitter power is a
  latency knob before bandwidth, and widening the bandwidth speeds a noise-set threshold crossing
  only as 1/√B.  And before buying speed in the radio, find where the time goes: in a responder the
  clocked FPGA path dominates (rev A's decoder ~59 of ~71 ns), and a CML path outside the FPGA is the
  big step (PLAN.md section 19, `sim/latency_roadmap.py`).
- **In a latency link, selectivity costs delay at both ends: about order/(2π·f_c) each.**  To
  slot CostasLink into a WiFi channel, a 4th-order filter at both ends adds ~17 ns for 80 MHz and
  ~33 ns for 40 MHz.  That turns a 2.4 ns path into 20-36 ns.  A one-pole "channel" is cheap but
  rejects the neighbour by only ~7.5 dB.  Get interference immunity from what costs no time:
  directional antennas, the channel choice, gating the receiver to when an event can come, and a
  decoder that wants a settled vector.  Put the idle carrier on the interferer's spectral nulls
  rather than narrowing (PLAN.md section 19, `sim/wifi_channels.py`).
- **Budget the whole chain before buying radio nanoseconds.**
  - In CostasLink's QPV prover, the Pockels driver and cell (25-55 ns) and the photon detector
    (10-60 ns) dwarf a well-made radio path (~25 ns).  The responder's antenna cables count (3.9 ns/m
    each way; 10 m is 78 ns).
  - So the radio should be robust (decide on the first edge, veto with a slower, more sensitive path,
    answer "invalid"), not heroic.
  - Links between trusted nodes need precision, not latency.  A herald can wait in a fibre coil:
    1 km is 4.9 µs for ~0.2 dB.
  - (docs/SYSTEM.md, `sim/system_budget.py`.)
- **A coherent receiver's "RSSI" from an averaging ADC works only when locked.**  On a zero-IF arm,
  unlocked noise and interference average to zero, whatever their power.  If the receiver must ever
  measure the band it is not locked to (an interference survey, a channel choice), give it a detector
  (an RMS or log detector after the channel filter, not a broadband RF one at the input).  Or use what
  CostasLink rev A had to fall back on: window comparators with DAC thresholds and a counter.  Duty
  against threshold is the amplitude distribution, and its probit line gives σ (PLAN.md section 19,
  `survey()`).
- **A transceiver (SERDES) buys throughput and timing resolution, not latency.**  It works in
  words.  Even raw, with its buffers bypassed, a decision waits ~6-10 word clocks (≈ 15-25 ns at
  25 Gb/s, est).  Its CDR wants a running, balanced stream, and 100G Ethernet's RS-FEC adds hundreds
  of ns.  An RFSoC's converters are 90-117 ns from DAC to ADC (QICK).  The fast path is a
  combinational LVDS or CML path; the transceiver is the time-stamper and the verifier's waveform
  source.
- **In free-space optics, pointing is a latency knob, and the terminal's length is latency.**
  - Étendue fixes the detector: d = θ·D/NA.  A photodiode's bandwidth falls with its area, roughly
    10 GHz × (40 µm/d)^1.6.  A steadier beam (a fast steering mirror) permits a smaller, faster
    detector.
  - A refractor's 0.55 m from objective to focus is 1.8 ns each way, more than all the fast
    electronics.  Give the fast path short dedicated apertures.
  - A metre of fibre is 4.9 ns.
  - Never amplify after the modulation with an EDFA: its 5-30 m of doped fibre is 25-150 ns.
    Amplify the CW light before the modulator, or use an SOA.
  - A 1 mm plastic fibre at a 550 mm focus throws a 1.8 mrad beam, which closes only ~100 m
    (PLAN.md section 19, `sim/optics_roadmap.py`).
- **A link's rise time is the transmitter's and the receiver's together.**  CostasLink's
  94 MHz receiver arm rises in 3.9 ns, but the PYNQ's 200 Ω header resistors into about 10 pF
  add 4.4 ns at the transmitter's ladder: 6.6 ns end to end, as if the link were 53 MHz wide
  (`sim/trajectories.py`).  Budget the transmitting pins' RC with the arm, and simulate the jump
  from the idle with every pole in it before choosing thresholds and decision delays.
- **A decision that is not referenced to the signal's own mean turns amplitude into time, in software as well as in
  hardware.** (GPSDO-PYNQ-Z2 and DroneChirp-TXR, 2026-11-24)
  - In hardware, the GPSDO board's self-biased gate crossed 70 mV off a sine's midpoint: 147-231 ps per dB. A replica
    gate, or a differential input whose two legs share one bias node, removes it.
  - In software, a least-squares fit of a known waveform to a one-bit stream needs a constant term. The pod's
    injection fold, fitted without one, read -3.1 ps for a sampler offset of 0.1 sigma. The error scaled with the
    chain's gain; with the constant it was zero.
  - Whenever a fit, a correlator or a threshold sets a time, ask what it does with a DC offset.
- **A cable's dielectric is a latency choice.** Foam coax is 85 to 88 % of c, solid polyethylene 66 %: 45 ns over a
  20 m route, there and back. In a latency loop no cable is chosen by loss alone. (CostasLink-FMC, 2026-11-25)
- **A symbol with several levels cannot be decided on its first threshold crossing.** The wait is the fraction of the
  edge to its last threshold: about 0.3 of the edge for one level, 0.6 for two, 0.8 for three. Rev A's 1 of 8 needed
  7.5 ns after its first comparator on a 12 to 16 ns edge, as that predicts. Fix the edge before adding comparators. (CostasLink-FMC, 2026-11-25)
- **The idle must sit on one of the levels of each axis**, because the carrier loop puts it at Q = 0. Odd numbers of
  levels centre on it; an even number is lopsided and costs the peak power of the next odd one. (CostasLink-FMC, 2026-11-25)
- **Drive a multi-level transmitter with equal-weight lines.** Any step then only adds or removes lines, so skew
  between pins shapes the edge and never passes through a wrong level, which a binary ladder does. (CostasLink-FMC, 2026-11-25)
- **The direction with many levels needs the bandwidth; a direction with two or three messages does not.** Its
  messages are decided at the first crossing of a low threshold, a twentieth of the edge at 40 dB. (CostasLink-FMC, 2026-11-25)
- **Change a link's band at the antenna, not in the radio.** Above 6 GHz the I/Q chips cost four to seven times as
  much and want a laminate JLCPCB makes in two layers. A mixer, an oscillator and amplifiers at the mast reuse the
  whole radio as the intermediate frequency, and that box is the mast amplifier a long cable may need anyway. (CostasLink-FMC, 2026-11-25)
- **For a decision on a multi-level signal, a comparator's dispersion matters more than its delay.** One part's
  delay moves 350 ps with overdrive and another's 5 to 15 ps; a window comparator sees every overdrive from
  millivolts to several steps. (CostasLink-FMC, 2026-11-25)
- **A latency board's copper has a floor: twice the distance from the antenna jacks to the FPGA's connector.** 222 mm
  here, 1.5 ns, however it is divided between RF line and baseband. Work it out before chasing detours, and before
  growing the board. (CostasLink-FMC, 2026-11-26)
- **The bought board's own traces belong in the latency sum, as a number and not as a guess.** The row "connector and carrier's traces" of a clockless FMC card stood at 0.6 ns for both ways, marked as a guess, and
  no review asked about it. It is 3.1, five times that, and the sum went from 9.4 to 11.9 ns. Nothing on the card can win that back, and one requirement that had looked met is now missed on paper.
  - **A dimensioned photograph already bounds it.** The user guide's picture gives 117 mm between a ZCU102's FPGA and its FMC connector: 0.8 ns each way at the least, by a straight line. Length-matched wires come to about twice
    the straight line there, 1.5 ns.
  - **An echo measures it in two minutes, with nothing plugged in.** One FPGA pin at 1.8 V and 2 mA (112 ohm) drives the open wire and reads itself. The step gets a third of the way and waits; the wave doubled at the open
    end carries it over the input's threshold. Send the same edge once after a long rest and once a few ns after the last one, when the pin has not settled and crosses at once: the difference is the wire, there and back, and the chip's own
    delays fall out. 34 pins gave 1.46 to 1.53 ns of board each way, once Vivado's package delays were taken off.
  - Try the weak pull-ups and pull-downs first, to see that nothing else drives the pins. A line that ends in a chip shows no echo, which is the control.
  - (CostasLink-FMC, `gateware/fastpath/wires`, 2026-12-29; measured on one board.)
- **A sine reference squared by a fast comparator adds jitter that the synthesizer multiplies.** Jitter per edge
  is the comparator's input noise over the slope at the crossing (2 pi f Vpk). A 10 MHz +7 dBm sine halved by a
  50 ohm divider gives 22 mV/ns, so 0.3 mV of noise is 14 ps. Times 580 to a 5.8 GHz carrier, inside an 80 kHz
  loop, that is about 5 to 6 degrees rms: enough to put the outer points of a 5 x 5 grid outside their windows.
  Fast comparators rarely give an input noise. Accept logic levels or +13 dBm, keep the jack's full swing at the
  comparator, and measure the squared output's jitter at bring-up (CostasLink-FMC, docs/TIME_TRANSFER.md).
- **Two-way time transfer cancels only what is reciprocal.** Separate TX and RX antennas, or carriers on two
  frequencies, make reflections non-reciprocal: tens to hundreds of ps indoors with horns. One antenna per
  station (a T/R switch) and one carrier in turn (TDD) cancel them exactly. Time a step by the mean of its rising
  and falling crossings: the walk with level then cancels to first order. (CostasLink-FMC, docs/TIME_TRANSFER.md)
- **A path shared by the transmitter and the local oscillator does not cancel in two-way time transfer.** It is easy to think it does. A delay there makes
  that station's whole clock late: the two-way half difference gets T (1 + fLO/fc) / 2, whichever side of the carrier the oscillator is on. 6 ps in one station's shared amplifiers is
  5.9 ps of clock error at 5575 and 5787.5 MHz. Only what both stations drift alike cancels. Write the signs out for each block before promising picoseconds, and plan a thermometer
  and a warm-one-end test. (RabbitEars, 2026-12-24; found by an outside review, checked by arithmetic, not measured.)
- **Slots taken in turn and simply subtracted are wrong by v x spacing / 2c:** 5 ps at 30 m/s and 100 us. Interpolate both directions to one epoch. (RabbitEars, 2026-12-24.)
- **A limiting receiver needs a separate signal that says "there is a pulse".** A limiter's output is as large on noise as
  on a signal, so samples taken after it cannot show where a pulse starts or ends. Plan a log detector and a fast
  comparator ahead of the limiter from the first block diagram; it was missing here until the schematic was complete and
  routed. (a private radar receiver board, 2026-12-23)
- **Let a pulse detector's threshold follow the pulse's own peak.** With a fixed one, the end of a pulse 50 dB over the
  threshold comes when its tail at last sinks under it: up to 460 ns late, against 25 ns of spread with a Schottky diode from the
  reference node to the log detector's output (negative-going) and 22 kilohm with 47 pF to forget it. (a private radar receiver board, simulated, 2026-12-23)
- **A log detector's output may fall only as fast as its load pulls it.** The AD8319 drives its output one way and has
  1.6 kilohm inside: with 12 pF of traces and comparator inputs that is about 20 ns, not the 6 ns of the table, which holds with 150 ohm.
  Its output falls when the signal RISES, so the start of a pulse is what comes late. Read the condition beside the
  number. (AD8319 data sheet, "Output Interface"; a private radar receiver board, 2026-12-23)
