# Radio chips and radio protocols

What to look up in a radio chip's data sheet before its driver and its packet timing are written, and what a simulation
of many frequency-hopping radios showed about their protocol. None of it has run on hardware yet: the chip rules were
read in the LR2021 data sheet (Rev. 2.2) or found with a model of the chip, and the protocol rules come from a simulator
that runs the firmware's own source once for every radio.

## Reading a radio chip's data sheet

- **Look up every command code in all the places where the data sheet prints it, and let the maker's published driver
  settle a difference.** The LR2021's sheet gives `ResetRxStats` as 0x020A on pages 88 and 139 and as 0x022A on page 112.
  The driver has 0x020A. (a private radio project, 2026-12-30; read, not tried on a chip)
- **Check each free choice of the chip against its page before the protocol counts on it.** A protocol was to change the
  LoRa sync byte together with its key; the LR2021 accepts only 0x12 and 0x34 (p. 160). List what the protocol varies
  (sync word, header, hop list, packet length), each with its page and its allowed values. (a private radio project,
  2026-12-30; read)
- **Count a packet bit by bit, header and coding included, before promising air times.** Two pages of the LR2021's sheet
  disagree on whether the header of a variable-length FLRC packet passes through the convolutional code (p. 212: yes;
  p. 213 counts it uncoded). That is 5 to 6 bits, or 8 us in every time stamp taken at the packet's end. It showed when
  two independent programs for the air time were compared. The maker's driver counts the header as coded; only a
  measurement settles it. (a private radio project, 2026-12-30)
  **Work out the smallest packet before you fix the order of repair code and encryption.** The textbook order, a code over encrypted packets, lets
  each rebuilt packet be checked by its own tag. In the slowest mode of one link it would have left 295 bytes, where the usual datagram needs 308. (a
  private radio project, 2026-12-31; computed)
- **Before choosing how far a radio hops, ask how many calibrations the chip stores and when it may calibrate.** The
  LR2021 stores three front-end calibrations, calls a new image calibration necessary after a change of more than 10 MHz,
  and cannot calibrate while it receives or transmits (p. 113 to 115). A radio that hops over hundreds of MHz runs
  uncalibrated nearly always. Put the loss into the budget (there: image rejection of 35 dB in place of 45, assumed), or
  stay in one narrow band for a while. (a private radio project, 2026-12-30; read)
- **Calibrate before loading a packet.** The LR2021's `CalibFE` uses the 1024-byte packet buffer as its working memory. A
  bench command loaded the packet, then calibrated, and sent rubbish. Ask of every command what it does to the buffer.
  (a private radio project, 2026-12-30; found with a model of the chip)
- **Look up the reset state of every pin that can start something.** The LR2021's DIO5 and DIO6 have pull-ups after a cold
  start (p. 123). Used as trigger inputs they see a rising edge at power-up. Put triggers on pins that wake without a
  pull. (a private radio project, 2026-12-30; read)
- **Find out what BUSY means for each way of starting.** The LR2021 raises BUSY for a command, and not when a DIO pin
  triggers the change (p. 84), so "from the trigger until BUSY falls" measures nothing. Send a status command right after
  the trigger: BUSY then falls when the change of mode is over. Compare that once with the radio signal itself on an
  analyzer. (a private radio project, 2026-12-30; found with a model of the chip)
- **A chip's "sent" comes later than the last bit.** The LR2021 raises TxDone when it has reached the state behind the packet, some 80 us later by its
  data sheet's times. A program that measures the gap between two of its own packets from that moment printed 657 us where 748 were on the air. A
  detector at the antenna jack is the judge. (a private radio project, 2026-12-31; simulated)
- **Load the maker's patch after every reset, not once.** The LR2021's patch sits in RAM and is lost at a reset or a cold
  start (p. 233). Make it part of the one function that resets the chip. (a private radio project, 2026-12-30; read)
- **Set every setting of a mode again after each change of mode: what the chip keeps through it is not in the data sheet.** The LR2021's list of hop
  frequencies survived a change from LoRa to FLRC and back in a model of the chip, and the driver's author had believed the opposite. The network's
  time packet then hopped although nobody had told it to, and no radio could join. The sheet promises neither. A scenario that used both modes found
  it; the driver now switches hopping off explicitly every time. (a private radio project, 2026-12-30; found with a model of the chip)
- **A radio chip's own noise figure may stand in no data sheet: work out its range, and carry the range.** For the LR2021 it can be inferred from the
  tabulated sensitivities and an older chip's demodulator thresholds: 1.5 to 4.5 dB, by the setting that is taken. Two boards of one project had
  assumed 6 and 4.5 dB. Behind an amplifier it matters little: over that whole spread the sensitivity at the antenna jack stays within 1.6 dB of the
  data sheet's; with the amplifier bypassed the noise figure at the jack is 10 to 13 dB. So the chip's sensitivity on its evaluation board is one of
  the first things to measure. (a private radio project, 2026-12-30; computed)
  An inferred figure stays marked as inferred, with both ends, wherever it is used. One stood in a script as "4.5 dB" beside figures from data sheets, and
  three pages then said that the front end "buys 1 to 2 dB". With both ends (1.5 to 4 dB) carried through, the gain was nothing within 1.8 dB either way.
  (a private radio project, 2026-12-30; computed)
- **When an option's whole gain rests on one assumed figure, print the assumption beside every result, and sweep it.** A narrower mode was to raise
  the share of packets that arrive from 51 to 78 %. That holds if the receiver keeps the next channel out by 30 dB; with 10 dB the option gains
  nothing, with 20 dB a third of it. The chip's data sheet gives the figure for other modulations only (LR2021, Rev. 2.2, pages 49 and 50). So the
  page says "assumed: 30 dB" and gives the results for 10, 20 and 40, and calls this the first thing to measure before anybody relies on the option.
  (a private radio project, 2026-12-31; simulated)

## Protocols for hopping radios

- **What a lost radio needs to follow a packet must not depend on what only that packet can tell it.** A network's time
  packet changed frequency while it was sent, and the rule for its later frequencies used the slot number, which only the
  packet itself carries. A radio that knew the time could follow it; a lost one could not. In simulation no lost radio
  found the network in 300 s (5 seeds). With a rule made from the date alone the same radio had it in 24 s. A review on
  paper had passed the first rule. Start every protocol's test with a radio that knows only what was loaded into it by
  cable. (a private radio project, 2026-12-30; simulated)
- **A search weighs what it could have heard, not that it has listened, and begins at the likeliest place.** A radio that did not know the date
  lowered the likelihood of each day on which it had heard nothing. A third of its listening was in a mode in which there is four times less to hear;
  it counted as much as the rest, against the right day too, and 5 of 40 runs did not end in 40 minutes. Weighed by the chance to hear, all 40 ended,
  and in one case the time for half of the runs fell from 633 to 123 s. With starting weights that fall faster with the days since the last contact,
  1/(1 + 2 d) and not 1/(4 + d), the slowest of 220 runs ended after 390 s and not after 2,732, because most devices are switched on again soon. (a
  private radio project, 2026-12-30; simulated)
- **Hopping inside a packet makes long packets weaker, unless the code can bridge a lost dwell.** LoRa's code rate 4/5
  cannot. With eight dwells in a packet and 20 % of the channels blocked, 0.8^7 to 0.8^8, or 21 to 17 %, of the
  full-length packets arrive. Use a stronger code interleaved over more than one dwell, shorter packets, or a repeat on
  other channels. (a private radio project, 2026-12-30; simulated; the cures not tried)
- **A signal wider than the channel grid touches several channels: count them before working out the loss.** 0.74 MHz on a
  grid of 0.5 MHz touches three. With 20 % of the channels blocked, 1 - 0.8^3 = 49 % of the packets are lost, not 20 %.
  (a private radio project, 2026-12-30; computed, and simulated to within 1 %)
- **If the two ends send with different power, choose mode and path by what the other end hears.** A base station sent
  14 dB more than the small radios. A radio that chose by the strength it received followed a base station that it could
  not reach itself, and 0.1 to 0.4 of its messages arrived. With the 14 dB taken off first, all did. (a private radio
  project, 2026-12-30; simulated)
- **A radio that has a guaranteed slot must not use the free slots as well.** Ten radios with granted slots also sent in
  the slots that anyone may use, hit each other's packets, and delivered 0.43 to 0.53 of their messages; 1.0 once a grant
  excluded the free slots. (a private radio project, 2026-12-30; simulated)
- **Radios that are switched on together collide on the first try, always.** Exponential back-off starts only after the
  first collision, which is too late. Skip a random number of chances before the first try as well (there: 0 to 15).
  (a private radio project, 2026-12-30; simulated)
- **Two radios that have no address yet share one nonce.** Where a cipher's nonce is made from the sender's number and the
  time, every newcomer is sender 0: the same key with the same nonce, which a counter-mode cipher (CCM, GCM) must never
  see twice. Give the packet that asks for an address a key of its own, derived from fresh random bytes that are sent in
  clear ahead of it. Found while writing the simulator's nonce audit, which looks at every encryption of every run and
  fails on a repeat: write that audit early. (a private radio project, 2026-12-30)
- **A nonce made from the time means silence after a restart, until the time has passed the stored mark.** A radio that
  lost its supply does not know which nonces it has used, so it stores a mark that lies ahead of the time and stays quiet
  until then. "One write in 10 minutes" would mean up to 10 minutes of silence. With the mark 10 s ahead, a small write
  every 5 s, spread over 64 kB of flash, lasts about 4 years of sending without a break. (a private radio project,
  2026-12-30; computed)
- **Count propagation in the time budget.** It is 3.3 us for each km: 25 km is 83 us, most of a budget of +-100 us. A
  radio that sets its clock by the packets it receives also answers late by twice the path. (a private radio project,
  2026-12-30; simulated)
- **A rejection figure is for one strong signal: add up all of them.** 50 dB looks ample. With a fifth of all channels of 0.5 MHz occupied at -60 dBm,
  and each weakened by 50 dB in every channel up to 8 MHz away, some six of them reach a clear channel: -102 dBm together, 12 dB above the receiver's
  noise. That simple model may be 5 to 7 dB too pessimistic, since the chip's sheet gives 65 to 79 dB for another modulation and nothing for the one
  in use. So measure the rejection at 1, 2, 5 and 10 MHz before a range is promised beside strong neighbours. (a private radio project, 2026-12-30;
  computed and simulated)
- **A limit on sending must first count what the network cannot do without.** With 40 ms allowed in any second there was no room for the time packet
  and the answer to a newcomer (36 ms each). The time packet still went out and no new radio got in within 120 s, while every test with radios that
  were already members passed. Fix the order (time packet, answer, the rest), let the rest leave room for the first two, and test the lowest value
  that is accepted with a newcomer. The limit now never goes below 100 ms. (a private radio project, 2026-12-30; simulated)
  When two kinds of traffic share a channel, find out whether both fit before arguing about their order. A cleverer order only moved the loss from the
  one to the other: the first alone filled 98 % of the packets. One number, the share of the packets that the first load needs, says so before any
  simulation. (a private radio project, 2026-12-30; simulated)
  **Before one user gets all of a resource, ask what else he used it for.** With all six slots of a cycle given to a radio for its largest traffic,
  its own short messages had none, and "I am too warm" was among them. (a private radio project, 2026-12-31; simulated)
- **A rule that measures what it changes argues with itself: subtract your own change before you compare.** A program chose a link's speed by the
  measured signal-to-noise ratio. A faster mode is sent with less power, so after each step up the ratio fell and asked for a step down. (a private
  radio project, 2026-12-31; simulated) Three more ways in which such a rule fooled itself:
  - **Losses in heaps are not losses by chance.** A sender that saves up sending time spends it early in each cycle, so all its silent slots lie
    together. A correction that spread them evenly still took the link for a bad one.
  - **What the sender threw away and what was lost on the way are two counters.** Give a packet its number when it leaves, not when it is taken in, or
    each one that is dropped for its age looks like a loss by radio.
  - **A curve of averages does not say which one was lost.** Loss against the mean ratio is not enough for a rule that looks at the weak tail; it
    needs the pairs. Simulate both extremes, and show that the answer does not depend on it, or say how much.
  - **A cure can be eaten by the rule beside it.** A repair code gave back nearly all lost packets. The rule that chooses the speed still counted them
    as lost, and slowed the link down until the stream no longer fitted. Ask what each neighbouring rule makes of your cure. (a private radio project,
    2026-12-31; simulated)
- **A message that must arrive once, over a way that confirms nothing, is sent several times under one number.** "Send it once" and "it must arrive"
  contradict each other there. Three copies with the same count satisfy both, because the receiver shows one. (a private radio project, 2026-12-30;
  simulated)
- **When the end of something is repeated for safety, stop repeating it as soon as the same thing is given again.** A time slot was taken back, and
  the word was sent several times because some may be lost. Meanwhile the slot was given anew, and the next repeat of the old word ended the new one.
  A unit test against an independent list of the slots' owners found it, in one of 40 random runs of 388 steps each. (a private radio project,
  2026-12-31; found by a test)
- **Position = part number x part size is right only while the size stays.** A message in two parts was cut by the room in a packet, and the room
  changed with the radio's speed in between. The second part's place then lay behind the message's end, `length - at` wrapped round because both are
  unsigned, and a full part was sent from the memory behind it: 62 bytes from behind a message of 37. Store the position in bytes, begin again when
  the size changes, and compare before you subtract. (a private radio project, 2026-12-31; shown in an independent review)
- **Planning the next step must not take away what the present one still needs.** A radio planned its next time slot before it had judged the packet
  that was coming in. Planning the first slot of a new key period changed the keys, and the last packet of the old one was opened with the new key and
  thrown away as a forgery. Keep the old key until the last packet of its time has been judged. (a private radio project, 2026-12-31; shown in an
  independent review)
- **Give the pins that select a hop profile a Gray code.** Three pins that change together pass through wrong profiles for some nanoseconds; in a Gray
  order only one pin moves. (a private radio project, 2026-12-30)
