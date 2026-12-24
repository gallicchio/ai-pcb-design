# Inbox

Lessons caught in the middle of work, waiting to be filed under their topic. One bullet each:
the rule in bold, the reason, the board and the date, and the topic you think it belongs to.

This page is capped at 25 entries (`scripts/check.py`). File entries at the next pause, by the
rules in [MAINTAINING.md](MAINTAINING.md), and never start a new board with entries here.

<!-- entries below; newest last -->

- **Before asking the owner or searching the web, look at what he already has: his purchase
  records, and his other boards' research notes.** On a timing node's first day both were missed
  at first.
  - The purchase records answered four questions before they were asked: two FPGA evaluation
    boards that the protocol's official core supports (a peer for interoperability tests, already
    on the shelf), a GPS clock with the time-code output the board must read, a spare oven
    oscillator, and that no 1 Gb/s optical modules were owned. Search the file names, open only
    the records a question needs, and keep prices paid and who paid out of anything committed.
    The owner's planning notes say where the records are.
  - A sibling board's `docs/research/` already held the transceiver study the new board needed
    (the family, the rails, stock, the latency facts, and two more owned boards with SFP cages).
    The first response called the transceiver unproven, and the owner had to point there (Jason,
    2026-12-23: "There is a lot of work on SERDES that you've already looked into"). Before the
    first web search, `ls` every sibling board's `docs/research/` and grep the boards for the
    block's name.

  (ECP5-white-rabbit, 2026-12-23.) Topic: working, under "Log, questions and decisions".

- **When two boards that depend on each other are started in parallel sessions, read the
  sibling's log before writing your own questions, and again at the start of each session.** A
  radio module for an SFP cage and the timing node it plugs into were started the same evening
  by two agents. The node's repository was empty when the module's session first listed it, and
  held a full first response fifteen minutes later. That response changed the module's
  recommendation twice:
  - it had already found, from the owner's purchase records, that he owns no switch from any
    maker but does own two kinds of FPGA board with SFP cages (transceivers to 3.75 and
    16 Gb/s). That turned "a module for anyone's switch" into a question, with "a module for
    the hosts on the shelf" as the pick;
  - it planned an FPGA whose two transceiver lanes are one dual, which the module's plan needs
    to know before the node fixes its part.

  Each board's repository is read-only to the other board's agent. So what one board needs of
  the other goes in a page in its *own* repository, and the owner passes it on.

  (wireless-white-rabbit, 2026-12-23; from planning, before any design.) Topic: agent-ops,
  under "Several agents at once".

- **Before proposing a bought board as a test bed, check that it has the connector the test
  needs.** A first plan offered two FPGA evaluation boards for proving a fibre link before the
  PCB. The owner asked (2026-12-23): "Do these have the SFP cages to really test this?" Neither
  did: both bring the transceiver to SMA jacks, so each would have needed an adapter as well, and
  the owner chose to go straight to his own board. Read the board's feature list for the exact
  connector, and give the whole price (board, adapter, cables) beside the price of a small run
  of the real PCB. (ECP5-white-rabbit, 2026-12-23.) Topic: planning, under "Budgets, estimates
  and prices".

- **Before using an open library's transceiver settings at a line rate its authors did not run, compare them with designs
  whose settings came from the vendor's own tool.** For the ECP5 at 1.25 Gb/s, liteiclink's solver divides the line rate by
  the PLL's oscillator divider; two SGMII designs multiply the reference to 1.25 GHz with that divider at 2, which its rule would
  call half the rate. `gh search code` on one parameter's name (`D_TX_VCO_CK_DIV`) found the designs in a minute. (ECP5-white-rabbit,
  2026-12-23; read in settings, not measured.) Topic: fpga, under "Transceivers".
