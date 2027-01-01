# Stored state, power cuts, locks and limits in a program

What a program must keep when the power goes, what it can do only once, how one program runs several units, and how it
keeps a limit. Most of it was found by simulated power cuts and planted faults; none of it has run on hardware yet.

## Power cuts and stored state

- **Test a power cut by cutting the power, not by stopping the program.** One bench could only stop its simulated units, because the simulator refused
  to switch some of them on again. Once it could, one afternoon found a repeated nonce, a fault counter that blamed the wrong part, and settings that
  were lost. The first true cut also showed that a part needs 0.3 s before it can answer, which the program had taken for "not there". (a private
  radio project, 2026-12-30; simulated)
- **Cut the power inside every write, and between the two halves of every change that takes two steps.**
  - In the model of the flash, let the bytes be anything between old and new. Two records written in turn are not enough: the reader must also fall
    back when the newer one is broken, and a log must read back what it wrote, because a torn page does not take the next entry.
  - On the PC, kill the program once after each step of every two-step change.
  - **Cut it right after every event too, not only at random or at quiet moments.** A scenario with a restart had passed for days, and a page said "no
    number is given out twice"; its cut came long after the last newcomer had joined. (a private radio project, 2026-12-31; shown in an independent
    review)
  (a private radio project, 2026-12-30; simulated)
- **A simulated flash memory takes the real part's time, and loses what it had not finished.** One that stored in no time made "stored" and "asked to
  be stored" the same thing, so a number could be given away before the memory knew it. With 1 ms for a write, 45 to 400 ms for an erasure and a power
  cut in between, two hidden faults showed at once. Every test that pulls the power "right after" a command then becomes another test: one that had
  passed for days lost its settings from then on, as a real board would have done all along. Give the interface a way to ask "is everything stored?",
  and let tests and tools wait for the answer. (a private radio project, 2026-12-31; simulated)
  **The last line of a tool is the permission to pull the cable.** A radio answers "yes" before its memory is written, so the set-up tool asks until
  all is stored, and says so last. (a private radio project, 2026-12-31; simulated)
- **List everything that survives a restart and everything that begins again at 0, and look for whatever joins the two.** A radio kept its key over a
  power cut, and its report counter did not: two different reports under one key and one nonce. The simulator remembers and compares every encryption
  of every run, and the fault showed the first time that a test cut the power of a radio that was already a member and had something to report. The
  cure is a start number that only grows, as a part of the nonce. (More on nonces: [radio chips and
  protocols](radio-chips-and-protocols.md#protocols-for-hopping-radios).) (a private radio project, 2026-12-30; simulated)
  Counters that begin again look like old messages to a receiver that drops repetitions by number: after a restart from 0, 83 % of a radio's messages
  were dropped. Begin at a stored place, and let a number count as known only for as long as a repetition can still come. (a private radio project,
  2026-12-30; simulated)
  **Whatever shares a nonce or a counter must also share the rule that keeps it from repeating.** A slot number was safe after a power cut because the
  radio stored how far it had come whenever it sent. A second transmitter used the same numbers and did not move that mark: after a restart the same
  number could have come twice under one key. (a private radio project, 2026-12-31; found in review of the code)
  **A device that was off for seconds may never have been away for the others.** A base unit kept a radio as its member through a short power cut. The
  radio's counter had begun at 1 again, unnoticed, and its second alarm with the number 1 counted as a repetition of the first. Give such numbers an
  age. (a private radio project, 2026-12-31; simulated)
- **Whatever you hand out is stored before the other side can use it.** Ask of each counter: what if the power fails right after this line? A radio
  that gave out members' numbers stored the next free one only with its regular write, every 5 s. With its power cut soon after a number was given, it
  gave the same one to a second radio: in 14 of 48 runs two radios then used one key with the same counter. Stored in the same step, none of 25 runs
  did. If another core does the writing, the message with the number waits until the entry is there. (a private radio project, 2026-12-31; shown in an
  independent review)
  - **Whoever restarts a sender must know which numbers were used up.** A program that starts again within the same tenth of a second may encrypt a
    second packet for a time slot that the one before it had sealed already. Leave the first slots after a start out. (a private radio project,
    2026-12-31; found by reading, then planted and seen)
  **"Another one follows" must be stored, too.** A second change of a network's secret, ordered while the first was still under way, stood only in the
  program's memory. After a restart in between, a member that had been removed would have kept a valid secret. (a private radio project, 2026-12-31;
  found by reading another program's cures, then simulated)
- **While a new limit is being stored, the old one still holds: keep the limit that is asked for apart from the limit that is stored.** A radio may
  send up to [a stored mark that lies ahead of the time](radio-chips-and-protocols.md#protocols-for-hopping-radios). To move the mark its program
  overwrote the variable and waited for the memory. In between it had no valid mark, although the old one was good for 5 s more. (a private radio
  project, 2026-12-31; simulated)
- **Whatever may never be used twice needs a memory of what was used, and that memory outlives the list of present users.** A base unit gave its
  members numbers, and the number makes a packet's counter unique under the shared key. At each change of the key it began again at 1 and skipped only
  the members that it knew at that moment. A power cut empties that list, and a unit reported lost is taken off it while it still holds the valid key.
  Either way two units had one number in 16 of 16 runs, with 575 to 581 pairs of packets under one key and one counter in the first case. What the
  reviewer proposes: go on behind the highest number that a member holds, which gave no such pair in 16 runs; or, better, one bit for each of the 254
  numbers, 32 bytes in the stored entry, which taking a member off does not clear. (a private radio project, 2026-12-31; simulated, found by a third
  reader)
  **Cured with one bit for each number; the cure needed all steps on paper and not the one at which the fault was seen.** Noted when the key changes,
  the bits miss a member that is removed after the announcement: whoever has been told of a key has it, long before it is in force. And the old bits
  may go only after the new key is stored. Ask at each step (announce, first member told, change, stored) "and if somebody is removed, or the power
  fails, here?" Each answer is a test now, and each fails without its cure, with 485 to 631 pairs. (a private radio project, 2026-12-31; simulated)
- **A device that comes back repeats its last order: treat the repetition as the same order.** After a restart a controller announced the same new key
  again. The first version of the program then cleared its note of who had heard it the first time, and those members were out of reach by then. (a
  private radio project, 2026-12-31; simulated)
- **A retry must not destroy what it falls back on: before it erases, it knows where the last good copy lies.** A log in flash went on to the next
  sector and erased it whenever no page took the entry. With every page refusing, the last good entry was still there after 15 turns and was gone
  after 16, which take about a second. Keep the sector of the newest entry that was read back as good, and never erase it before another one is. (a
  private radio project, 2026-12-31; simulated with the memory's model, the second is an estimate; found by a third reader)
  The cured log never erases that sector, and waits 1 s after a write that failed. Without the wait it made 44,040 erasures in 44 s: at that pace half
  an hour uses up the 100,000 that each of its 16 sectors is good for. (a private radio project, 2026-12-31; simulated, the half hour is a sum)
- **Ask what a device forgets without power before you load anything into it.** A table that was loaded at set-up was gone after the first power cut.
  Write down for each thing that is loaded whether the device keeps it, and who loads it again if not. (a private radio project, 2026-12-30; read in
  the other program's source)
  **Before a program is given a duty of safety, ask what is left of that duty after the power switch.** A command that limits the sending time existed, its
  range fitted and its tests passed; its limit would have been gone at the first power-off, unnoticed, because "not stored" stood in one cell of a table.
  Now a test switches the unit off and on and compares. (a private radio project, 2026-12-30; simulated)
- **A setting written to a chip's working registers and not to its stored configuration is gone at the chip's next reload: look up when that is.** The
  RV-3032-C7 clock copies its stored settings over its registers 66 ms after power-on, and again one second before every midnight unless a bit forbids
  it. A program wrote "change over to the coin cell" within the first 66 ms and read it back correctly; at the next power cut the clock and the 16
  secret bytes beside it would have been gone, on every unit. A bench test of a minute passes or fails by how long the program took to start. Search
  the sheet for "refresh", "recall" and "EEPROM". Wait until the chip says that it has loaded, then forbid the reload or store the setting. (a private
  radio project, 2026-12-30; read in the manual, then simulated)
- **"Not there" can mean "not yet".** Wait for a part that has just started before you offer to set it up for good. (a private radio project,
  2026-12-30; read in the other program's source)
  A tool that had only been tried on units that had been on for a while met this as soon as it was used right after switching on: it did not know the unit.
  A new way of using an old tool needs a test of its own. (a private radio project, 2026-12-30; simulated)
- **When a device learns to start by itself, look again at every state in which you leave it.** A radio made ready without an antenna was harmless as
  long as somebody had to start it. (a private radio project, 2026-12-30; found by reading)
- **Do not store what a control loop changes.** Levels that arrive while a unit is being set up are kept in flash; levels that arrive while it runs
  are only in force. A loop that lowers the level with the temperature would otherwise write the flash every few seconds, and wait for it. (a private
  radio project, 2026-12-30)

## Locks, keys and steps that cannot be undone

- **Before locking anything for ever, read it back and compare; after it, try it.** The settings of a secure element (ATECC608) can be locked once.
  The order write, read back, compare, lock with a checksum, trial was cut off by a simulated power failure at 118 places, and came to a good end each
  time that it was repeated. The program that starts such a step asks first, takes only an exact yes, and has a test that a missing answer changes
  nothing. (a private radio project, 2026-12-30; simulated)
- **Two chips that share a secret also share a bus, and somebody can hold a probe to it: ask of each result whether it passes in clear.** The ATECC608
  has a mode that covers it, and a setting (ECDHPROT) that makes that mode the only one; the maker's ready-made variant leaves it open. The one
  exception, the covering secret itself at the set-up, belongs in the instructions for the person who does it. (a private radio project, 2026-12-30;
  read, not tried on a chip)
- **Say in the name or in an assertion of a decryption function whether its length counts the tag; a comment is not enough.** Where the length leaves
  the authentication tag out, the function will be called with the tag included. It happened twice in one program, with a message of 26 bytes and with
  a stored record. (a private radio project, 2026-12-30)
- **Whoever searches memory for a secret must know every form in which it can lie there.** A test looked for a key's plain bytes in a buffer whose
  frames are written in COBS, which puts something else in the place of each zero byte. For one random key of 16 bytes in 16 it would have said
  "nothing left" whatever was left. Let the test first find every secret where the design puts it, exactly as often as it must be there; choose
  awkward keys, a zero in each; and search round the end of a ring buffer, which cuts one in two. (a private radio project, 2026-12-31; simulated)
- **`memset` at the end of a function does not clear a key.** The compiler sees that nobody reads the variable again and leaves the call out, as the C
  standard allows. Of three such lines, for a key, its round keys and a page of memory, one call was left in the machine code (GCC 14.2.1, `-O3`,
  Cortex-M33). Write through a `volatile` pointer in one function that everybody uses, and look into the built program once. (a private radio project,
  2026-12-31; seen in the disassembly)
- **A static buffer inside a function is forgotten by the code that erases and by the test that searches.** Two working buffers of 0.5 kB kept the
  last message, keys included, after "erase everything". Put all state into structures that both know, and let a script (`nm` on the object files)
  refuse every other variable. (a private radio project, 2026-12-31; found by a test)
- **An operation that wears a part must have a price for whoever asks for it.** A radio with a wrong key repeated its request without a pause: 20 in
  85 s, each one a write into a memory good for 400,000. Growing pauses, a memory of what has been answered, and a limit on how much runs at once
  turned the worst case into one line of arithmetic: 1.2 million writes, three in 7.7 s, last 36 days. (a private radio project, 2026-12-30; simulated
  and computed)
- **A button that erases needs a time, and the time needs a test with a line that rises late.** 20 ms is enough against a spark, and not against a
  slow edge or a bad contact. Measure the time with a clock, not by counting turns of a loop whose turns last 1 to 16 ms. Its line also needs a
  resistor on the board: see [resting levels](../schematic/checks-and-resting-levels.md#resting-levels-of-control-lines). (a private radio project,
  2026-12-30; simulated)
- **What must not wait stands first in the function, before every early return.** A command to erase the keys was carried out by a routine that writes
  the log first, and that returned at once for as long as the log's entry was not stored. With a worn memory it never was: 100,000 turns after the
  command the keys were still there, and after a power cut the radio used them again. The comment beside the lines said "an erasure does not wait". (a
  private radio project, 2026-12-31; simulated, found by a third reader)
  Cured: the routine looks for a wanted erasure before anything that can fail. (a private radio project, 2026-12-31; simulated with a memory that
  takes no entries)

## One program that runs several units

- **Take all decisions about a group before you change its first member.** Setting up one of three units updated the note by which the other two were
  judged, and they kept their old settings. (a private radio project, 2026-12-30; found by a test)
- **A rule that gives away what is spare must be able to take it back without being asked twice.** Spare time slots went out as second copies for
  units that had one already. A newcomer had to ask again after one had been freed; its second request was lost, and the slot was given away once
  more. One unit of five got 1 to 39 % of its messages through. A queue of promises cured it, 42 % and more, all that the simulated link allowed. (a
  private radio project, 2026-12-31; simulated)
  **A place that is being cleared is not free yet, and it is not missing either.** A rule that looked for room counted such places as none and threw
  somebody out. Counted as room, they made it believe that nobody wanted them. Give them a state of their own. (a private radio project, 2026-12-31;
  simulated)
- **One bad entry in a list must not stop the loading of the others.** A single key that the radio refused kept a whole network from starting. Plant a
  bad entry in the middle of the list. (a private radio project, 2026-12-30; found by a test)
  The same for a number that a newer program may send: a client looked up a 4-bit stream number in a list of six names, and one packet with a seventh
  would have ended the program. Count what you do not know, drop it or show the bare number, and go on. (a private radio project, 2026-12-31; found by
  a fuzzer)
  **A decoder that raises an error hands the whole program to whoever sends.** One number out of range in one message ended a second program of the
  same project. Catch the error where the message comes in, leave that message out, and count it. (a private radio project, 2026-12-31; simulated)
- **A list and the event that needs it may come in either order.** The keys of the next period reached a computer before the list of channels that
  belongs to them; it set its radio up without the list, and again each time the list came. Wait until just before the event, then use what is there.
  (a private radio project, 2026-12-31; simulated)
- **A start that fails must give back what it took.** A refused start kept its lock on the data folder, and the next start was refused for the wrong
  reason. (a private radio project, 2026-12-30; found by a test)
- **Forget what a unit had counted before you restarted it.** A comparison with the old count called a good start a failure. (a private radio project,
  2026-12-30; simulated)
  **A test, on the other hand, adds up over all starts.** Its criterion "no faults seen by the driver" read the driver's own counter at the end of the
  run, and a restart had cleared it. It came out only because a difference of -1 was printed as 4,294,967,295. (a private radio project, 2026-12-31;
  simulated)
- **A cause that clears itself needs a latch of its own, and the latch is armed only after the event is over.** Without one, let the program say "a
  guess" or "not known", and never name the last thing it saw. An input port that keeps the first change of a line until it is read keeps the wrong
  one if it is read too early: when the event is over, read it once more, and until it is quiet, since a port of the TCAL6408 kind
  catches both edges. Write the simulated latch from its data sheet, not from what you expect of
  it; that is how this was found. (a private radio project, 2026-12-30; simulated)
- **A diagnosis that switches off its own evidence must be kept until the power has been off.** A program stopped a converter because an amplifier
  drew current while it should be off. With the converter stopped the current fell back below the limit: a program that looked again would have found
  all in order and switched it on, once a second. Keep the verdict in a place that survives a restart of the program as well; here a thermometer
  chip's own limit registers hold it. (a private radio project, 2026-12-31; simulated)
  **When a guard acts on what it watches, look in the circuit for what lets the watched line go.** A program takes a permission away because a "busy"
  line stays low too long, and gives it back after a second of quiet. Were that line made behind the permission, it would rise at once, and a unit
  that hangs would soon send again. Here it is made ahead of it. The program's simulation had assumed so, and only the netlist could say that it is
  true. (a private radio project, 2026-12-31; read in the netlist)
- **Repeat a command that got no answer once, then give up loudly.** With 2 % of all transfers on an I2C bus damaged, 6 of 60 exchanges failed; with
  one repetition none did. (a private radio project, 2026-12-30; simulated)
- **A number with a special meaning ("0 = everybody") must be out of reach of names and lookups.** A unit that an operator names "all" would have become
  one. (a private radio project, 2026-12-30; found by reading)

## Limits and budgets in a program

- **Round down where a budget binds, and check by turning the rounded value back into the budgeted quantity.** A table of levels rounded to the
  nearest half decibel put 5.0 where 4.83 was allowed, and took up to 0.7 W more than the supply had: half a decibel is 12 % of the power. It showed
  in one case of 300, so test with made-up tables whose every entry lies just above the middle between two steps. Round to the nearest only where a
  wish sets the value and not a limit. (a private radio project, 2026-12-30; found by a test)
  Another program that reads such a table rounded to the nearest half decibel again: 33 of 67 steps were driven above their entry, by up to 0.23 dB.
  (a private radio project, 2026-12-31; computed by a third reader)
  Cured there by rounding to the nearest inside the range and down at its top. (a private radio project, 2026-12-31; simulated)
- **"Lowest" is not "harmless": work out what the lowest setting still gives and takes.** One amplifier at its lowest still gave almost 1 W on some
  channels and took a third of the supply power of full output; a page had called it weak. (a private radio project, 2026-12-30; computed)
- **A rate limiter whose bucket is smaller than one packet lets nothing through, for ever.** Test it at its smallest setting. (a private radio
  project, 2026-12-30; found by a test)
- **Limit an average by a small purse that fills all the time, not by a sum over a window.** "At most 28 % of any second" let a transmitter send for a
  part of each second and then rest: pauses of up to 58 slots of 5 ms, and an amplifier's pad 2 to 3 K hotter than with the same share spread evenly.
  A purse that holds 40 ms and pays for each slot gave the same share with pauses of 3 slots. The purse must still hold the largest single packet (the
  rule above). (a private radio project, 2026-12-31; simulated)
- **A limit on heat is one sum over one sliding window: "half of the time, and no burst longer than X" lets a train of short bursts through.** They
  heat like one long burst. Under such a rule 250 ms of sending, a pause of 5 ms and 250 ms more were allowed, and took a transistor's channel to
  225.7 °C of 225, where the even pattern stayed below. "At most X in any 2X" closes the gap. It also makes the worst pattern a linear program, since
  the heat is a sum over slots and the rule a set of limits on sums: with slots of 5 ms it takes seconds and gives a bound, and random patterns then
  only check the program. The first of them came out hotter than the bound, because they broke the rule where two windows met. (scipy `linprog`; a
  private radio project, 2026-12-31; computed)
- **Build a limit on the most that the format allows, not on the usual value: "the longest packet" is computed from the largest payload.** A heat rule
  stood on the everyday packet of 48 bytes, 267 ms. The format allows 60 bytes, which last 308 ms. At that length the margin was 0.4 K, and a program
  that enforced the 267 ms would have refused packets which the system sends. Let the script compute the length with the modulation's formula. (LoRa;
  a private radio project, 2026-12-31; computed)
  Let the test that sees all the traffic print the longest packet that occurred, and compare it with the limit. (a private radio project, 2026-12-31;
  simulated)
  The same for the part that a limit protects: [the worst one that is still good](../power/fuses-and-limits.md#limits-beside-limits), not the typical
  one. (a private radio project, 2026-12-31; computed)
- **Beside a limit, say what it limits and what enforces it: a part, a program, or nobody.** A table gave a limit for a signal's peaks at each
  frequency. Two programs kept the mean 4 dB below it, a figure found for an amplifier that flattens the peaks just there. On nine entries the limit
  is lower for another reason, the voltage at a switch, and lies 0.5 to 2.6 dB below the point where the amplifier flattens. Nothing holds the peaks
  back there, and they pass the limit for 2 to 7 % of the time. Three authors had read the same field, and each took it for something else: the
  envelope, the mean plus a habit, a level that the hardware keeps. Where a driver needs a number that depends on the owner's model of the part, the
  owner computes it into the table, and every driver refuses a table without it. (a private radio project, 2026-12-31; computed)
  **Ask the owner of the part for the figure that you need; do not work it out from its neighbour.** By the owner's model 33 of the 125 steps want a
  lower mean than those two programs took, by 0.1 to 3.6 dB. That two authors agree says that they read alike, not that it is so. The table now has a
  column for the highest mean of a signal with peaks, for each of three back-offs, found at the level that the signal passes for 0.1 % of the time
  (8.4 dB above its mean). A program with another back-off finds no value and stops. A step of the table's build makes the real signal with the other
  team's transmitter model and compares, so a change over there stops this build. Write "steady carrier" or "mean of a signal with peaks" into the
  row, the field's name and the bar's label. (a private radio project, 2026-12-31; computed)
  **Ask of each tolerance which limit it came from: a limit of one part says nothing about another.** "A good board may take up to 7 % more" had come
  from the electronic fuse of the board that feeds it. For the transistor behind that fuse 8 % more current at the same output are 4 W more heat, or
  24 K, and its channel was over its limit. (a private radio project, 2026-12-31; computed)
- **What a part may do and what it gets are two numbers: publish the second.** An amplifier's table allowed one mode 32.0 dBm at 600 MHz. The program
  sends 28.4 there, because it has one back-off for a whole burst and not one for each channel. A range computed from the allowed level would have
  come out half as long again as the true one. Follow a level through every program down to the register before it goes into a link budget. (a private
  radio project, 2026-12-31; computed)
  **A cap on a level is worth as much as the knowledge of the gain.** A program sets its level by the drive. With the gain unknown by 5 dB, a cap of
  39 dBm can come out at 44. A board whose gains nobody has measured gets 5 dB less drive now. (a private radio project, 2026-12-31; computed)
  **In a table they are two rows, and not one with a condition.** As one figure with an "if" it had to be explained on seven pages. (a private radio
  project, 2026-12-31; read)
- **When two rules guard one thing, say what each of them protects, and let the stricter one count.** An amplifier's own table limits the time of
  sending by the plate's temperature and protects the transistor, within seconds. The control program's steps bring the plate back to 60 °C, within
  minutes. With the steps alone a plate that warmed fast could send for 250 ms of a second where the table allows 150 or 100. The program then read the
  table from the amplifier's file, and the stricter held. (a private radio project, 2026-12-31; simulated)
  **When the other rule's limit moves, ask whether your own can still reach its aim.** The steps wanted the plate back at the table's first row. A new
  table began at 52 °C, and in full sun the plate is at 53 °C with nothing sent. The steps would have gone down to the last one on every sunny day and
  stayed there, with every number read correctly from the file. They are gone, and the table alone holds now. (a private radio project, 2026-12-31;
  simulated)
  **Try the two together, with everything that spends from the limit.** One rule cut a radio's sending time by its heat, and another program's rule
  chose how many time slots fit into that. Each was right in its own test. But the second one's test sent the largest kind of traffic alone. With ten
  short messages a second beside it the sum passed the limit by a few tenths of a point, and the two rules together would have taken half of the slots
  away. Run one rule's answer through the other's simulator. (a private radio project, 2026-12-31; simulated)
- **Tie a rule to what causes the danger, not to a setting that usually goes with it.** One long packet, 267 ms, does not obey a lowered limit on
  sending time: under limits of 100 and 150 ms in any second 235 were counted. A warm unit that sends it has to stop earlier than others. The rule for
  that asked whether the range was set to its widest, but the packet belongs to two of the three timetables, whatever the range. So units without it
  stopped for nothing, and units with it went on. It was found when the author of another page asked whether every packet is counted. (a private radio
  project, 2026-12-31; simulated)
- **Judge a reading by the range that its author calls healthy, not by the limit at which the protection acts.** Between the two lies the broken board
  that still works. Ask as well what one moment can show. A program that does not know when the radio sends sees idle current and full current in
  turn: the least of twenty looks at uneven moments is the idle one, and a detector counts only while the current shows a burst. (a private radio
  project, 2026-12-31; simulated)
- **Know which side of an error is the dangerous one, and send every unknown to the other.** A correction that is taken off a thermometer's reading makes
  the plate look cooler than it is. So its author publishes the least value, a rule for a whole band is not taken from its hottest channel, and power
  that nobody counted counts as none and is never guessed. (a private radio project, 2026-12-30; computed)
- **"Not measured" needs a value of its own, and the reader must keep it.** A correction that was missing was read as 0 dB, and a board measured in part
  passed for a measured one. (a private radio project, 2026-12-30; found while writing a test)
  **A register that has not been written yet holds a number that looks like a measurement.** A thermometer chip reads exactly 0 °C until its first
  conversion. Taken as a reading it means "cold, everything is allowed": a planted fault of this kind brought a simulated amplifier's pad to 97 °C.
  Refuse exactly that value, and allow nothing before the first real one. (a private radio project, 2026-12-31; simulated)
  **One return value must not mean two things.** A function that asks a radio chip for its state returned 0 for "somebody else has the bus", and also
  when the chip's status read 0. The program took both for "go on". With a simulated chip that has lost its supply and answers zeros, the amplifier
  stayed on without a signal for 33 ms, and for 206 in the slowest mode, where the limit is 1. With a value of its own for "could not ask" it was 0.5
  ms. (a private radio project, 2026-12-31; simulated by a third reader; that a real dead chip reads 0 is an assumption)
  **Nor may one field mean two things in two messages.** A short message, "cool again", carried no share of time, and the reader took it for 100 %.
  The full report beside it said 45, and the reader believed whoever spoke last: a time slot came back every five minutes and was refused again. A
  trace over twenty minutes showed it; the scenario had always stopped after seven. (a private radio project, 2026-12-31; simulated)
  **Refuse the word of all zeros and the word of all ones before you look at a field.** With zeros refused that amplifier's time without a signal is
  0.54 ms, in the slowest mode too. How the real chip reads without supply is a measurement for the bench. (a private radio project, 2026-12-31;
  simulated)
  **And that value counts as the worst good part, not as the usual one.** A transistor's maker names no largest current, so each board's is measured
  and kept in its memory. A byte that was never written reads as 108 % of the table's current, the most that a good board may take. The other way
  round the board that nobody has measured is the dangerous one, and nobody notices. (a private radio project, 2026-12-31; computed)
  The program that reads this memory had taken an empty one for "no correction", that is, for a board as good as computed. (a private radio project,
  2026-12-31; computed)
  **Believe a reading only between the least and the most that a good part can give; outside of that the worst counts.** A current meter that is stuck
  at zero says "no heat", and would have switched a heat rule off. (a private radio project, 2026-12-31; simulated)
  **Ask of every stored number what happens while no program can store it.** "Never measured counts as the worst good part" is safe for an unknown
  board, and not for one that was measured and found worse than that: the bench knows it, and the program that reads the memory does not. (a private
  radio project, 2026-12-31; read)
- **Do not note "done" before the called function has said that it worked.** A function that returns nothing cannot say so. New keys were noted as
  stored although the chip that holds their lock had not answered; after a power cut the old ones were there. And a driver noted a new output level
  although the radio chip had refused the command: it sent stronger than the program believed. (a private radio project, 2026-12-31; shown in an
  independent review)
- **Store with a value the time at which it was valid, and say what is used when it is too old.** A date, a level, a temperature, a permission without
  its time grows wrong in silence. (a private radio project, 2026-12-31)
  - A radio that had lost its network searched for it on the channels of the day on which it was lost, because the day had been kept as a number and
    nothing moved it on. After 5.7 days 60 of 60 found it again within a day, after a week 15 of 60. Compute the day from the time where it is used.
    (shown in an independent review)
  - No test had shown the first of these, because each began and ended on the same day. Let one run go past midnight. (a private radio project,
    2026-12-31; simulated)
  - A share of sending time that one core computed for the other was a bare number in shared memory. It has its time beside it now, and after 4 s
    without a new one the careful value counts, for a figure that comes every second. (simulated)
  - **A count that guards such a copy is raised before the writing and again after it:** odd means "being written". Raised only afterwards, it lets
    the reader take half of an old and half of a new value and find the count unchanged. (read in the code)
- **Store what was measured, not what was concluded from it.** A board's memory keeps its transistor's current in percent of the table's, as the bench
  reads it, and not the decibels by which its level has to go down. The decibels differ from channel to channel and change with every new table. The
  percentage stays true. (a private radio project, 2026-12-31; computed)
- **A permission that rests on how a thing stands on the bench is proved each time it is used, not once.** A bench command found out by itself whether
  a metal plate cooled an amplifier, and the program counted with the plate until something got too warm. Whoever took the board off had to type the
  command again. Forgotten, it let the amplifier's pad come to 89 °C, and 85 are allowed. Seeing it while sending is too late: the pad is at its limit
  after 1.6 s, and a thermometer beside it that lags by 2.1 s has hardly moved. Each command begins with the same trial of 20 s now. Another author
  found this by reading the page, and no test had. The test takes the board off its plate now, cold and warm. (a private radio project, 2026-12-31;
  simulated)
- **Test a limit with a load that would exceed it, and show in the same test that without the limit it does.** The first load in one test made a unit send
  for 28 ms of a second, and a limit of 100 ms looked kept. (a private radio project, 2026-12-30; simulated)
  **Work out first whether the limit can be reached at all.** A "hot day" was simulated with a sender on for half of the time; the real program with
  its real timetable sends a fifth, and the plate stayed cool with the rule or without it. The scenario needed air of 50 °C to show anything, and that
  is worth saying on the page. (a private radio project, 2026-12-31; simulated)
  **Count what arrives of such a load, kind by kind.** A flood of messages of 90 bytes was to show that a limit is kept, and not one was ever sent:
  the unit refuses more than 61 bytes, with the words "queue full". An older test had believed those words. (a private radio project, 2026-12-31;
  simulated)
- **Judge by the same sample that you counted.** A rule asked "are there 64 good ones?" of one list and took the value from another, which could be
  empty: the program would have ended with an error when slots were taken and given again within a second. It was found because a planted fault failed
  with other words than expected. Read those words. (a private radio project, 2026-12-31; simulated)
- **A device whose sending you cannot measure is limited by the line that lets it send, not by a count kept afterwards.** Two radios shared an
  amplifier that may be on for only part of each second. Adding the other radio's time to the sum when it is over protects nothing. Count each slot in
  full before it begins, and withhold the enable line when the sum is reached: at most 192 ms in any second under a limit of 200. (a private radio
  project, 2026-12-31; simulated)
- **A part's alarm as delivered protects nothing that you did not check.** A thermometer beside a power amplifier came with an alarm at 80 °C. On a
  simulated board at 25 °C it stood at 75 °C for good while the amplifier's pad was at 94, 9 K above its limit. Write the limits at every start and
  read them back, and look once a second whether they are still there: a dip of the supply brings the delivered ones back. (a private radio project,
  2026-12-31; simulated)
  **Write the two limits of a thermostat chip in the order that never crosses them:** the lower one first on the way down, the upper one first on the
  way up. With the limits crossed the alarm may come and go with every reading; the TMP1075's sheet does not draw that case. (a private radio project,
  2026-12-31; read)
- **A protection that waits for a sensor's next regular reading is as slow as that sensor: ask of each link of the chain which clock it waits for.** A
  stuck supply switch was to be answered by setting a thermometer's alarm limit below room temperature. The part measured every 220 ms, so the supply
  went off after 0.24 s, and a warm amplifier's pad had gained 12 K by then. Sleep mode and one ordered conversion, 7 ms at most, brought it to 0.03
  s. (TMP1075; a private radio project, 2026-12-31; simulated)
- **Find a frozen sensor by asking whether it moves when it must, not whether it has been quiet.** "The same reading for a minute" also describes a
  good thermometer on a big piece of metal. "Not one bit of change for 8 s although the load has changed by 15 %" does not. Try how long you may wait,
  too: 20 s looked careful and let the hot pad pass its limit by 5 K. (a private radio project, 2026-12-31; simulated)
  The time is worth what its figures are worth. When the pad's distance from the thermometer was computed anew, 31.6 K and not 28.1, the 8 s let it
  reach 87 °C of 85, and they became 5. (a private radio project, 2026-12-31; simulated)
  **The larger the change, the shorter the wait.** No fixed time did for both ends: 4 s, needed to see a change of 15 % of the sending time, let the
  pad reach 85.1 °C in two of five runs with the largest. Share times seconds as one number, 4 s at 15 % and 2 s from 30 % on, gives 83.3 °C, and a
  good thermometer has moved by some four of its steps by then. (a private radio project, 2026-12-31; simulated)
  **A check "this sensor must read more than nothing" needs the best case of a good unit, not only the worst of a bad one.** A detector for reflected
  power counted as blind if it showed nothing while the amplifier sent. A good antenna sends back so little on some channels that the detector rightly
  shows nothing, and a good unit would have been stopped. Ask for silence on many channels in a row. (a private radio project, 2026-12-31; computed
  from the data of coupler and detector)
- **A rule that lets go "after a while without an error" counts the uses in that while, not the time.** A radio lowered its power on frequencies where
  its antenna sent too much back, and raised it again after a minute without a trip. One that sends twice in 5 s comes to each of its 83 frequency
  pieces every 3.5 minutes: nothing had tripped for a minute because nothing had been sent, every level was up again before its next use, and 67 % of
  the packets were lost for good, against 75 % without any rule. Eight good uses and a minute brought it to 3 %. It was found by running the rule at
  three rates of use before it went into the program. (a private radio project, 2026-12-30; simulated)
- **Let a probe that fails make the next one rarer.** To notice that a fault has gone one must try, and each try costs something; at a fixed interval
  the cost never ends. Doubling the interval after each failed try, up to a limit, took it from 1.1 to 0.06 % of the packets, and a change is still
  noticed within minutes at first and 16 minutes at the latest. (a private radio project, 2026-12-30; simulated)
  **What is taken out of use because it failed gives no more evidence, so nothing ever brings it back.** Rest such a decision on a reading that goes
  on while the thing is not used, and it opens again by itself. (a private radio project, 2026-12-31; simulated)
- **When one setting serves several uses at once, take the safest of them, and test it with a table that is not flat.** A packet that changes
  frequency while it is sent has one power for all of it. The program took the level of its first frequency, and every test had used a table with the
  same value everywhere. (a private radio project, 2026-12-30; simulated)
- **Two thresholds, on and off, differ by what the switch itself changes, and by the noise.** An amplifier was bypassed above a level, and the bypass
  lowered that level by 17 to 22 dB, depending on frequency. With one number for all frequencies it switched every 7 s. With the right number for each
  it still did at one distance, because the level varies by 2 dB; 3 dB more, and it was quiet. (a private radio project, 2026-12-30; simulated)
  One figure for four bands is right in one of them: the step of a receive amplifier differed by 5 dB between the bands, and a limit computed from one
  band let it switch to and fro in the others. (a private radio project, 2026-12-30; computed)
  **The largest values of two columns are not a pair.** That limit had come from a table with "level with the amplifier on" and "level with it
  bypassed", each the largest over all bands. Their difference, 16.5 dB, was taken for a step that is 15.7 to 22.0 dB, and the switch went to and fro
  23 times in 220 s. Give values that belong together in one row, with the frequency at which both hold, and give the difference itself. (a private
  radio project, 2026-12-31; simulated)
- **The end of a warning is defined by what its reader wants to know, and tested in the state in which it should end.** The warning "sending is being
  held back" was to end when the permitted share is back at 100 %. Under a steady load that fits, the share settles at 91 %, so the end would never
  have come. Now it ends when nothing has been refused for some minutes. (a private radio project, 2026-12-31; simulated)
- **Give each choice that takes turns a counter of its own, and pass the turn on when it was used, not when it was offered.** Two choices were made
  from one count, "every fourth" and "13 of 16, then 3", and one of the three always fell on the poor setting; one printed line for each step showed
  it. And one bit that changed with every packet chose between two additions: every second packet had no room for the first, always the same second
  one, and a distant receiver never got it. One timetable of three showed that, the other two worked by luck. Try such rules with every period that
  occurs. (a private radio project, 2026-12-30; simulated)
