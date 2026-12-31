# Parts: distributors, evaluation hardware and sellers' terms

## Sellers' terms on use

- **Read the parts store's and the board assembler's terms on end use at the start of a project, not on the day of the
  order.** They differ, and some rule out whole kinds of project (all read on the sellers' own pages, 2026-12-30):
  - LCSC's customer compliance statement, clause 9: the buyer shall not use the products "for any military purposes"
    (a long page; two automated readers gave this wording, so read the clause yourself).
  - Seeed's export compliance statement: the buyer certifies "civil end-uses", and no use in missiles, rocket systems or
    "unmanned air vehicles of any range or payload".
  - Ebyte prints "strictly prohibited for military or life-safety use" on its product pages.
  - DigiKey's conditions make the buyer responsible for export licences and say the parts are not authorized for
    aircraft or life-safety uses: a disclaimer at the buyer's risk, not a ban.
  - Mouser's, Mini-Circuits', JLCPCB's and Waveshare's pages refused an automated reader or were not found: read them
    in a browser.

  What it costs when found late: a design that leans on parts only one store sells, or on that store's assembler, can
  become unbuildable for its real use after months of work. So: say plainly in the plan what the board is for; hold
  that against each seller's terms before the first part is chosen; give every part a source at a general distributor;
  and if the terms exclude the use, do not order there. This is an engineer's reading, not legal advice, and export rules
  are a separate question that wants a qualified person. (a private radio project, 2026-12-30)

## Finding price and stock

- **Look for prices and stock where automated requests are answered.** On 2026-12-30 Mouser, TME, Newark, RobotShop
  and Crowd Supply returned "403 Forbidden" to a command-line request, and Findchips a page with no offers. Octopart's
  search page (`octopart.com/search?q=<part>`) came back complete: distributor, stock number, stock and price by
  quantity. Mini-Circuits' shop pages, LCSC's product data and JLCPCB's parts search also answered, and DigiKey
  refused the command line but answered a page-fetch tool. Mark a figure seen through a collector as second hand, and
  look once more on the seller's page before paying. (a private radio project, 2026-12-30)
- **Search by the full order code before writing "not sold" or "no price found".** Twice in one day a short name found
  nothing and the code with its suffix found the part: a radio chip said to be absent from the assembler's store was
  there as `LR2021IMLTRT` (C49421489, 1,016 pieces), and a power transistor "without price or stock" had a
  distributor's page under `MAPC-A1001-AD000` (factory order, 8 pieces at least, 28 weeks). The first would have led
  to hand-supplied parts. Look a part up again at the store just before the schematic is drawn, even if a note of the
  same week says it is not there. (a private radio project, 2026-12-30)
  - **The stock figure, too, comes from the product's own page for the exact code.** Of 96 parts nine had none although a
    search page showed a price, and one figure noted earlier belonged to another reel's suffix.
  - **Write the code as the maker does.** Murata writes 0.5 pF as `R50`, not `0R5`: a generated code in the wrong form finds
    nothing, or another part. (a private radio project, 2026-12-30)
  - **"No results" can be a block, not an answer.** Before writing "not found", search in the same way for a part that is surely there. (a private
    radio project, 2026-12-30)
  - **A search extract is not the page.** For one jack it said 554 in stock at US$ 7.84; the live page, a minute later, 0 in stock, 25 due in a month,
    US$ 15.06. (a private radio project, 2026-12-30)
  - **Never build a shop's product address from a part number.** A guessed DigiKey address returned another maker's connector, 34,571 in stock, with
    no error; only the part number on the page showed it. Take the address from a search or from a page that links it. (a private radio project,
    2026-12-30)
- **For a dear or unobtainable RF part, search the specification, not the part number.** "50 V, 30 to 1200 MHz, input
  matched, 5 x 6 mm" found two makers' counterparts of a transistor with a 28-week lead time, one with 731 in stock at
  a third of the price. Then read each data sheet before calling one a drop-in for another: of two with the same
  outline, one feeds the gate on pin 1. (a private radio project, 2026-12-30)
- **A data sheet on a distributor's server can be older than the maker's.** One was Rev. A, marked pre-production,
  while the maker listed a Rev. B four months younger that would not download. Write the revision beside every number
  taken, and list the newer one as a file to fetch by hand. (a private radio project, 2026-12-30)
  An old copy can also carry a limit that the maker has since removed: 43 dBm below 400 MHz, for one switch. (a private radio project, 2026-12-30)
- **Settle where parts may be bought before choosing them.** On one board the rule came after the choice: about 25 of 158
  part numbers had to change, one of them to a switch with the opposite control sense. (a private radio project,
  2026-12-30)
- **Check stock before choosing values, plain resistors too, and let the build stop on a part that is not in the stock list.** On one day 1 k, 2.2 k,
  15 k, 47 k and 100 k of one family (1 %, 0603), its 1 uF capacitors and all of one maker's 100 V hot-swap controllers stood at 0 at a large
  distributor. (a private radio project, 2026-12-30; from product pages)
- **When a logic part is sold out in every package, ask whether its special feature is needed.** A Schmitt inverter was
  gone; six plain inverters did the same work on that board. (a private radio project, 2026-12-30)
- **Take a capacitor's can size from the maker's table for that value and voltage.** 100 uF at 100 V came in a can of
  16 mm, not of 12.5 as assumed: the land would have been wrong. (a private radio project, 2026-12-30)
- **For a scarce part, look for what stands on the same land before the layout is closed, and write down what the board still does without it.**
  Compare the figure that chose the part: for a low-pass filter that is the attenuation at twice the band's lower edge, where the next filter of the
  family gave 9 dB and 22 were needed. (a private radio project, 2026-12-30; from the data sheets)

## Evaluation boards, modules and bench accessories

- **A maker's test board has its own name: find it on the part's page.** The board for Mini-Circuits PHA-202+ is
  TB-962+, not TB-PHA-202+; for the LFCN filters it is TB-270; for Skyworks SKY13416-485LF it is
  SKY13416-485LF-EVB. Guessed names found nothing and would have been written down as "not sold". (shop pages,
  2026-12-30)
- **Before planning chip filters on test boards, look for the same filter in a connector case.** A Mini-Circuits LFCN
  chip costs US$ 5.40 and the mounted test board of the similar LFCG-1400+ US$ 155.74; the VLF series with SMA
  connectors costs US$ 33.81. It is a different product with the same cutoff names, so the final board is still
  measured with the chips. (maker's shop, 2026-12-30)
- **Do not take a module's title for its frequency range: find the row "frequency" in its own table.** A module sold
  as "150-960 MHz full band" states 850 to 930 MHz in its specification: the chip tunes the wide range, the matching
  network on the module does not. Other makers sell one module per band for the same chip. An evaluation kit for one
  band still answers what is made inside the chip (lock time, the loss just after a step, as a difference) and cannot
  answer what the board makes (sensitivity, output power, harmonics out of band). (product pages, 2026-12-30)
- **Read connector genders in the drawing, not in the title line, and check the connector family at all.** A fixed
  attenuator headed "SMA Female" has one male and one female end in its drawing, so pads chain without adapters. A 2 W
  termination that a search lists among SMA parts has an N connector. Open the drawing of every accessory before the
  list is final. (maker's data sheets, 2026-12-30)
