# Other software

Quirks of tools that are neither KiCad nor a simulator: fetching from the web, PDF and image tools, FreeCAD, Wine.

## Fetching from the web

- **Datasheet fetching** (2026-10-09): ADI's direct PDF links want a browser `User-Agent` (a bare
  `curl` times out); Skyworks' `/-/media/` links need the exact revision in the file name (the
  product page returns HTML for a guessed name); JLCPCB's file endpoint (`tools/jlc_datasheet.py
  <code>`) serves the LCSC copy of oscillator and connector sheets. Digi-Key returns 403 to
  scripts and the aggregators (findchips, octopart) omit it or 403 too: ask Jason to read
  Digi-Key/Mouser stock in a browser; quote the aggregator snapshot as such.
- **Test a changed User-Agent against every host the tool talks to, before release day.** On DroneChirp RC3 a
  generic "kicad-release-tooling/1.0 (Python-urllib)" was tried on jlcpcb.com only. easyeda.com answers the
  "Python-urllib" token with 403, so the release build stopped at its first land-pattern fetch. The plain
  "kicad-release-tooling/1.0" gets 200. Keep the string plain: no library token, no browser's identity, no project
  or person.
- **TDK's site refuses scripted downloads** (Akamai "Access Denied", same day), and the bead's sheet on LCSC and
  JLCPCB is a placeholder. Ask Jason to fetch TDK's curves (Z, R, X vs frequency; the .s2p) into datasheets/. (CostasLink-FMC rev B, 2026-12-09)

## PDF and image tools

- **Read a chart's curves from the PDF's vector paths**, not by eye: `pdftocairo -svg -f N -l N`
  and parse the `<path d=...>` points with their `transform`; the grid lines give the axes.
  Eyeballing a rendered chart put the same curve's ends 5 % apart on two tries. (PID motor board, 2026-10-24/26)
  Cross the raw line pieces with rays; do not stitch loops together first. Read so, a load-pull chart's markers came back within 0.07 ohm. (a private
  radio project, 2026-12-30)
  A paper's measured curve is often line data too: an S11 of 173 points came out of a 2013 paper in ten minutes, exact to the line's width, calibrated
  by two axis ticks. (a private radio project, 2026-12-30)
- **Inkscape 1.x** hangs with `DISPLAY`/`WAYLAND_DISPLAY` and a session bus. Run it with
  those unset and `DBUS_SESSION_BUS_ADDRESS=/dev/null`.
- **Ghostscript's PDFs differ every run** (a document ID, dates, an XMP packet). Pass `-dOmitID -dOmitInfoDate -dOmitXMP` (Ghostscript 9.55 and later), or `fit_pdf.py`'s output churns in git. motor-pid's copy of it does. (motor-pid rev A, 2026-10-29)
- **On Ubuntu, Ghostscript may write its temporary files only in `/tmp`, `/var/tmp` and `~/tmp`.** Its AppArmor profile says so
  (`/etc/apparmor.d/abstractions/user-tmp`). With `TMPDIR` in the project's `build/`, as a full `/tmp` had made necessary, every PDF step
  failed. Give that one step a private folder in `/var/tmp` and remove it afterwards. (Ghostscript 10.06, Ubuntu 26.04; AMOD-and-RFMOD, 2026-12-30)
- **A PNG palette of 256 colours counts by area, so thin coloured lines turn grey.** Red and purple cables became grey and brown, and copper vanished.
  Full colour with each channel rounded to steps of 3 to 6 (of 255) gives the same file size and keeps them. Switch Blender's dither off first
  (`render.dither_intensity = 0`). (Pillow, Blender 5.0.1; a private radio project, 2026-12-30)
- **When a matplotlib figure has a title over all its plots, take the title out of the automatic layout or do not also reserve room for it.**
  `tight_layout(rect=...)` with a `suptitle` reserves the room twice: 1.0 inch of empty band on a 7.4 inch figure.
  `suptitle(...).set_in_layout(False)` cures it. Polar plots then need about 0.3 inch more, because their own titles stand higher than the layout
  thinks. (a private radio project, 2026-12-30; seen in the pictures)

## FreeCAD

- **`freecadcmd` returns 0 when the script it ran has crashed**: it prints `Exception while processing file: ... [...]` and ends as if all were well.
  A build that starts it must take that line for a failure as well as the exit status; and a proof by planted faults must not count a crash as a fault
  found. On DroneSAR's pod (2026-12-29) a name used before it was defined stopped all four runs of the clash check in their first second, and the build
  ended with 0; only the missing "no overlap" lines showed it. *(How checked: the same crash after the change gives 1, and 17 planted faults are still found.)*
- **FreeCAD 1.1's `transformGeometry` fails on NorComp's STEP** (`Geom_RectangularTrimmedSurface::U1==U2`): use
  `transformShape` for a rigid move. (GPiBridge rev B, 2026-11-21)

## Wine and serial ports

- **Wine maps every host serial device to a COM port by itself.** Registry entries stop it up to COM255 only (COM256
  still goes to `/dev/ttyS0`). Run Windows programs in a sandbox (bubblewrap over `/dev/tty*`) and refuse to start
  if any COM port reaches a real device, before letting a port-scanning program near bench hardware. (GPiBridge rev B, 2026-11-21)
  - **To reach real hardware under Wine, keep the sandbox and relay instead.** A tap outside the sandbox opens the
    one adapter by its `/dev/serial/by-id/` name, which carries its serial number, and offers Wine a
    pseudo-terminal. Wine never sees a device, and the other boards on the bench stay out of reach.
  - **Wine makes its COM links when its mount manager starts**, from the Ports key as it is then. A key written
    after the first program has run takes effect only at the next server start. Write the key, then restart the
    server with stale links removed.
  - **Windows's embeddable Python has a `._pth` file, which leaves the script's own folder off `sys.path`**, so a
    script's `import` of its neighbour fails where an installed Python would find it. Run such scripts through a
    small runner.
