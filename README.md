# Project INTERLOPER

A systematic search of pre-Rubin sky survey archives for interstellar objects
that were recorded but never recognized.

I'm Marshall Fanaeian, a high school student in Wisconsin. This repository is my
research project for the 2027 science fair season: the Capital Science &
Engineering Fair and the Badger State Science & Engineering Fair, aiming for
Regeneron ISEF in Los Angeles in May 2027.

*Last updated 29 November 2026.*

## The idea

Only three interstellar objects have ever been confirmed: 1I/'Oumuamua (2017),
2I/Borisov (2019), and 3I/ATLAS (2025). All three turned out to have "precovery"
detections sitting in archives before anyone noticed them. 3I/ATLAS shows up in
TESS images almost two months before its discovery.

Every one of those precoveries was found after the orbit was already known. I
haven't found a published blind search of the Minor Planet Center's Isolated
Tracklet File for objects on unbound orbits, one that starts without knowing
what it is looking for.

The plan in short:

1. **Clean the archive.** The Isolated Tracklet File is the pile of observations
   that were never matched to any known object.
2. **Build fake interstellar objects whose orbits I know exactly,** turn them
   into realistic telescope observations, and test whether my tools recover the
   right orbit.
3. **Search a slice of the archive** by linking tracklets across nights and
   keeping only paths that fit an unbound orbit. The pass/fail rules are written
   and committed before the search runs.
4. **Hide the fake objects inside the real archive and run the same search,** to
   measure how many it finds and how often it fools itself. Even finding nothing
   then becomes a real upper limit on how many interstellar objects pass through
   the solar system.

A discovery is the upside case, not the requirement for success.

## What I've measured so far

### The archive

**It is smaller than the papers say, and it is shrinking.** Work from 2017 to
2021 describes the Isolated Tracklet File as holding 14 to 17 million
observations. I measured 9,354,883 lines on 16 July 2026 and 9,173,323 lines on
7 September, a drop of 1.94% in seven and a half weeks. Other groups are
actively linking tracklets out of it, so the material I am searching is a
shrinking resource.

**The list of contributing surveys has changed.** Older papers describe
Pan-STARRS and Mt. Lemmon as the two dominant sources. In the July file, DECam
at Cerro Tololo (W84, 1,197,169 observations) had overtaken Mt. Lemmon (G96,
1,085,281) for second place. Pan-STARRS 1 and 2 together supply about 40%.

**I found a formatting defect in about 1% of the file.** One observatory (code
309) wrote 110,324 of its observation times with too many decimal places. The
extra digits spill into the columns where the right ascension's hours belong and
overwrite them. Most of these lines have impossible hours (24 or more), which is
how I traced them, but about 17,000 have hours that look normal and are still
wrong. My parser now removes all of them. I also found that it had been
throwing away 26,710 good observations because of a code it misread. After both
fixes, the clean archive has 9,025,609 observations, matching my prediction to
the exact row.

The file holds about 2.6 million distinct object designations, averaging 3.58
observations each with a median of 3, and spans observations from 1858 to 2026.
Structurally it is a pile of fragments. Orbits are only possible by linking them
across nights, which is what this project is built to do.

**How fast the fragments move (preliminary).** Before the fix, I measured a
median sky speed of 0.215 degrees per day for 2,531,691 tracklets, with a tail
of "tracklets" moving faster than any natural object could. Many of those likely
came from the formatting defect. I am recomputing these numbers on the clean
data.

### The three known interstellar objects

**My orbits match JPL's closely.** Fitting gravity-only orbits to the raw
observations, my eccentricities and perihelion distances land within 0.03% of
JPL's. JPL's solutions also include the push from outgassing, and mine don't
yet, which is the likely reason they still differ by more than JPL's tiny
uncertainties.

**How many observations it takes.** For each object, I fit an orbit to only its
first few observations, then a few more, all the way up to the full set. The
eccentricity settles within 10% of JPL's value after 3 observations for 1I
(4 days of data), 5 for 2I (44 days), and 4 for 3I (13 days). Settling is not
the same as being sure. A few very short fits are confidently wrong: 2I's first
three or four observations put its eccentricity 72 to 89% too low, with small
error bars. With real objects, JPL's answer is the only check I have. That is
why I built synthetic ones.

**A trap in the data.** Some observations appear in the Minor Planet Center's
records twice: the original measurement and a later one redone against the
Gaia star catalog. If two observations from the same telescope are less than
3 seconds apart and don't match exactly, Find_Orb ignores both. For
'Oumuamua, that removed every early Pan-STARRS observation, including the
discovery images. My code now keeps only the Gaia version.

### Synthetic interstellar objects

**Fake objects with known orbits.** I generated synthetic interstellar objects
from a published population model (Marčeta 2023), so I know each one's true
orbit exactly.

**A tested propagator.** I move objects through the solar system with REBOUND
and ASSIST, which include the planets and relativity. Tested on the asteroid
Eros, it matched JPL's position to within 19 centimeters after 60 days and about
120 million kilometers of travel.

**A tested fake telescope.** My code computes where an object appears in the sky
from Earth. Tested on Eros, it matched JPL's sky positions to within 0.02
arcseconds over two months.

**The full cycle works.** I turned 10 synthetic interstellar objects into 80
Pan-STARRS-like observations each, with realistic measurement error, and wrote
them in the Minor Planet Center's 80-column format. My own parser reads them
back to within 0.01 arcseconds. Find_Orb then recovered the true eccentricity of
all 10 to within 0.1%, for eccentricities from 1.04 to 12.8.

**Find_Orb is built to reject hyperbolic orbits unless you tell it otherwise.**
My first fits all came back wrong, with eccentricities below 1. Find_Orb
strongly penalizes hyperbolic starting orbits unless the object is flagged as
interstellar, which happens automatically only for names like 1I, 2I and 3I.
With interstellar mode switched on, every fit succeeded. Any archive search that
used the default settings would be biased against the very objects it is
looking for.

## Status

Done:

- [x] Repository, environment, lab notebook, and tests set up
- [x] Reproduced all three orbits independently from the raw observations
- [x] Derived v-infinity by hand from vis-viva for all three
- [x] Found 3I/ATLAS's TESS precovery detections in my own dataset, plus
      observations taken from four spacecraft including one during its Mars
      close approach (found through a parsing bug, story in the lab notebook)
- [x] Full census of the Isolated Tracklet File
- [x] Converted the entire archive from text into numbers
- [x] Found and fixed a formatting defect affecting 1.2% of the archive, and
      re-parsed it cleanly (9,025,609 observations, with magnitudes)
- [x] Orbit accuracy versus number of observations for all three known
      interstellar objects
- [x] Found and fixed duplicate observations that Find_Orb was throwing out
- [x] Synthetic interstellar objects, a propagator tested against JPL, and a
      fake telescope tested against JPL
- [x] Full cycle on 10 synthetic objects: fake observations, my parser, and
      Find_Orb, with eccentricity recovered to within 0.1%

Next:

- [ ] Sizes and brightness for the synthetic objects, so they are only "seen"
      when a real telescope could have seen them
- [ ] Accuracy versus number of observations for 1,000 synthetic objects, the
      basis of a short paper in progress with a professional astronomer
- [ ] Recompute archive tracklet speeds on the clean data
- [ ] Pass/fail rules for the search, written and committed before it runs
- [ ] Hyperbolic search on a one-month slice of the archive, with synthetic
      objects hidden inside it to measure recovery and false alarms
- [ ] Upper limit on the number of interstellar objects the archive missed
- [ ] Optional: machine learning check on candidate linkages
- [ ] Refit the three known objects with outgassing, so the comparison with JPL
      is like for like

## What's where

`notebooks/`: analysis notebooks, numbered in order
- 01–03: the three known objects
- 04: first look at the archive and the census
- 05: archive tracklet speeds
- 06: orbit accuracy against JPL
- 07: accuracy versus number of observations
- 08: synthetic interstellar objects
- 09: propagator check against JPL
- 10: fake telescope, fake observations, and Find_Orb on synthetic objects

`src/ingest/itf.py`: my parser for the 80-column format, with tests in `tests/`

`docs/notebook/`: my lab notebook, dated entries written as I work, plus
`attachments/` for hand calculations, screenshots, and reference images

`docs/literature/`: one note file per paper, in my own words

`docs/ISO_comparison.md`: my early orbit comparison for the three known objects
(July numbers; the current comparison is in `results/`)

`results/`: saved orbit fit outputs, full residual listings, and the table
behind every figure, so each number traces back to a file

`figures/`: generated plots, versioned rather than overwritten

`data/`: not tracked in git (the archive alone is about 720 MB). Download and
rebuild steps will be in `SETUP.md`.

## Tools

Python (astropy, pandas, matplotlib, numpy), REBOUND and ASSIST for moving
objects through the solar system, Marčeta's synthetic population code, Find_Orb
for orbit fitting, pytest for tests, and git for provenance.

I use AI (Claude) throughout this project. In June 2026 I asked Claude for open
problems at the edge of physics and astronomy, and from that list I chose this
one. Then I learned the field myself, including reading its main review papers,
and shaped the project from there. The research decisions are mine. Claude helps
write first versions of code, which I type in myself, comment in my own words,
and can explain line by line. I run and check everything, and I track down bugs
with Claude's help. Claude also helped draft this README; every number in it
comes from my own measurements, logged in the lab notebook.

## License

None yet, and that is deliberate. All rights reserved while the project is in
progress. I expect to release it under MIT when the research freezes ahead of
competition season.