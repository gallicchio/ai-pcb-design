# Time, load and chance in tests

Tests that run a simulated board or network: whose clock they follow, what a busy computer does to them, where their random numbers come from, and which moments and units they have to cover.

## Tests in simulated time

- **Start a block at every phase of every counter that runs on between its runs.** A down-converter counted the 20 clock cycles of a sample all the time and set that count to zero
  at a start. At 3 of the 20 places a start could fall, a strobe of the old count slipped past the reset: twice every sample of that recording came half a sample late, once the samples
  were numbered wrongly, and no status bit said so. The tests had tried three places, all good ones; a whole-system simulation met a bad one only because an unrelated command had moved
  its start. The test now starts at each of the 20, with both faults planted. (DroneChirp, 2026-12-30; simulated, and met on the bench: the old design failed 1 of 20 starts, at one of
  the three places named; the new one none of 30)
  - **Many starts in a row do not try every phase if the clocks are locked.** With the processor and the samples on one PLL, 40 starts in one session all fell on the same parity, where
    nothing was wrong. Loading the design again before each start reached 17 of the 20 places in 30 starts. Record the phase of each trial, so that you see which were tried.
- **A long check runs on a copy of what it checks that stays as it is, and an error that is not the design's stops it.** A sweep that cuts each
  of 1576 wires and asks whether a test notices ran for seven minutes while the emulator's source was being edited. Its workers built the
  library again when a source was newer; the builds failed; the sweep took every exception for "the board stopped" and reported all 1576 cuts
  noticed. Now the parent builds once and hands its workers a copy, and a failed build or a missing file is raised, not counted; a test plants
  a build that fails. (BenchPower, 2026-12-24)
- **A simulated board whose time is the PC's fails tests of a moment on a busy PC: let a test put its fault at the moment a command
  arrives.** With a load of 30 to 50 on a 32-thread machine, three full runs of 365 tests each failed one or two tests, never the
  same: a supply that rises in 1 ms, a bit that breaks within 31 us, a dip in a supply just before a command.
  - One looked like a safety fault: a route made right after a dip. It was the firmware's own look of once a second falling between
    the test's fault and its command: the firmware had seen the dip, said so and recovered, and then connected a port it had read
    properly. Shown by putting a second between the two on purpose. Do that before calling a failure a flake, and before calling it
    a bug.
  - The cure there: a side command `at_command X`, which the simulator runs as the next command's line ends, with none of the
    firmware's tasks between (60 runs under the same load, no failure). For a test that only has to meet a moment, try again; what
    it asserts of the board stays strict.
  - Better, and not done: a clock of the simulator's own, which moves only with the firmware's delays.

  (BenchRF, 2026-12-24, `firmware/test/sim_main.c`)
  **To find a test that fails only on a busy machine, starve it on purpose:** twelve copies of each suspect at once, all pinned to one core. One suite
  failed twelve times of twelve. Its scenario ran in simulated time, but one message in it was sent by the computer's own clock. A test in simulated
  time takes every clock from the simulation. (a private radio project, 2026-12-31)
- **Let time pass in the simulator while the PC computes and while a command travels.** RabbitEars' joining of two radio links
  passed 14 cases in a simulator that stood still between commands. With 0.5 ms a command and the PC's own sums counted, it
  failed every time: at 20 ppm the code ran away by 5 words a millisecond. Whatever must happen at a moment belongs in the
  program on the board; the PC sends a rule, not a number that is true now. Run long enough for the clocks to part, too:
  slots lined up once are out of line after 0.2 s. (2026-12-24, simulated; `gateware/sw/rabbit.py`, `SimLink`)
  **But hold the simulated time while the test itself asks a question.** A program's control socket answers in true time. When the simulation ran on
  meanwhile, the answer was right for a moment that had gone. For a test that only looks, let the simulation run while a question waits for its answer
  and stand still otherwise; the time that the real system would lose still has to count. (a private radio project, 2026-12-31; 24 copies on one core,
  none failed)
  **The part that plays a user must not stop the program while it waits.** One waited for its answer inside the simulation, and the program under test
  stood still meanwhile: 5 s of losses that no real user would have caused. But a busy computer can stall in the same way, so the stall became a test
  of its own and a rule in the program. Follow an effect of the bench to its cause before you call it one. (a private radio project, 2026-12-31;
  simulated)
- **Choose constants on a hundred random starts or more, and test the winner on starts it was not chosen on.** With 27 trials a change from 95 to 98 % cannot be seen, and
  the best of twelve variants is partly luck. Two of twelve held up on 480 fresh starts. (EGGdy Currents, 2026-12-24)
  Judge a change of a protocol in the same way: one seed gave 0.82 or 1.0 for the same setting, and 30 seeds showed what the change did. (a private radio project,
  2026-12-30, simulated)
  **Look at whether your seeds change anything.** Six runs "with other chance numbers" gave the same 99.9 %: the number reached the simulated radios
  and not the simulated losses. With both changed the share was 94 to 99.9 %, and the run that was about to be published was the best of twelve.
  Publish the one in the middle, and the range of a hundred runs, not of six (the next rule). (a private radio project, 2026-12-31; simulated)
- **A few random runs show the middle and not the tail: do not print the span of five as the range.** A page said "back in the network in 35 to 44 s
  (5 runs)". 300 runs gave half within 35 s, 95 % within 126 s, and 277 s for the slowest. Another headline, "half within 12 s, all within 75 s" from
  40 runs, became 17.5 s and 244 s with 200, so forty had not even shown the middle. The test's own time limit came from the same five runs, and it
  failed in 6 of 100. When a random test fails after a change, run the old and the new program with 100 seeds each before you touch the program or the
  limit. (a private radio project, 2026-12-31; simulated)
  "Within a second" on another page came from a single run, and twelve gave 0.4 to 1.2 s. Write beside each such figure from how many runs it is. (a
  private radio project, 2026-12-31; simulated)
- **Equal quantiles are a finding, not a result: something in the test is not random.** "Half by 3.5 s, 95 % by 3.5 s, the slowest 3.5 s" was a
  radio's time to join its network, in 200 runs. All 200 had been switched on at the same moment of a beat of 1.28 s, and at the most favourable one.
  Over 32 moments of that beat it took 3.5 to 4.7 s, and 4.1 in the mean. Draw the start at random too, or say on which moment a figure rests. (a
  private radio project, 2026-12-31; simulated)
- **A limit for one random run cannot be both safe and sharp: put a second one on the mean of several.** Single runs of a simulated network delivered
  71 to 100 %, so their limit was 60 %, and a program that loses every third message passed in 4 of 5. The mean of five runs lies between 94 and 100
  %, and a limit of 90 % there finds it at once, for no more computing. (a private radio project, 2026-12-31; simulated)
- **A test draws its random numbers from one seed, prints it, and can be given one.** A test took its keys from the operating system. In one run of
  sixteen a key held a zero byte, the link's framing wrote it differently, and a search missed it. The run that had failed in a gate could not be
  repeated, passed twice afterwards, and read like a fault of the busy machine. Give the daily check a fixed seed, and run a hundred others after a
  change. A drawn key changes more than itself: where the hop pattern hangs on it, every lost packet differs from run to run, and a published figure
  with it (0.93 one day, 0.97 the next). (a private radio project, 2026-12-31; shown in an independent review)
  The first round of all tests after that had one failure. Its printed number repeated it at will, and it was a real fault: a message "all is well",
  under way when an alarm came, ended the alarm. (a private radio project, 2026-12-31; simulated)
  **A fixed seed makes a test repeatable, not right.** One that the daily check always ran with seed 1 failed with 9 of 28 others. In two of its three
  weak places the test was wrong and not the program: it compared with permissions that had ended meanwhile, and it looked after a fixed 4 s for an
  event that came 0.1 s later. (a private radio project, 2026-12-31; simulated, by a third reader)
  The third place, followed to its end by the program's author, was the test's fault as well. Run a handful of seeds each time, and some dozens on the
  day on which the test is written. (a private radio project, 2026-12-31; simulated)
  **A scenario's limits hold for every seed, and a run that ends in another state is not a failure.** Three of twelve seeds failed a new one: a limit
  half a per cent too tight, two radios that had ended in the same mode, a stream that just did not fit. Ask for what you mean, not for what the first
  run did. (a private radio project, 2026-12-31; simulated)
- **When a check fails now and then, work out how often before you blame the load.** One failure in some fifteen runs fits a zero in a random key of
  16 bytes: 1 - (255/256)^16 = 6.1 %. With the key chosen to have a zero the test failed 6 times of 6, without one 0 of 6, and twelve copies at once
  on one core changed nothing. Both experiments together took ten minutes; a longer time limit would have cured nothing. (a private radio project,
  2026-12-31)
  **One failure on a drawn number is a reason for hundreds of draws, not for a second run.** A scene failed once in the checks before a commit, and
  the number it had printed repeated the failure. 240 draws then showed that the rule under test, and not the test, was wrong in 21 of them, one in
  eleven. A second run would most likely have passed, and the fault would have stayed. After the cure the rule was right in all 240 and in 200 new
  draws. One of the 240 still failed for another reason: the test measured too soon after a pause. (a private radio project, 2027-01-01; simulated)
- **To show that a call never waits, take its quickest time, not its slowest.** A call that waits does so every time; a busy computer does not get in
  the way every time. (a private radio project, 2026-12-31; from tests on a loaded machine)
- **Try an asynchronous event at many moments, and count how many of them catch a planted fault.** Forty presses of a stop button, 0.2 ms apart, caught
  a planted race by luck: a change elsewhere moved the timing and it slipped through. 160 presses at a step that is no multiple of the
  loop's period caught 24 of 24 (BenchPower `test_button_at_any_moment`, 2026-12-23).
- **Work out when each counter overflows, make it turn over where everything timed by it comes out even, and start a test just before that moment.** RabbitEars'
  word count had 40 bits, 73 minutes at 250 MHz. The code table ran beside it with 8000 words, and 2^40 is 3776 words more than whole codes: from the first overflow
  on, the program put its copy of the code that far off, and no link could be joined until the FPGA was loaded again. Nothing showed it: every simulation lasted 0.2 s
  and the longest bench run 43 minutes; the first run over a night found it. Now the count turns over at the last whole code below 2^40, the program counts on past
  it, and four of the simulator's links begin 30 to 150 ms before it (the old counter fails the three that were tried with it, one with the bench's own message). A double that holds hours in seconds
  has no picoseconds left either: subtract whole periods as integers first. (RabbitEars, measured, simulated and mended 2026-12-25)
- **Test a scheduler with as many units as it is made for: two hide what ten show.** `for (i...) next = (next + i) % n`, with `next` changed inside the loop,
  skipped entries, so that some radios were never told of their slots. A run with two radios passed, one with ten did not. Copy the starting point of a rotation
  before the loop that turns it. (a private radio project, 2026-12-30, simulated)
- **Never wait for a time that the clock cannot show.** A wait for a tick that was no multiple of the timer's step went round for ever. Round up, in the one
  function that waits. (a private radio project, 2026-12-30, simulated)
- **Let the simulated hardware be waited for by events, not by polling.** A driver that read a chip's BUSY line every 2 us of simulated time made a run of 180 s
  take 5.9 s; with a function "wait until ready" in the hardware layer it took 1.0 s. (a private radio project, 2026-12-30)
- **Keep one scenario that must fail for each thing the scenarios are to catch.** Two of a radio simulator's have a processor that is too slow (2.5 ms a call) and
  a synthesizer that is too slow (1 ms to lock). The check runs both and stops if one of them passes. (a private radio project, 2026-12-30)
- **End a simulated run later than the longest delay in it.** A run that stopped 20 s after the last message counted messages as lost that were still being
  repeated, up to 50 s later. It looked like a fault of the protocol. (a private radio project, 2026-12-30)
  **And run the load that a user has, until it has settled.** A warm unit kept two time slots in every run of ten minutes, which sent one kind of
  traffic and nothing else. With a few messages of its own beside it the second slot went after 11 to 36 minutes. (a private radio project,
  2026-12-31; simulated)
- **Cut an event-driven simulation at every event that can reach the receiver, not only at the receiver's own.** A model cut each packet into
  stretches at its own unit's switch and looked at the middle of each. A neighbour's switch closed the receiver 322 us before the slot's end, and the
  model saw nothing; a reviewer had traced the edge by hand. Cut at every such event, the old timing gave 1072 complaints in one scenario. (a private
  radio project, 2026-12-30, simulated)
- **Draw the rare value on purpose.** A receive filter chosen wrongly for one channel in 250 passed 240 random slots. A run that allows only the
  channels beside the filters' edges meets them 37 times in 600 slots. A planted fault showed the gap. (a private radio project, 2026-12-30;
  simulated)
  Where two users share a port, aim the bench at the change of hands. Changes at random times met a running transfer in none of 700 slots, and the
  planted fault survived; every second change now falls into the middle of one. (a private radio project, 2026-12-30; simulated)
- **When a bench's random numbers change, look at the bench's own limits again.** A clock that stopped for 4 us was reported as an amplifier left on.
  The guard under test rightly ignores stops shorter than 10 us, and the bench had never before drawn one so short during a burst. (a private radio
  project, 2026-12-30; simulated)
- **Count what became of every order, and let the bench add the counts up.** Bursts sent and bursts not sent must together give the bursts that were
  planned. Without the second counter a burst that another board had refused looked sent. Test a counter called "all others" for "all", too: bursts
  dropped before they had a slot were in neither, and a bring-up test that queued impossible packets read 0 in both. The bench now interrupts the
  planner at random clocks and wants the sum to equal the number of orders. (a private radio project, 2026-12-30; simulated)
  A share of messages delivered has to say what it leaves out. "Arrived, of those accepted for sending" stayed at 100 % while a planted fault made a
  full queue refuse a third of all commands. Print the refused ones beside it, and let a test demand that there are none. (a private radio project,
  2026-12-30; simulated)
- **Cap the log of a bench.** With one wrong setting every clock was a violation, and three minutes wrote 1 GB to a shared disk. Let it stop itself
  after a set number of violations. (a private radio project, 2026-12-30)
- **Test the participant that does nothing.** Every simulated unit of a network had something to send, because that makes a test interesting. The one that
  only listened got 13 % of the traffic, for the system learned of it only when it spoke. Put one silent member into every scenario. (a private radio project, 2026-12-30;
  simulated)
  The same member showed a second fault. The time was written to flash just before a radio sent something, so one that only listened did not know even
  the year after a power cut with an empty coin cell. Store what a device knows when it learns it, not when it first uses it. (a private radio
  project, 2026-12-30; simulated)
- **Start one test from the state in which a device leaves the factory.** Every simulated radio came from a workshop that had set its clock, so all
  240 runs of "starts by itself" passed. A radio with a clock that nobody had set could never have started: the only code that sets the clock ran
  after a start. It was found by asking of each sentence of the finished page which line of the program does it; the test that was then written found
  a second fault within a minute. (a private radio project, 2026-12-30; simulated)
- **Before running a simulation's tests side by side, find the file they all write.** Each test process compiled the same design into one
  `build/tb_cosim.vvp`. With four at a time one test hung until its 160 s limit; alone it took 2 s. Compile to a name with the process number and
  `os.replace` it into place. Eight boards' co-simulations then ran together. The likely cause was a half-written file, judged from the cure: the hang was
  not taken apart. (iverilog, pytest; AMOD-and-RFMOD, 2026-12-30)
  **"Free just now" is not "mine".** Tests looked for free network ports, let them go and opened them later; a second copy of the same tests took them
  in between. Hold a thing for as long as you need it, by a guard port or a lock. (a private radio project, 2026-12-30; found when two checks ran side
  by side)
  **Run the whole check once in a folder where nothing was built before.** Two tests that build the same simulated core, begun at the same moment in a
  fresh export, spoiled each other's files; in a used folder it never showed. One lock: the first builds, the second waits. (a private radio project,
  2026-12-31; found on a fresh export)
  **Write all input files first, then start the runs, then count the results.** A loop wrote a scenario's file anew before each start, while earlier
  runs were still reading it: 7 of 20 left no result, and whoever averages what is there does not notice. Compare the seed in each result with the one
  that was asked for. (a private radio project, 2026-12-31; found while counting)
