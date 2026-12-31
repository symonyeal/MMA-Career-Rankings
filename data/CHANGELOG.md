# Snapshot Changelog

## 2026-12-31 - The model owns the name-key, organisation and PED rules

The Python staging asks the Rust rules (`mma rules`, `src/rules.rs`) for name keys,
canonical organisations and PED flags instead of keeping its own copies, so
`loaders/fightmatrix_organizations.py`, the Python name-key code and PED rule, and
the cross-language `tests/test_rule_parity.py` are gone. On every name, organisation
label and date, and PED row in `data/snapshots/2026-12-21`, the answers equal the
retired Python ones (59,184 names, 50,511 labels, 92,337 rows; compared both ways).
No snapshot or published output changes.

## 2026-11-08 - Superseded snapshot folders removed from the tree

`data/snapshots/2026-08-13` and `data/snapshots/2026-10-14` are no longer tracked. Their file
names, sizes and SHA-256 hashes are kept in `data/snapshots/superseded_manifest.json`; the
files remain in git history. The published release is `data/snapshots/2026-10-24`.

## 2026-10-20 - Prime needs four contender wins, not five

Board rebuild only; no score or rating changed. See "Prime needs four contender
wins" in `docs/DECISIONS.md`.

- Prime qualifiers: 65 to 102 men, 4 to 6 women.
- Men's top 50: Khabib Nurmagomedov (23rd), Ilia Topuria (30th), Movsar Evloev
  (33rd), Khamzat Chimaev (38th) and Ciryl Gane (46th) enter; Gegard Mousasi,
  Aljamain Sterling, Ryan Bader, Tito Ortiz and Alexander Volkov leave. Anderson
  Silva moves above Islam Makhachev to third.
- Women: Joanna Jedrzejczyk enters at 4th and Carla Esparza at 6th.
- The All-time table's Prime rank column follows the new board.

## 2026-10-20 - Site: MMA title, the math section, and the rankings always draw

The site is titled MMA Career Rankings and carries the README's plain-terms math
section after the score breakdown. The rankings table now draws on load instead
of waiting to scroll into view; on a phone the page header is taller than the
screen, which left the table empty and failed the two phone browser checks.

## 2026-10-20 - Contender wins priced at the third power

A win over a contender is now worth `q³` instead of `q⁴`; title wins stay at
`q⁴`. Re-scored with `--career-only` against the saved 2026-10-14 fit: the ratings
history is identical, and the only changed columns in `ratings_current.parquet`
are the All-time and Current score columns (title columns move by rounding only).
The reasons and the full comparison are in "Contender wins are priced at the
third power" in `docs/DECISIONS.md`.

- All-time men: the top 10 now reads Jones, St-Pierre, Makhachev, Silva, Aldo,
  Cormier, Johnson, Volkanovski, Miocic, Cruz. Johny Hendricks enters the top 100
  and Michael Bisping leaves. 77 of the 99 who stay move; the largest moves are
  Mark Coleman 42nd to 57th and Patricio Freire 55th to 45th.
- All-time women: the same top 25; six move one place, and Carla Esparza
  replaces Holly Holm at 10th.
- Prime: unchanged for men and women.
- Current men: the same top 30; 16 move, the largest Manel Kape 23rd to 19th and
  Movsar Evloev 17th to 21st. Current women: unchanged in the top 10.
- README: the "points total" paragraph is re-measured: Jones 1,814 against
  St-Pierre 1,569 (title 618 against 486, résumé 811 against 780, skill 385
  against 304). The worked contender-win values are now 0.13, 0.26 and 0.61.

## 2026-10-14 - Release 2026-10-14, and a new Current board

The published release moves from `2026-08-13` to `2026-10-14`, data through
2026-10-10: 81,616 rated fights and 34,147 rated fighters. The UFC side is
complete through UFC Fight Night: Allen vs. Duncan. Nine events since the
previous release are added, including UFC 331, where Joshua Van beat Alexandre
Pantoja. The Sherdog side was not re-crawled, so other promotions' bouts still
end on 2026-08-30. 1,826 of 1,837 eligible fighters have whole-career rows
(99.4%). The accuracy check (`prequential_*`) was not re-run on the new
snapshot. `2026-08-13` stays committed as the previous release.

- All-time: the top 10 is unchanged. Carlos Ulberg and Yoel Romero enter the
  top 100, and Michael Chandler and Umar Nurmagomedov leave. 60 of the 98 who
  stay move; the largest move is Van's, 22 places.
- Prime: Mateusz Gamrot enters the top 50 and Anthony Hernandez leaves. 25 move;
  the largest move is Brendan Allen's, 12 places. Qualifiers: 78 men and 2 women.
- README: the "points total" paragraph is re-measured on the new release. Jones
  3,714 against St-Pierre 2,104; Prime 2,205 against 2,073, a 132-point edge,
  about 68%. The Prime figures quoted before (2,208, 2,073, 135, 69%) were
  already not those of the 2026-08-13 release, which measures 2,205.0 against
  2,072.8.

**Current is rebuilt on the owner's decisions** (see "Current board: the owner's
decisions of 2026-10-14" in `docs/DECISIONS.md`):

- A UFC bout of any outcome within 18 months is required. Francis Ngannou and
  Corey Anderson are no longer ranked.
- Titles count as on All-time: Current = 1,000 × (30% title + 17.5% skill +
  52.5% résumé), with title and résumé summing only wins in the window.
- Skill is capped at the best opponent ever beaten, rated going in.

Measured on the same data against the previous rule: 21 of the top 30 stay.
Justin Gaethje goes 11th to 1st, Van 14th to 3rd and Movsar Evloev 2nd to 17th.
Arman Tsarukyan goes 6th to 48th: neither of his wins in the window clears the
contender rule. 89 men and 10 women are ranked. The table now shows the score,
title and contender wins in the window, UFC bouts and the last UFC bout.

## 2026-10-14 - Current counts any recorded fight for recency

The README promises that any recorded MMA fight within 18 months keeps a
fighter eligible for Current. The clock read only the last rated bout, so a no
contest, an overturned result or a bout with no recorded winner did not count.
It now reads every bout the rating run could see; `last_event_date` is still the
last rated bout, and the new `last_recorded_event_date` is the one the rule reads.
No rating, score or other board changed: re-scored with `--career-only`, every
column of `ratings_current.parquet` is identical except `months_inactive`
(104 fighters) and the new date.

- Tom Aspinall enters Current at 30th (1,909). His last rated bout was
  2024-07-27; his title fight with Ciryl Gane on 2025-10-25 was a no contest,
  10.15 months before the snapshot date, not 25.10. Sergei Pavlovich moves to
  31st and everyone below shifts one place. Ranked men: 326 to 327. The women's
  board is unchanged.
- Six other fighters have a recorded bout inside 18 months and a rated one
  outside it; each still fails the 13-appearance or 8-UFC-bout rule.
- The Current table's "Last bout" is now the date the rule read (2025-10-25 for
  Aspinall), falling back to the last rated bout.
- `refresh.py --snapshot-date <new date>` crashed staging Fight Matrix profiles:
  the stage read `ratings_current.parquet` from the new folder before the
  ratings existed, for a diagnostic bout weight the production fit discards. A
  new snapshot now stages that weight as 1.0. This had broken every refresh into
  a new date since profile staging became the default.
- A refresh's changelog entry compared the new ratings with the folder whose
  name sorted last before the new date, which was the research run
  `2026-08-13-fightmatrix-public`, not the `2026-08-13` release; the movers it
  listed (Brendan Loughnane +923.7) were differences between two scopes. Only
  folders named by a date alone now count as the previous release.

## 2026-10-14 - Prime prices opponents going into the fight

The Prime gate read each beaten opponent's rating on the night of the fight,
which already counts that loss, while the résumé reads it before the fight. A
decisive win could therefore push its own opponent under the 1,750 line. Both
now read the rating going in. All-time and Current are unchanged.

- Prime qualifiers: 65 to 77 men and 1 to 2 women; none lost qualification.
- Khabib Nurmagomedov (4 to 5 elite wins) ranks 9th and Cain Velasquez (3 to 5)
  37th. Henry Cejudo stays at 4, because his Dominick Cruz win is marked down
  for Cruz's layoff, and Matt Hughes stays at 3.
- In the men's top 50, five enter (Nurmagomedov, Movsar Evloev, Sean Brady,
  Velasquez, Anthony Hernandez) and five leave (Beneil Dariush, Alexandre
  Pantoja, Dan Henderson, Mauricio Rua, Donald Cerrone). The top six are
  unchanged; the median move is 3 places and the largest 10.

## 2026-10-14 - Published boards restored, and the release versioned whole

The 2026-10-13 refit is withdrawn. `README.md` and `RANKINGS.md` are back to
the boards published before it, line for line. See "The WHR solver" in
`docs/DECISIONS.md`.

- The exact WHR solver is kept as the setting `WHR_CENTER_EACH_PASS = False`.
  The default stays re-centred until a held-out test on the published inputs
  resolves in the exact solver's favour.
- Refitted on the original inputs (6,012 birth dates, 6,562 odds rows), the
  exact solver reproduces the 2026-10-13 boards except two adjacent swaps in the
  men's top 100. The board movement came from the solver; the inputs the second
  machine could not rebuild moved two pairs. Evidence in
  `docs/validation/solver-refit-2026-10-14/`.
- `data/snapshots/2026-08-13/` is now versioned whole: inputs, fitted ratings
  and boards. Any checkout can rebuild, re-score or refit the release, and
  `tests/test_release_committed.py` fails on a fresh clone if a file goes missing.
- Staging no longer needs the local Sherdog page store: profile birth dates and
  the merged-career list are versioned beside it.
- `python refresh.py` with no flags now stages the external sources the
  published release reads, including the Fight Matrix profiles that alone carry
  53 of its birth dates. `--no-include-external` opts out.

## 2026-10-13 - Boards refitted with the repaired WHR solver

The 2026-08-13 snapshot was refitted after the WHR repair of 2026-10-09; the
corpus itself is unchanged. See the WHR entry in `docs/DECISIONS.md` for the
reproduction checks and the board movement.

- Inputs rebuilt on a new machine: Greco CSVs at `9ffbd78`, 5,601 Sherdog
  fighter pages, 302 Fight Matrix profiles. 81,512 rated bouts, 34,126 rated
  fighters and 1,827 of 1,827 covered careers, all as before;
  `combined_fights.parquet` is byte-identical.
- Birth dates 5,969 against 6,012. The old solver on these inputs reproduces
  every published rank, so the difference moves no board.
- Both public boards, the README tables and the top-100 audit were regenerated.

## 2026-09-08 - Whole-career coverage completed

The eleven pages exposed by the cross-source identity repair were fetched and
incorporated. All 1,827 eligible careers now pass the whole-career gate, with no
unresolved source-ID conflict.

- The crawl parsed 252 career rows and added 153 fights after event-card
  precedence, moving the preserved Sherdog table from 81,875 to 82,028 rows.
- The crawl driver's report now applies the same source-ID identity alignment as
  majors staging. Before that fix, its raw-name roster incorrectly reported
  1,814 of 1,825 covered while the staged gate correctly read 1,816 of 1,827.
  A regression test pins the two paths together.
- The published scope was restaged and refitted: available records moved from
  82,765 to 82,912, rated fights from 81,365 to 81,512 and rated fighters from
  34,061 to 34,126. Both public boards were regenerated from that fit.
- All eleven UFC flyweight bouts now belong to
  `Bruno Silva (sherdog:118601)`; the other `Bruno Silva` retains his eleven UFC
  middleweight bouts.
- The exposure comparison was rerun on the final corpus. `k = 5` exactly
  reproduces the shipped ledger, keeps three non-UFC fighters in the top 100 and
  reads 0.6479 against elite wins versus 0.6337 under the tier-4 rule. `k = 10`
  remains outside the guard at four.

## 2026-09-08 - Cross-source seam repaired: identity, promotion labels, UFC 1

Every defect in this entry sat at the join between the two fight corpora, not in
the scoring rules. The rated scope moved from 81,479 bouts to 81,365 and from
34,108 rated fighters to 34,061; both boards were refitted and republished.

**Identity is resolved on Sherdog's fighter id, not on the display name.** The
join was previously name-only, which merged people, split people and rated some
bouts twice.

- `data/external/crossorg/identity_overrides.csv` is now the single
  project-owned register, and it carries a source id per row. The two
  FightMatrix registers it replaces are archived under
  `_archive/20260908-cross-source-identity-register/`.
- `normalize_name_key` strips a terminal `(sherdog:NNNNN)` suffix, so a
  disambiguated namesake still dedupes against the same person's other rows.
- Canonical UFC rows inherit a resolved spelling only where a date and an
  opponent identify exactly one bout on each side; same-day tournament repeats
  abstain, which is what keeps a card like UFC 13 from merging two fighters.
- One `Bruno Silva` holding eleven flyweight and eleven middleweight UFC bouts
  is now two fighters. `Joseph Duffy`/`Joe Duffy`, `Patricio Freire`/`Patricio
  Pitbull`, `Tsuyoshi Kosaka`/`Tsuyoshi Kohsaka` and `Alex Da Silva`/`Alex da
  Silva Coelho` are each one fighter.
- Duplicate bout-identity keys in the rated scope: 0. One repeated coarse
  fingerprint is the evidenced same-event Sakuraba/Silveira rematch, not a
  duplicate row.

Most of the 47 pairs that a name-similarity probe proposed were not aliases at
all — a tournament card puts one fighter in two bouts on one day, which the
probe read as two spellings of one name. They were resolved from shared-bout
evidence instead, and only genuinely verified cases were written to the register.

**The promotion rule table now speaks the crawl's vocabulary.** The rules were
written against FightMatrix labels while 90% of the corpus arrives with
Sherdog's, so 10,989 rated bouts carried a promotion name that read as no name
at all. That count is now 0.

- `Ultimate Fighting Championship (UFC)` matched no rule and normalized to
  Unknown at tier 4. That covered all eleven bouts of UFC 330, five of UFC 1 and
  the Road to UFC series.
- LFA, ACA, KSW, CFFC, CES MMA, KOTC, Titan FC and WSOF are named and tiered
  rather than pooled, so no labelled bout falls to the regional family bucket.
- A championship lineage is keyed to one promotion identity. Unidentified
  promotions no longer share a single belt per division.

**UFC 1 is in the corpus.** The upstream results table starts at UFC 2, so the
eight-bout card is committed as `data/external/ufc/ufc1_fights.csv` and joined
in the pre-unified scope, which now holds 261 bouts across 31 events. The
tournament final is not counted as a title.

**The coverage gate can fail.** `career_coverage` now reports unresolved
source-id claims and sees suffixed identities, which the previous version could
not: it scored a fighter carrying two men's careers as fully covered. Coverage
reads 1,816 of 1,827 eligible careers, 99.4%, against 1,821 of 1,825 before —
the number got worse because the repair exposed careers a false merge had hidden.

**Published surfaces.** The women's Prime section is headed as qualifiers rather
than a top ten it never had; women's boards print women's division labels; and
the missing-promotion share reads 54%, which is now measured rather than quoted
from three places that disagreed. The exposure pseudo-count was re-measured on
the repaired corpus and `k = 5` was retained on the evidence, not on inheritance.

## 2026-09-03 - Publication contract reconciled

No published score or rank changed. The public documents now state the current
rules once and draw changing release facts from the generated block shared by
`README.md` and `RANKINGS.md`.

- Consolidated twelve overlapping README principles into eight single-sentence
  rules and removed the false claim that fight outcomes were the only inputs.
- Removed stale Prime prose from `RANKINGS.md`, including the 70/2 qualifier
  counts, the use of a ten-year average as a peak and a reference to a fighter
  absent from the cited table. Prime qualifiers are now generated as 65 men and
  1 woman.
- Added the data-through date and whole-career coverage to the generated release
  facts, so the `2026-08-13` dataset name is no longer presented as its data
  cut-off.
- Recorded the final same-day layoff design: the discarded annual-retention
  penalty does not apply to Current; the shared layoff rule lowers the value of
  beating a returning opponent in all three achievement calculations.
- Removed the unused post-rating inactivity calculation and its fallback path;
  Current now retains only the age projection, coverage adjustment and stated
  eligibility rules.
- Corrected the active Source Matrix to the implemented integrity factors:
  PED 0.90, disqualification 0.96 and missed weight 0.94.

The suite now checks release volume, data-through date, whole-career coverage
and Prime qualifier counts in both public documents, checks each README
principle is one sentence, and checks the Source Matrix against the code.

## 2026-09-03 - Current board published, drifted figures repaired

This entry records the first Current-board design. Its 80% annual-retention
rule was replaced later the same day by the opponent-pricing rule recorded
above; the 18-month and eight-UFC-bout eligibility rules remain current.

**A third board is published.** The overview had promised a Current ranking —
"how good are they now" — since the four-row summary was written, and never
carried one. It does now, as a men's top 30 in the overview and men's and
women's tables in the publication.

**Current is not a re-sort of the other two.** It starts from the last fitted
rating carried to the snapshot date through the measured age-drift curve, then
applies two screens and one adjustment, all borrowed rather than invented:

- **18 months since the last bout**, stated policy set by the project owner. The
  age projection is shallow — 37 points for Khabib Nurmagomedov's five years
  away, 48 for Georges St-Pierre's nine — so without it the board seated retired
  champions 4th and 21st and answered "how good were they" a third time. It also
  withholds fighters who have not retired: Jon Jones and Shavkat Rakhmonov.
- **At least 8 UFC bouts**, the bar the Prime board already applies to an
  opponent before a win over them counts. Nothing in this model caps an unbeaten
  record from above, so a fighter who rarely loses in a weak field rates
  alongside one who has beaten contenders. Ranked without it the men's top 30
  held six Bellator and PFL fighters, Usman Nurmagomedov 2nd. The screen is the
  model declining to place them, not a verdict on them.
- **A compounding charge for time away.** The recency bar asks when a fighter
  last competed and cannot see a layoff that *ended* recently, so one comeback
  bout re-admitted a decade-old rating at nearly full value: Ronda Rousey last
  fought in the UFC in 2016, returned in May 2026, and the ten-year gap cost her
  36 rating points, seating a 2015 rating 3rd on the women's board. A year out
  costs a fraction of what a fighter has left, not a fixed number of points, so
  each of the last ten years holding no bout now retains 80% of that fighter's
  edge over the contender line. Eight idle years leave 17% of it; Rousey places
  11th. The idle-year count is published beside the rating.
- **The exposure factor**, shrinking the distance from the contender line rather
  than multiplying the rating. The all-time board multiplies Career Skill Mass, a
  sum with a real zero; a rating is an interval scale with no meaningful zero, so
  the same factor cannot scale it.

The 18-month bar and the 80% annual retention are stated policy in the sense
CONTENDER_LINE_MU is: they say what "current" is willing to claim. Neither is
fitted, and no accuracy measure selected them — there is no comeback sample in
this corpus large enough to estimate a return-from-layoff effect.

Fighters failing either screen are withheld with the reason recorded, which is
the refusal the other boards already make about thin evidence.

**Defects fixed:**

- `completeness_gated_board` computed `eligibility_override` and then dropped it
  from its own output, so the override count `build_boards.py` reported was
  structurally zero however many fighters the title override had seated. The
  flag is provenance for a published rank and now travels with the board.
- The changelog's own "Top 10" took the ten best fighters above three rating
  periods, ungendered — a combined men-and-women list, the exact ranking this
  project refuses to publish, and gated well below the published floor. Amanda
  Nunes appears inside two historical men's top tens above for that reason. It
  now quotes the published men's board.
- Markdown pipe escaping in a fighter name wrote two backslashes, escaping the
  backslash instead of the pipe, and would still have broken the row.
- The notebook builder and `refresh.py` each wrote the notebook their own way and
  neither matched the committed file, so every rebuild rewrote 69 unchanged lines
  of escaped em dashes. One writer now, and a rebuild with no content change
  produces no diff.

**Published figures corrected against the snapshot they describe.** The
generated tables cannot drift; the prose around them had. Demetrious Johnson was
called 6th on a board that has him 7th; the two resume scores read 1,170 and
1,000 against 1,139 and 1,009; his exposure factor read 0.904 against 0.897; 70
men were said to qualify for a board 72 qualify for; Jiri Prochazka's record was
given as 39 fights against 40. The paragraph explaining the contender line said
fighters "peaked at" figures taken from the Prime column, which is a best-decade
level and a different quantity — Anthony Pettis reads 1,759 there and peaked at
1,882 — and it read Frank Mir off a top-100 table he is not on.

`tests/test_readme_narrative_figures.py` now holds every one of those figures to
the snapshot, so the next drift fails the suite instead of shipping.

**Leaner:** the rating-column preference lists lived in both `build_boards.py`
and `analysis/viz.py`, kept in step by a comment saying they must be — and they
had already disagreed once, the notebook showing Career Skill Mass while the
board ranked Public Legacy Score. One definition now, in `ratings/boards.py`.
Removed `analysis/viz.py:source_coverage_summary`, called from nowhere.

## 2026-09-02 - Careers completed, promotions relabelled, major titles floored

**The rankings changed**, for two reasons: the corpus grew and the ratings were
refitted on it, and the title term gained a minimum credit for winning a major
championship. No model setting changed.

**A major title win now carries a floor of 0.05.** A title win is priced
`floor + (1 - floor) * q**4`, applied only to championships in a tier-1
promotion. Value still comes from the opponent beaten, and the convex ordering
above the floor is untouched — only the bottom is lifted. Winning the UFC
light-heavyweight title over Glover Teixeira, who rated 1879 against an 1865 bar,
priced at 0.073 and now prices at 0.119. Fighters in the top 100 scoring zero on
the title term fall from 16 to 14; agreement with elite wins rises from 0.5911 to
0.6055 on a fixed population. Single-upset padding does not return: Matt Serra
falls rather than climbing, because a floor paid to every champion dilutes a
career built on one exceptional win. Losses are unaffected — they are not in the
ledger, and crediting them was refused on 2026-09-01.

Broken readers repaired first, because everything after this depended on them:

- Reconnected career coverage and Sherdog birth-date staging to the consolidated
  SQLite page store introduced on 2026-09-01. The broken paths reported zero
  coverage and zero Sherdog birth dates; the repaired readers find 5,702 fighter
  pages and 4,722 resolved birth dates.
- Made the coverage audit measure whole-career rows merged into the corpus, not
  merely pages cached. A cached page whose rows never merged truncates a career
  exactly as much as no page at all.

Then the data was completed:

- Repeated builder runs closed all but four of the 77 careers the 2026-08-27
  crawl could not resolve. The careers merged in the first pass named the missing
  fighters as opponents, which made them identifiable. Whole-career coverage of
  the eligible roster is now **1,821 of 1,825, 99.8%**, up from 95.5%. The four
  that remain — Leonardo Mafra, Thiago Perpetuo, Marcos Vinicius, Ozzy Diaz — are
  names Sherdog's search cannot separate from namesakes.
- Recovered a promotion for **22,874 fights** that carried none, by matching the
  event name against the committed, time-aware rules. An event the rules do not
  match stays unknown rather than being guessed; 52,802 rows remain unlabelled.
- Fixed promotion normalization so a label the pipeline itself writes is read
  back as the same label. `Major Regional` names a family whose rule pattern
  lists the promotions in it, so storing the canonical name and reading it back
  returned `Unknown` and priced the fight at the lowest tier, 0.20 instead of
  0.42. **6,081 rated fights were affected.** Nothing failed; the exposure factor
  was simply wrong. `tests/test_legacy_resume.py` now states that shape.

Then the model settings were re-tested and the ratings rebuilt:

- Re-measured the rating drift setting on the completed corpus over seven rolling
  origins, 1,417 events and 4,060 held-out fights. Halving it is now **resolved
  worse** (+0.00178 log loss, CI95 [+0.00033, +0.00323]) where it previously did
  not resolve; doubling it remains unresolved. `WHR_W2_PER_DAY` stays at 0.0004,
  because a setting only changes on a resolved improvement.
- Refitted the ratings and rebuilt every board and audit. Rated fights 80,598 to
  **81,281**; rated fighters 33,692 to **34,085**.

What the completion was worth, on the statistic this repair exists to move:
Khabib Nurmagomedov was rated 206 points above the strongest opponent he had ever
faced on 14 recorded fights, and 160 points above on all 30. Seika Izawa, whose
record was already complete, did not move: 319 before, 320 after.

Guards added so none of this returns silently:

- A majors rating refuses to run without a current, passing coverage audit, and
  fails before the fifteen-minute fit rather than after it.
- Retired rating artifacts must be removed successfully; a locked stale file now
  stops the rebuild instead of surviving beside fresh output.
- The top-100 audit requires rating history and source fights before rebuilding
  the public score, so it cannot silently emit a skill-only board.
- Coverage reports retain every unresolved or unreachable name instead of
  truncating each list at 50.

## 2026-09-01 - Dead data and dead code swept out

No ranking changed. Every published table still matches its board artifact
row for row, and the release facts beside them are the same figures.

- Removed 1.35 GB of material nothing could read, taking the working copy from
  2,070 MB to 706 MB. All of it was already outside version control, so the
  repository history is untouched.
- The FightMatrix profile cache held 4,337 pages; the bounded crawl the engine
  actually runs needs 302. The other 4,035 were left by the depth-one expansion
  that was measured and never promoted. They are gone, and their ids are listed
  in `_archive/20260901-lean-pass/stale_profile_ids.txt` so the crawl can
  be aimed at exactly them again if that experiment is ever revived.
- Removed the four 2026-08-14 expansion snapshots. Their producer was archived
  on 2026-08-31, so no live code could open them.
- Removed three ad-hoc backup parquets that had been left inside the published
  2026-08-13 snapshot. A release directory should hold the release.
- Removed the regenerable SQLite and cache trees under four `_archive` folders,
  and four abandoned pytest temp directories.
- Retired 19 chart builders from `analysis/viz.py` that the notebook never
  drew — 796 lines, 16% of the file. Four of them read `sleeve_attribution`,
  which no snapshot has produced since the 2026-08-20 core evolution, so they
  could not have run against current data. Two had no caller at all.
- Removed a second, unused README-writing path in `build_boards.py`. The four
  invariants its tests covered now run against the publisher that actually
  writes the files, so the coverage is real rather than nominal.
- Gave both Sherdog readers one user agent and one politeness delay. They write
  into the same cache directory and fetch from the same host; the second set of
  values was drift, not a second policy.
- Removed `build_organization_map` and `annotate_organizations`, which belonged
  to the archived expansion pipeline.
- Put every scraped page in one store per source. Each reader had been writing
  one file per page into its own directory in its own layout — 6,972 files across
  three naming schemes. `loaders/page_cache.py` now holds them as gzipped rows in
  a single `pages.sqlite` per source, and is the only code that reads or writes a
  cache. Every page was verified to read back identical before a loose file was
  removed. The working copy went from 7,493 files to 566, and the FightMatrix
  cache from 72.3 MB to 9.4 MB because it had never been compressed.
- Merged the two decision registers into one, `docs/DECISIONS.md`. They had
  repeated six of seven refusals word for word, carried two rebuild command
  blocks, and one had grown two outcome sections and two "still open" lists. Not
  one open item or refusal was dropped. The originals are in
  `_archive/20260901-lean-pass/docs/`.
- Removed from `docs/CAREER_COVERAGE_2026-08-27.md` the five findings it restated
  from the methodology record, which holds them with full tables and confidence
  intervals. The one item still open moved to the register.
- Archived `analysis/CHART_PLAN.md`. It was a completed 2026-06 rollout plan,
  already labelled historical, kept live only because three code comments cited
  it; those now cite the archive.

## 2026-08-31 - Repository consolidation and consistency repair

- Replaced the research-log README with a business overview and moved all four
  generated public tables into `RANKINGS.md`. Release facts and tables now
  validate and publish together, preventing partial refreshes.
- Preserved one preferred row per bout while recording every source membership.
  Named scopes now retain shared bouts even when another corpus supplied the
  preferred parse. Canonical same-night rematches remain distinct by fight URL.
- Corrected accent/alias winner comparisons, prequential favorite/underdog
  labels after side randomization, and gender-isolated bootstrap event weights.
- Labelled Career Skill Mass intervals as diagnostic; they are not presented as
  uncertainty for the Public Legacy board.
- Made SQLite rebuilds promote only complete sibling builds, replaced the large
  old-snapshot database test with a synthetic fixture, and added Prime board
  tables and indexes.
- Added the elite-tested Prime board: the same Prime score behind a floor on
  proven record — at least 5 wins, inside the fighter's own selected Prime
  window, over opponents rated 1750 or higher at the time who also had 8 or
  more UFC bouts. Line and minimum are stated policy,
  set after reading qualifying names at several candidate lines. 78 men and 2
  women qualify; published as men's top 50 and women's top 10 in `RANKINGS.md`.
  Two earlier rules were built and rejected on named fighters. Counting
  ranked-or-title bouts measured longevity, seating Machida, Davis and Chandler
  on volume while withholding Makhachev and Topuria. Averaging the ten toughest
  opponents measured gatekeeping: Roy Nelson (0-10) outranked Khabib and
  St-Pierre, and a 1950 bar excluded Jon Jones.
- Re-ran the rating snapshot on the repaired corpus. `combined_fights` rows
  81,308 -> 81,309 and `pre_unified` 252 -> 253 (the recovered UFC Japan 1997
  same-night rematch, an overturned no-contest). Rated bouts stay 80,697 and
  every published score is unchanged to machine precision across all 33,692
  rated fighters; the release facts now carry `available_in_corpora`.
- Excluded `_archive` from lint configuration so the documented
  `ruff check .` verification command passes, and repaired stale source and
  database table listings in `data/SOURCE_MATRIX.md`.
- Archived the closed recursive FightMatrix expansion subsystem and historical
  design records with restoration instructions. Finalized experimental
  snapshots and intentionally retained research evidence were not removed.

## 2026-09-01 - Trim the published columns and retire the second Prime board

- Audited the all-time scoring path for the join defect found in the elite gate.
  It is clean: the fight table, organisation context, appearances and all three
  ledgers hold one row per key, and the printed components reconciled to the
  published score to 4.5e-13. The 2026-08-28 tournament fan-out was the only
  fault of that class.
- Every board now prints the same two figures beside the rank: the fighter's
  level across their best elite decade, on the same scale as the contender line,
  and how many contenders they beat inside it. The three normalised component
  columns on the all-time board were retired -- they restated the score they add
  up to -- along with the separate career-peak column they duplicated.
- The elite board no longer prints its own score. It is ordered by elite-win
  mass, whose unit is rating points times wins, which reads against nothing; the
  two figures it is built from are shown instead.
- Retired the ungated Prime tables from the publication. The elite-tested board
  answers the same question behind an evidence floor, so two Prime tables was
  one too many. The `prime_board*.parquet` artifacts remain.
- Rewrote the overview: the word "business" is gone throughout, the published
  outputs are down from six to four, and stale prose was cut -- a Prime window
  definition the board no longer uses, a Score column that is no longer printed,
  and an uncertainty caveat describing artifacts the snapshot does not contain.

## 2026-09-01 - Choose the elite decade by wins, not by the quietest rating

- The elite board read its win count from `symon_prime_score`'s window, which is
  chosen by mean rating. That selects the stretch a fighter lost least in,
  because an unbeaten record is rated above everyone in it. Daniel Cormier's
  window was his 13-0 Strikeforce run of 2009-2013, putting his whole UFC title
  reign outside it and counting 2 qualifying wins where he has 8; Mirko
  Filipovic scored zero in-window wins the same way, while fighters with long
  flat windows kept all of theirs.
- The board now picks, per fighter, the ten-year stretch holding the most wins
  over contenders, ties broken by the stronger stretch, and reads both the win
  count and the level from it. Cormier enters at 5th and Fedor Emelianenko at
  26th. Qualifiers go 34 -> 71.
- Reading both numbers from one window settles the leakage question in both
  directions: a win cannot certify a stretch it falls outside, because the
  stretch is defined as the one the win sits in.
- The published `Level` column is that window's mean rating rather than the
  career peak, so the number driving the score is the one shown.
- Cro Cop and Khabib Nurmagomedov remain withheld on 4 qualifying wins against a
  minimum of 5. Lowering the minimum to 4 would admit them but also Movsar
  Evloev, Ian Machado Garry and Umar Nurmagomedov, so the minimum stands.

## 2026-09-01 - Publish the rating scale beside the resume scores

- The all-time board printed only resume figures, so the 1750 contender line
  used by the elite Prime board could not be read against any name. Every
  published board now carries a `Peak` column: the highest rating the fighter
  ever reached, on the same scale as the line.
- The release facts now generate the line and its reach rather than stating it
  in prose, which would go stale on the next rebuild. On this release 1750 is
  reached by 19.2% of established fighters.
- Recorded a caveat that follows from that measurement: at roughly a fifth of
  established fighters, 1750 selects durable roster regulars rather than title
  challengers, so the word "contender" overstates it. The five-wins-in-one-
  window requirement, not the height of the line, is what makes the board
  selective.

## 2026-09-01 - Elite Prime board: rank elite-win mass, not the bare level

- The board ranked the Prime level alone. A level is a rate and does not grow
  with the number of hard fights behind it, so Ilia Topuria placed above Georges
  St-Pierre on 5 qualifying wins against 11, and Anderson Silva (11) sat below
  Vadim Nemkov (5). It now ranks qualifying wins multiplied by how far the
  fighter's peak stood above the weakest qualifying level. St-Pierre moves to
  3rd, Topuria to 6th, Silva to 8th and Nemkov to 13th; Sean Strickland (9)
  passes Anthony Johnson (6). Score, level and win count are all published, and
  the measure carries no tuning constant.
- Two orderings were measured and rejected first. Discounting the level by
  evidence saturates: no setting separated Silva from Nemkov meaningfully, and
  they finished 1.2 points apart at the closest one. Anchoring that discount at
  the cohort mean was worse, lifting sub-mean fighters as their evidence thinned
  and producing dominated pairs such as Poirier (1927, 5 wins) above Sterling
  (1930, 7 wins).
- The empirical-Bayes shrinkage inside the Prime score was found inert and is
  not the mechanism used: between-fighter spread is 101.2 Elo against a median
  sampling variance of 33.96, so its factor is 0.99+ for every fighter and it
  moves a qualifier by at most 2.9 Elo.

## 2026-09-01 - Elite Prime gate: same-day fan-out and temporal leakage

- The elite board ranked the bare Prime level, which is a rate and does not grow
  with the number of hard fights behind it, so Ilia Topuria placed above Georges
  St-Pierre on 5 qualifying wins against 11. Each level is now credited above
  the weakest qualifying level in proportion to the elite wins behind it, half
  credit at the five-win minimum. St-Pierre moves to 3rd and Topuria to 5th.
  The score, the underlying level and the win count are all published.
- The empirical-Bayes shrinkage inside the Prime score was found to be inert and
  is not the mechanism used: between-fighter spread is 101.2 Elo against a
  median sampling variance of 33.96, so its factor is 0.99+ for every fighter
  and it moves a qualifier by at most 2.9 Elo.
- The credit is anchored at the weakest qualifying level, not the cohort mean.
  A mean anchor lifts sub-mean fighters as their evidence thins and produced
  three dominated pairs, including Poirier (1927, 5 wins) above Sterling
  (1930, 7 wins). The floor anchor is monotone in level and evidence alike.

- The opponent-rating join matched on `(opponent, event_date)` only. WHR writes
  one row per appearance, so a same-day tournament gave an opponent several
  rows and fanned 161,394 appearance rows out to 166,094. Three fighters
  crossed the five-win line on duplicates alone: Mirko Filipovic and Wanderlei
  Silva (5 -> 4) and Renato Sobral (6 -> 3). The join now averages an
  opponent's rows per event, matches on event as well as date, and asserts one
  row per fight and fighter.
- Qualifying wins were counted over the whole career while the Prime score
  describes one selected ten-year window, so later wins certified earlier
  peaks. Khamzat Chimaev's window ends 2023-10-21 with three qualifying wins
  inside it; the Whittaker (2024) and Du Plessis (2025) wins were being
  counted. 41 fighters qualified only on post-window wins. Wins are now
  restricted to the fighter's own window, and the men's board goes 78 -> 34.
- Prime is now scored inside each gender component. The empirical-Bayes
  shrinkage cohort previously pooled both, letting a disconnected bout graph
  move the other graph's scores.
- A Prime window can no longer end between two bouts on the same date, so row
  order cannot decide whether a same-day loss falls inside the peak.

## 2026-08-27 through 2026-08-28 - Coverage, ledger, and release repair

- Repaired whole-career major-promotion coverage and published one authoritative
  maximum-coverage fight table with a named `majors,pre_unified` selection.
- Split men's and women's boards, shipped method-aware production WHR, and
  rebuilt the Public Legacy title and schedule ledgers.
- Removed tournament appearance fan-out (9,580 duplicate rows), moving Matt
  Hughes from 7th to 9th and Dan Henderson from 8th to 23rd on that release.
- Rebuilt schema-8 held-out prequential evidence and recorded unresolved model
  choices in the decision register so closed tuning options are not repeated.

## 2026-08-26 - Stale-surface cleanup; no data rebuild

- Archived the obsolete local SQLite export, pre-schema-6 prequential exports
  and folds, pre-projection age experiment, and fixed-name era-skew caches.
  Raw/source caches and the current ranking snapshot were not moved or rebuilt.
- Archived the closed top-100 era-skew notebook, helper modules, and its
  investigation-only tests. The result remains historical evidence, but its
  UFC-only initialization and fixed cache names are not safe against the
  current whole-sport snapshot.
- Prequential summaries now record their cache schema, and the dashboard fails
  closed when the summary is absent or mismatched instead of displaying stale
  held-out evidence.
- Corrected `SOURCE_MATRIX.md`, FightMatrix historical notices, reclamation
  paths, and post-reclamation manifests. Cleaned lint-only debris without
  changing rating behavior.

## 2026-08-19 through 2026-08-25 - Current scoring and scope contract

- Fixed WHR prior mass per fighter, added Dirichlet event-bootstrap rank
  intervals, and replaced the public peak family with one career functional.
- Published the whole-sport `majors,pre_unified` scope with one deduplicated
  `combined_fights.parquet`; production evidence weights remain 1.0.
- Learned the age-drift prior and projected it through inactivity into Current
  skill. The all-time score is not inactivity-decayed.
- Reverted raw Career Skill Mass as the public board. Public All-time is
  `public_legacy_score`: exposure-adjusted skill plus title resume priced by
  each opponent against the contender line of that opponent's division/year.
- Corrected division-scoped title pricing and published the Top 100 from the
  board artifact. The drawn-title lineage defect noted in the 2026-08-18 entry
  was also corrected in later vectorized lineage code.
- Archived closed research drivers; current decisions are recorded in
  `_archive/20260831-repository-consolidation/docs/BOARD_AND_IDENTIFICATION_2026-08-25.md`
  and the repository `README.md`.

## 2026-08-18 - Differentiator audit: prequential harness, 30-64x pipeline, market weighting deleted

Full historical write-up in
`_archive/20260826-stale-project-material/docs/DIFFERENTIATOR_AUDIT_2026-08-18.md`.

**Performance, with bit-identical output.** Row-wise work was hoisted out of the
per-window and per-event loops it did not belong in; the peak window scan became
a two-pointer over numpy slices; the O(events x fighters) Python rank sort in
`prefight_ranking_context` became a numeric lexsort keyed on ids assigned in
sorted-name order (preserving the `(-mu, name)` tie-break exactly);
`iterrows`/`to_dict("records")` were replaced with array slicing.

- `rate_snapshot.run()`: UFC-only 878s -> 29.3s, complete-edge 2,925s -> 74.5s,
  reliability 2,922s -> 74.9s, raw 14,041s -> 636s. All 17 artifacts exact at
  every scope.
- `analysis/fightmatrix_graph.reconcile_bouts` (archived 2026-08-31 to
  `_archive/20260831-repository-consolidation/analysis/fightmatrix_graph.py`):
  ~720s -> 11.3s on 80,667
  perspectives, all 80,667 decision rows identical.
- `tests/test_pipeline_vectorization.py` pins each rewrite against a reference
  implementation written the slow way, since snapshots are gitignored.

**New: `ratings/prequential.py`** - rolling-origin prequential evaluation.
One chronological sweep yields every one-step-ahead prediction for the Glicko
filters (no refit); only WHR, a smoother, refits per fold. Metrics: log-loss,
Brier, accuracy, AUC, reliability curve, ECE. Segments: division, era,
finish/decision, favourite/underdog, cross-org, completeness band. Benchmarks:
no-vig closing odds and p=0.5. Folds cached and resumable. Drivers:
`build_prequential_evaluation.py`, `build_crossorg_weight_sweep.py`,
`build_scope_prequential_comparison.py`.

**REMOVED: market-relative performance weighting.** `perf_factor_odds` was never
a term in the signal that produces `performance_weight`; the only live path was
a rank-gated odds confirmation firing on 35 of 16,958 appearance rows. Paired
held-out log-loss effect: −1.4×10⁻⁶ [−3.2×10⁻⁶, +3.4×10⁻⁷], an interval spanning zero. Deleted:
`_MoneylineAnchors`, `_odds_factor`, `_upset_odds_signal`, `perf_factor_odds`,
the four `PERF_ODDS_*`/`PERF_UPSET_ODDS_*` constants, `viz.odds_impact_chart`,
the `mkt_impact` notebook panel (generator and `analysis/notebook.ipynb`), and
the tests and doc claims for all of it. `odds_lines.parquet` is retained and
promoted to the scoring benchmark.

Effect on a rebuild: `canonical`/`method`/`whr`/`*_integrity` unchanged;
`performance_weight` moves on 35 rows (max 0.00765); 29 fighters shift by at
most 2 places on `rank_method_performance`. **Snapshots need a rebuild.**

**New: `ratings/boards.py`** - the boards that survived. `integrity_ledger()`
lists every discounted appearance with its reason;
`integrity_discounted_board()` debits the fighter being discounted and nobody
else (the `*_integrity` rating streams raised 325 of 401 fighters and lowered
76, because WHR re-anchors the global mean every pass);
`completeness_gated_board()` returns "insufficient observed history to rank"
instead of seating a fighter at the 1500 default. Driver: `build_boards.py`.

**Leaned out.** Two WHR streams and four scripts removed, no board affected:

- `whr_integrity` and `whr_performance` are no longer produced. Each was a full
  smoother pass plus two period-score passes per rebuild, and **nothing read
  them** — no board, chart, table or export. The public "All-time" lens uses
  `whr_integrity_performance`; the headline uses base `whr`. Both stay.
- The `RANKINGS_SUMMARY.xlsx` pipeline (`build_rankings_sheets.py`,
  `build_rankings_charts.py`, `build_top20_insights.py`, `fix_xlsx_calcchain.py`)
  moved to `_archive/20260819-xlsx-reporting-superseded/`. The notebook replaced
  the workbook; none of the four is imported by any module or test.
- 607 MB of redundant local data removed — 185 MB of byte-identical staging
  copies duplicated across the depth-one scopes, and the two experimental
  SQLite exports. See `_archive/20260831-repository-consolidation/data/RECLAIMED_2026-08-19.md`. Production database,
  snapshots and the crawl cache untouched.

UFC-only rebuild is now 28.3 s (from 878 s), producing 5 Glicko streams and 2
WHR streams instead of 5 + 4.

**Preserved defect, now pinned by a test.** A drawn title bout vacates the
modelled championship lineage, because `if not winner` does not catch NaN.
Five bouts affected (Edgar at UFC 136, Woodley at 209, Figueiredo at 263,
Grasso at 306, Pulver at 63). Left exactly as-is through the performance work
and covered by `test_drawn_title_bout_vacates_the_modelled_lineage`; fixing it
is a separate decision.

## 2026-05-28 - Dual division concept + lens consolidation + Weight Classes section

Follow-up to the same-day title-anchor change. Walking through real careers
(GSP one MW cameo, Makhachev never lost LW before moving to WW, Topuria one
LW belt over a long FW career, Pereira majority LHW) showed one label is not
enough: divisional rankings should bucket by where the *career* happened, but
"where this fighter competes now" is its own useful answer.

- **Two divisional labels per fighter.** `ratings/division_resume.py`
  `primary_division_rows` now returns `career_division` (simple majority of
  effective fights, recency as tiebreak) **and** `current_division` (most
  recent UFC title-fight win, or the same as career when no belt was ever
  won). Old `primary_division` / `primary_division_reliability` columns are
  retired. Result: GSP is a career WW (one MW cameo doesn't relocate);
  Makhachev is a career LW (currently WW); Topuria is a career FW (currently
  LW); Pereira is now career LHW (more UFC fights than at MW).
- **Divisional bucketing uses career.** Every single-division view —
  leaderboard filter, `top_fighter_placement_scatter`,
  `top100_division_density_chart`, `division_strength_comparison_chart`,
  `sleeve_ranking_table` — now buckets by `career_division`, so a fighter
  surfaces under the class they made their name in regardless of a recent
  cameo. `current_division` is shown as a "Now competes" column where it
  differs.
- **Lens dropdown reduced to {Wins, Complete, Legacy}.** Finishes / Clean /
  Strength were thinly-different leaderboards: Complete already combines
  finish-quality + integrity + opponent-strength, and the PED list at the
  bottom of the notebook surfaces the integrity layer directly. Internal
  Clean/Strength labels stay in the audit ("What Moved a Fighter's Rating")
  cell because they describe the layers behind Complete.
- **Weight Classes section is one cohesive block.** Strength-over-time,
  single-year ranking, era heat map, top-100 share, and a division-leaders
  table all live in one cell with shared year-range and division controls.
  The old standalone "Era Check" section is gone — the heat map moved here.
- **Year range slider replaces single-year controls** on the strength
  timeline + era heat map; a separate snapshot-year slider drives the single-
  year ranking. Subsection of years is now a first-class control.
- **Single-year division ranking redesigned.** Replaces the aggregate
  one-bar-per-division chart with a per-class mini-leaderboard: top 5 actual
  fighter names in each selected weight class for the snapshot year. New
  helper: `analysis/viz.py:division_year_top_fighters_chart`.
- **Current-leaders table is per-division.** The old multi-division "current
  leaders" table is replaced with a single-division Dropdown → top 15 of
  that class (the user's "select a class, see the top 15"). The table also
  flags movers via a "Now competes" column.
- **Résumé vs Rating moved up + polished.** It now sits right after the
  Rankings (it's the natural sanity-check for them). Scatter labels the top
  six by name, ranks 1-10 keep their numbered chip, the long tail is a
  uniform small dot — no more "every dot fights for space" cluster. Top-100
  share moved into the Weight Classes block.
- **Win-streak overlay.** The streak section's fighter search now *overlays*
  the searched fighter's timeline on top of the picked-streak fighter rather
  than replacing it, so two runs can be compared head to head on the same
  axes. Primary line stays sky / secondary line goes violet.
- 155 passing (one new dual-division test for the GSP case; the
  notebook-dashboard test was updated for the moved era widget).

## 2026-05-28 - Title-anchored home division + cross-division pedigree carry-over

Acts on the observation that a fighter's home weight class was identified by
raw plurality of effective fights, which mislabeled Topuria (FW → LW),
McGregor (FW → LW), and Makhachev (LW → WW) — fighters who *vacated* a belt
and *won* the next division's title. Cameo fights up or down a class were also
pulling fighters' divisional placement around.

- **Home division now follows the belt.** `ratings/division_resume.py`
  `primary_division_rows` picks home as the division of the fighter's most
  recent UFC title-fight win (a title *loss* up or down a class —
  e.g. Volkanovski's lightweight title shots — does not relocate).
  Non-champions stay on the majority-of-career rule, with recency only as a
  tiebreak. Catch Weight / Open Weight / unparsed labels are no longer eligible
  as a home class.
- **Cross-division pedigree carry-over.** Per-division resume scores now shrink
  toward `pool_mean + bounded pedigree bump` rather than the pool mean alone.
  The bump is `min(0.30 × (fighter_best_other_division − pool), 40)` — a proven
  mover starts a little above the pool ("first fight bump") and converges
  toward their real in-division resume as the reliability shrinkage flattens.
  The cap keeps it a bump, never a full legacy loan: the no-legacy-loan
  regression test still passes (a thin two-fight cameo cannot top an
  established reign — GSP, Usman, Hughes still lead all-time Welterweight even
  with Makhachev now bucketed there).
- **`primary_division_share` → `primary_division_reliability`.** The old
  "share" was a fraction of effective fights and read misleadingly low for
  fresh title movers. The replacement is the home division's resume reliability
  in [0, 1] — how earned the home label is. Volkanovski FW ≈ 0.81,
  Makhachev WW ≈ 0.20.
- **Single-division views bucket by home.** `analysis/viz.py` divisional
  sleeve table, top-fighter placement, top-100 density, and division-strength
  comparison now prefer `primary_division` over `recent_division` (last bout),
  so a champion who moved up is listed under the division they actually
  belong to.
- New constants in `ratings/constants.py`: `DIVISION_CARRYOVER_FRAC`,
  `DIVISION_CARRYOVER_CAP`, `DIVISION_HOME_RECENCY_HALFLIFE_DAYS`. New
  `division_resume` columns: `division_last_fight_date`,
  `division_last_title_win_date`, `division_recency_weight`,
  `division_carryover_bump`.
- `pytest` 154 passing (including 5 new home-division scenario tests); snapshot
  `2026-05-13` + SQLite regenerated.

## 2026-05-14 - Active project cleanup

- Archived the redundant Greco scraper checkout; its six CSVs matched
  `data/raw/2026-05-13/` byte-for-byte. `refresh.py` and
  `loaders/ufcstats_loader.py` now default to `data/raw/<snapshot-date>` when
  those CSVs exist.
- Archived two unused UFC-DataLab CSVs (`stats_processed.csv`, `stats_raw.csv`);
  the four CSVs read by `loaders/datalab_loader.py` remain active.
- Removed regenerable local artifacts: `.test_tmp/`, empty Codex/agent
  scaffolds, empty `scripts/`, and all `__pycache__/` directories.
- Moved stale outer-folder `data/` and `analysis/` contents to
  `F U N/archive/symon-ufc-rank-engine-cleanup-2026-05-14/`.

## 2026-05-14 - WHR promoted to headline + title-bonus de-duplication

Acts on the consensus-validation finding (MODEL_ISSUES_AND_DIAGNOSIS.md
Issue 10): the windowed Glicko-2 period streams still mis-ranked relative to
consensus (Benson Henderson #8, Chris Weidman #11 on a 12-8 record, Cormier
above Jon Jones) while the WHR sidecar did not.

- **WHR is now the default headline ranking.** `rate_snapshot` leads its
  report with `sustained_peak_headline_mu_whr` / `five_year_peak_headline_mu_whr`
  (the `method_integrity_performance` stream is kept as a comparison print);
  `refresh.py`'s changelog top-10, `viz.sustained_peak_leaderboard_chart`, and
  the notebook fighter card all lead with WHR. Rationale: WHR is a smoother,
  so it is comparable across eras at the rating layer and does not carry the
  era-inflation / career-shape artifacts of the windowed streams.
- **Title bonuses de-duplicated in `ratings/peaks.py` `_context_adjustment`.**
  The title-win / champion-win / divisional-rank / P4P-rank win bonuses all
  describe the same fact ("you beat elite opposition") and were being SUMMED —
  a title win over a top-5 P4P-top-5 reigning champion stacked
  `55 + 35 + 25 + 25 = 140` mu on one fight, multiple-counting that floated
  title-reign-then-decline resumes. They are now DEDUPLICATED VIA `max` (the
  single strongest signal), matching `combined_opponent_quality_level` and the
  performance sleeve. Title-fight participation (`+8`, applies win or lose)
  stays a small separate additive term.
- `pytest` 119 passing; snapshot `2026-05-13`, SQLite, notebook regenerated.

## 2026-05-14 - Literature-grounded re-parameterization + WHR smoother sidecar

Replaces the hand-picked Phase-0 sensitivity constants with data-derived,
reliability-weighted quantities, and adds a Whole-History Rating smoother as a
sidecar stream. Literature basis: Berry, Reese & Larkey (1999) on era bridges;
Efron-Morris / James-Stein empirical Bayes; Coulom (2008) Whole-History Rating;
Dangauthier et al. (2007) TrueSkill Through Time.

**Phase 1 — `ratings/peaks.py` re-parameterization (all data-derived):**

- **Era / division normalization** is now empirical-Bayes. Each calendar
  year's mean shift is James-Stein shrunk by `tau2/(tau2+sampling_var)` (with
  `tau2` estimated from the data) and gated by the year's *bridge fraction* —
  the share of that year's fighters who also fought another year (BRL: era
  effects are only identifiable through fighters who span eras). Each
  division's mean/std is empirical-Bayes shrunk the same way. Net realized
  strength is `ERA_NORM_MAX_STRENGTH * eb_factor * bridge_factor` — strictly
  milder than the old flat 0.5 and mildest where data is thin/unbridged.
- **Opponent-quality weight** is now a logistic (Bradley-Terry-shaped) mapping
  of opponent quality to weight, replacing the ad-hoc power law.
- **Information-weighted results.** A win is weighted by opponent quality; a
  loss is weighted by opponent *weakness* on top of a real floor (losing to a
  weak opponent is more damning than losing to a champion).
- **Empirical-Bayes score shrinkage.** Each fighter's window score is
  James-Stein shrunk toward the pooled mean by its sampling reliability
  (`within_window_var / window_n`) — mild for well-sampled windows.

**Phase 2 — `ratings/whr.py` (new) Whole-History Rating smoother:**

- A Bayesian smoother (dynamic Bradley-Terry likelihood + Wiener-process
  prior, joint MAP over the whole history via per-fighter tridiagonal Newton
  steps). Unlike the Glicko-2 *filter*, it propagates information both
  directions, so ratings are comparable across eras at the rating layer.
- Runs as a sidecar `whr` stream: `ratings_history_whr.parquet`, `mu_whr` in
  `ratings_current`, plus `sustained_peak_*_whr` / `five_year_peak_*_whr`
  period columns. `WHR_W2_PER_DAY` should ultimately be tuned by predictive
  backtest (see RESEARCH_RECOMMENDATIONS.md).
- New `tests/test_whr.py` (5 tests). Suite at 119 passing.

## 2026-05-14 - Peak-score rework: era/division normalization + opponent-quality priority

Addresses the consensus-deviation diagnosis (MODEL_ISSUES_AND_DIAGNOSIS.md
Issue 10). All corrections live in `ratings/peaks.py` + `ratings/constants.py`
and are deliberately conservative (gentle blends, not hard overrides).

- **Era / division normalization of window mu.** Before scoring, each
  appearance's rating is de-trended for its calendar-year mean and rescaled by
  its division's depth (with `zeta = 1 - exp(-N/50)` shrinkage), self-calibrated
  to the snapshot's global mean/std. Blended only `ERA_NORM_STRENGTH = 0.5` of
  the way toward the normalized value so it nudges era inflation and
  division-depth bias out without large rank swings. Fixes pre-2010 legends
  being crushed and light-division / women's greats being suppressed.
- **Opponent quality is the first-priority signal.** Peak opponent weight is
  now mildly convex (`PEAK_OPP_WEIGHT_EXPONENT = 1.25`) and title bouts carry a
  `PERIOD_TITLE_FIGHT_WEIGHT_MULT = 1.25` weight multiplier — a window of
  title-fight wins over champions outweighs a window of finishes over mid-rank
  opponents. Method of victory stays a minor signal.
- **Loss leverage eased.** Losses now carry `PERIOD_LOSS_APPEARANCE_WEIGHT =
  0.50` base weight vs `0.25` for wins/draws (was effectively ~1/9 the leverage
  of a marquee win).
- **Activity bonus** raw fight-count term cut (`PERIOD_ACTIVITY_BONUS_PER_FIGHT`
  1.5 -> 0.5) so it no longer rewards padding or punishes efficient short
  careers.
- **5-Yr gate** lowered 9 -> 8 (injury-shortened greats stay visible); the
  10-year sustained gate stays at 13 UFC fights.
- The 2-year `career_peak` surface stays discarded. `replacement_framework.py`
  remains dead code, superseded by the above.
- Tests updated for the new gate; `pytest` 114 passed. Snapshot `2026-05-13`,
  SQLite, and notebook regenerated.

## 2026-05-14 - Consistency pass: single canonical snapshot + cleanup

- **Snapshot drift reconciled.** The repo held three conflicting snapshots:
  `2026-05-12` (had odds + DataLab + FightMatrix staged, but stale ratings and
  no `ratings_history.parquet`) and `2026-05-13` (fresh full ratings, but no
  odds/external artifacts). `2026-05-13` is now the single canonical snapshot:
  the staged `odds_lines.parquet`, `datalab_*`, and `fightmatrix_*` artifacts
  were copied in, then `rate_snapshot`, `build_database`, and the notebook were
  re-run end to end. Performance sleeve's odds sub-factor is now active
  (6,562 ok-quality odds rows). `2026-05-12` and `2026-05-12-pre-consolidation`
  were removed (regenerable / superseded).
- **Redundant data removed.** Deleted the 277 MB `UFC-DataLab` checkout down to
  the 4 CSV exports the loader actually reads (`stats_processed_all_bouts.csv`,
  `merged_stats_n_scorecards.csv`, `raw_fighter_details.csv`,
  `SCORECARDS.csv`); deleted 3 unused sibling API repos
  (`fightmatrix-api-jpgninja`, `fight-matrix-api-valish`, `mma-api-valish`);
  deleted the deprecated jasonchanhku odds CSV. Removed build-tool cruft
  (`.uv-cache/`, empty `uv.lock` stub) and regenerable temp dirs
  (`.test_tmp/`, `pytest-tmp/`, `probe700/`, `__pycache__/`). Project footprint
  dropped from ~1 GB to ~610 MB (450 MB of which is `.venv`).
- **Verified end to end:** `pytest` 114 passed; `rate_snapshot` exit 0;
  `build_database` 26 tables / 102 indexes; notebook rebuilt.
- **Evaluation finding (see MODEL_ISSUES_AND_DIAGNOSIS.md Issue 10).** The live
  period-score model in `ratings/peaks.py` still ranks Kamaru Usman (#7) and
  Chris Weidman (#9) inside the sustained-peak top 10, while GSP is #15 and
  Demetrious Johnson is outside the top 30. The more sophisticated
  `ratings/replacement_framework.py` (era-depth shrinkage, division-depth
  correction, championship-adequacy caps) is **not wired into the engine** —
  it is dead code. Documented, not yet fixed.

## 2026-05-13 - Principled peak windows + shared opponent quality

- Career Peak is now a 2-year rolling window scored from the top 3
  opponent-quality appearances, not a single all-time max `mu` point.
- Sustained Peak is now a 10-year rolling window that qualifies with at least
  13 UFC fights, then scores the top 13 opponent-quality appearances in that
  window. If the window has more than 13 fights, lower-quality opponents do
  not dilute the score.
- 5-Yr Peak remains a diagnostic, now using at least 9 UFC fights and the top
  9 opponent-quality appearances.
- Peak opponent quality uses actual bout opponents and the shared monotonic
  quality signal used by the performance sleeve: pre-fight canonical mu,
  divisional rank, championship context, and P4P context.
- The performance sleeve now replaces the dominance/finish-speed/five-round
  triplet with `perf_factor_decisiveness` and adds
  `perf_factor_activity_loss` for post-layoff losses; UFC debuts are neutral.

## 2026-05-13 - Performance sleeve rebuild: tanh smoothing + rank-gated upset

- **Saturation eliminated.** The hard `[0.80, 1.20]` clamp on the performance
  weight was firing on 13.7% of winner appearances (with overshoots up to
  +0.58 in the raw product). Replaced the multiplicative-product-and-clamp
  combination with a tanh-smoothed mapping of an additive log-signal:
      performance_weight_winner = 1 + 0.20 * tanh(S / PERF_TANH_SCALE)
      performance_weight_loser  = 1 - 0.20 * tanh(S / PERF_TANH_SCALE)
  Under the new formula no winner row hits the cap on the 2026-05-12 snapshot;
  99th-percentile winner weight is 1.173, the maximum is 1.196.
- **Opponent-quality factors deduplicated via max.** Opponent mu strength,
  division-rank context, championship context, and P4P context all measure
  "how elite was the opponent". They no longer triple-count: only the
  strongest single signal contributes to the per-fight log-signal `S`. The
  individual `perf_factor_*` columns are retained in
  `performance_appearances.parquet` for audit transparency.
- **Rank-gated upset factor added.** `perf_factor_upset` fires only when
  `winner_rank - opponent_rank >= 6` (champion = rank 0, unranked = rank 16).
  A #3-vs-#4 fight (gap 1) no longer triggers an upset; an unranked
  challenger beating the champion does. Moneyline odds can confirm the
  upset for fights with sparse rank data, but only when the rank gate is
  already open. Upset factor fires on 4.9% of winner rows (down from
  continuous firing on every plus-money winner).
- **Loser-side performance sleeve activated.** Losers now carry the symmetric
  mirror weight driven by the same per-fight `S`. The legacy "loser-stays-at-
  1.0" rule masked anchor events like GSP losing to Matt Serra at UFC 69.
  The weight-class-down-loss amplifier remains a structural override (loss
  detracts more) and is not composed with the tanh damp.
- **Anchor calibration confirmed on the 2026-05-12 snapshot:**
  - Matt Serra def. GSP (UFC 69, 2007-04-07) → Serra winner weight 1.192,
    GSP loser weight 0.808 (matches the user's 0.80 floor anchor).
  - Strickland def. Adesanya (UFC 293, 2023-09-09) → Strickland winner
    weight 1.164, Adesanya loser weight 0.836 (Strickland was canonical
    rank #7 so the structural signal is lower than Serra-GSP).
- **New audit columns** in `performance_appearances.parquet`:
  `perf_factor_upset`, `perf_upset_rank_gap`, `perf_signal_S`,
  `perf_winner_signal_S`.
- Constants `PERF_OPPONENT_QUALITY_AMPLITUDE`, `PERF_UPSET_AMPLITUDE`,
  `PERF_UPSET_RANK_GAP_THRESHOLD`, `PERF_UPSET_RANK_GAP_SCALE`,
  `PERF_TANH_SCALE` added to `ratings/constants.py`. Legacy per-factor
  amplitudes retained as audit-only.
- Rebuilt `ratings_current.parquet`, all sleeve histories,
  `performance_appearances.parquet`, `analysis/notebook.ipynb`, and
  `data/ufc_rank_engine.sqlite` from the 2026-05-12 snapshot. Suspect-
  fighter cap-hit shares dropped from 50-83% to 0% across the board.
- Updated `MODEL_ISSUES_AND_DIAGNOSIS.md` (new Issue 8 with full diagnosis)
  and `RESEARCH_RECOMMENDATIONS.md` (new sections 9-12 for state-space
  dynamic aging, continuous decisiveness scoring, heavy-tailed upset
  handling, and hierarchical priors for cross-org imports).
- Test suite green at 99 tests (was 94 in the prior pass) — added
  rank-gated upset firing/non-firing tests, tanh saturation envelope test,
  symmetric winner/loser weight test, and draw-weight test.

## 2026-05-13 - Rank/champ/P4P/weight-class context + true Sustained Peak

- Performance sleeve now includes three explicit context sub-factors:
  `perf_factor_rank_context`, `perf_factor_championship`, and
  `perf_factor_p4p`.
- Added `perf_factor_weight_class`: moving up and winning receives a modest
  winner-side boost, while moving down and losing receives a modest loser-side
  update increase so the loss detracts more.
- Context is derived from pre-fight model state only: top-15 divisional rank,
  top-15 pound-for-pound rank, and title lineage inferred from prior UFC title
  fights. Current FightMatrix rankings remain comparison data and are not
  backfilled into historical fights.
- `performance_appearances.parquet` now exposes the audit fields behind those
  factors, including opponent pre-fight division/P4P ranks and inferred
  champion/interim champion flags, plus previous/current division fields for
  weight-class movement.
- `sustained_peak_mu_<stream>` is now a true 10-year opponent-weighted rolling
  peak for every stream. `five_year_peak_mu_<stream>` remains the shorter
  `5-Yr Peak` diagnostic.
- Default engine reporting and notebook controls lead with all-sleeves career
  peak and Sustained Peak; current `mu` remains persisted as debug state.
- Added analysis audit helpers for transparent inspection:
  `performance_factor_audit_table`, `integrity_factor_audit_table`, and
  `sleeve_factor_summary_table`.
- Rebuilt `ratings_current.parquet`, all sleeve histories,
  `performance_appearances.parquet`, `analysis/notebook.ipynb`, and
  `data/ufc_rank_engine.sqlite` from the 2026-05-12 snapshot.

## 2026-05-13 - Sleeve consolidation + mdabbert odds + 5-stream architecture

Architecture rewrite. The engine now emits **five** rating streams instead of
the prior sixteen:

- `canonical` (pristine, never sleeved)
- `method` (method-bonus base)
- `method_integrity` (PED + DQ + missed-weight damp)
- `method_performance` (quality + market residual reward)
- `method_integrity_performance` (both)

All per-fight sleeve weights are clamped to the symmetric envelope
`[SLEEVE_FACTOR_MIN, SLEEVE_FACTOR_MAX] = [0.80, 1.20]`. Individual sub-factor
amplitudes never exceed 0.20.

Peak metrics renamed and re-defined for both canonical and method:
- `career_peak_mu_<stream>` — full-career maximum mu.
- `sustained_peak_mu_<stream>` — best 5-year (was 10y) window, min 5
  qualifying fights, opponent-weighted (`(opp_pre_mu - 1500) / 200`,
  clipped to `[0, 2]`).

Sleeve consolidation:
- **Integrity sleeve** (was: PED-flip): per-fight multiplicative damp,
  PED at -20% (floor), DQ wins at -8%, missed-weight wins at -12%.
  Compose multiplicatively, clamp to `[0.80, 1.0]`.
- **Performance sleeve** (merged quality + odds): six sub-factors
  multiplied (dominance, finish speed, five-round, opponent strength,
  opponent streak, market residual), clamped to `[0.80, 1.20]`. Losers
  and draws keep weight 1.0.

Source/code changes:
- Added `ratings/integrity_adjustment.py`, `ratings/performance_adjustment.py`,
  `ratings/peaks.py`, `loaders/integrity_flags.py`.
- Deleted `ratings/quality_adjustment.py`, `ratings/odds_adjustment.py`,
  `symon_ufc_rank_engine_batch.py`, `loaders/odds_ingest_jasonchanhku.py`.
- `ratings/rate_snapshot.py` rewritten end to end.
- Missed-weight detection moved into `loaders/integrity_flags.py` and
  draws from Greco `details_text` + optional mdabbert weight-vs-class
  divergence.
- Aliases: `data/external/aliases/fighter_aliases.csv` (vendored from
  tiger-millionaire, MIT) now consumed by `project_helpers.normalize_name_key`.

Odds source rotation:
- Replaced jasonchanhku odds (no license; ~13.6% coverage, 2013-2017)
  with mdabbert Ultimate UFC Dataset (Apache-2.0; ~78% coverage,
  2010-2026). Pair-and-date join, source-tagged
  `odds_source = "mdabbert-ultimate-v1"`.
- New module: `loaders/odds_ingest_mdabbert.py`.

Notebook:
- Section L composer reduced from three sleeve checkboxes to two
  (integrity + performance). The scoring dropdown locks sleeves to off
  whenever the user picks "canonical" — canonical stays pristine.
- Fighter detail card surfaces career + sustained peak for both
  canonical and method streams plus all three sleeve-stream mus.

Tests:
- New: `test_integrity_adjustment.py`, `test_performance_adjustment.py`,
  `test_peaks.py`, `test_integrity_flags.py`, `test_odds_ingest_mdabbert.py`,
  `test_aliases.py`.
- Replaced: `test_viz_smoke.py`, `test_database_builder.py`,
  `test_odds_engine.py`.
- Removed: `test_quality_adjustment.py`, `test_ped_adjustment.py`,
  `test_odds_adjustment.py`, `test_odds_ingest_jasonchanhku.py`.

Backup: pre-consolidation snapshot copied to
`data/snapshots/2026-05-12-pre-consolidation/` for rollback.

## 2026-05-12 - Phase D: real-odds ingest live (jasonchanhku UFC archive)
- New module `loaders/odds_ingest_jasonchanhku.py` downloads the public
  github CSV (no LICENSE, treat as local-use only), parses ~1,312 UFC
  bouts of decimal odds, and matches each to a canonical `fight_url`
  using a normalized unordered fighter-pair join. Rematches are
  resolved to the earliest-date matching bout (jch dataset has no
  date column). The CSV is cached locally at
  `data/external/odds/UFC-MMA-Predictor/UFC_Fights.csv` and never
  committed to this project.
- Loosened `_RAW_SUM_MIN` in the odds quality flag from 1.0 to 0.85:
  jch is a best-of-market aggregate, so raw implied sums cluster
  around 1.007 (vig competed away by competition between books),
  not the 1.04–1.08 a single sportsbook's vig'd line would show.
  Anything below 0.85 is still flagged as `negative_vig`.
- Production end-to-end run on the 2026-05-12 snapshot:
    - canonical fights:        8,346
    - odds_lines rows total:   1,135
    - odds-covered fights:     1,134 (13.6% coverage; era ~2013–2017)
    - ratings_current rows:    2,507
    - ratings_history_odds:   16,692
    - odds_adjustment_dist:    2,262 rows (positive + negative cohorts)
    - SQLite tables:               23 (was 20 pre-odds)
    - SQLite indexes:              82
    - delta_mu_odds_adjusted   median +4.2, min -0.3, max +55.3
- The favorite-loss damping is visible in the delta_mu distribution
  being skewed positive — long-tenured top fighters (who tend to be
  favored most of the time) gain a few points because their occasional
  upset losses are forgiven 15% while their many expected wins are
  amplified up to 20%.
- 7 new ingest tests (4 pure-helper + 3 network-integration that skip
  if the github URL is unreachable). Whole suite green at 87 tests.

## 2026-05-12 - Phase B math correction: linear empirical min-max normalization
- Replaced the sign-aware ECDF (percentile-rank) mapping with a
  **linear empirical min-max normalization** of the signed residual.
  Both sides amplifying upsets above 1.0 was the wrong shape; the
  intended semantics is:
      positive residual (underdog overperformance) -> weight ABOVE 1.0
      negative residual (favorite underperformance) -> weight BELOW 1.0
  with the empirical max-positive and max-negative residuals in the
  snapshot serving as the normalization anchors.
- Constants in `ratings/constants.py` renamed accordingly:
      ODDS_WEIGHT_FLOOR / CEILING_POSITIVE / CEILING_NEGATIVE / POWER
        ->  ODDS_WEIGHT_POSITIVE_AMPLITUDE (default 0.20)
        ->  ODDS_WEIGHT_NEGATIVE_AMPLITUDE (default 0.15)
  The 20% / 15% numbers are *target amplitudes* the linear normalization
  reaches at the empirical extremes; the actual fight-level weight
  depends on each residual's position on the empirical residual line.
- Semantic flip from the previous (rejected) design: under the new
  formula, the favorite who loses the biggest upset of all time has
  their rating drop DAMPED by 15% (partial forgiveness — a bad night
  doesn't disprove the market read), rather than amplified.
- Engine-layer code is unchanged. The weighted Glicko-2 update path
  still consumes whatever per-result weights the appearance frame
  supplies; only the math that decides those weights moved.
- 27 new Phase A unit tests covering linear normalization, asymmetric
  amplitude, proportional scaling at the cohort midpoint, clamp
  behavior beyond cohort max, and empty-cohort fallback. Suite green
  at 80 tests.
- `odds_adjustment_distribution.parquet` schema column renamed
  `percentile` -> `normalized` (linear normalization value in [0, 1])
  to reflect the new math.

## 2026-05-12 - Odds-adjusted rating stream, Phase C (notebook UX + DB)
- `analysis/viz.py` gains four odds-aware helpers — `odds_coverage_summary`,
  `odds_adjustment_distribution_chart`, `odds_impact_chart`,
  `favorite_underdog_performance_table` — each degrades to a clean
  "unavailable" message instead of erroring when the snapshot has no
  odds artifact.
- New sleeve composer: `RATING_STREAMS`, `PEAK_VIEWS`, and
  `select_rating_column(ratings_current, stream, peak)` map a (stream,
  peak) selection to a concrete column in `ratings_current.parquet`.
  Returns `None` rather than KeyError'ing when a column is absent in
  the current snapshot.
- `analysis/build_notebook.py` adds two new sections to the regenerated
  notebook:
    - **K. Odds / Market adjustment** — coverage banner, residual
      distribution, biggest deltas, favorite/underdog table; hidden
      gracefully when odds data is unavailable.
    - **L. Rating-stream / sleeve composer** — interactive dropdowns
      (canonical / method / PED-adjusted / odds-adjusted, crossed with
      current / instant-peak / sustained-peak) that re-draw the top-N
      table against the selected column.
- `build_database.py` learns three new optional tables — `odds_lines`,
  `odds_adjustment_distribution`, `ratings_history_odds_adjusted` —
  with composite indexes on `(event_date, event_name)`,
  `(fighter_a, fighter_b)`, `market_favorite`, `market_underdog`, and
  `(fighter, event_date)`. Source-gap entry flips between
  `odds_source_not_ingested / pending` and
  `odds_source_ingested / loaded` based on artifact presence.
- 10 new tests covering the viz helpers, sleeve composer, and a
  synthetic-odds DB build. Suite green at 77 tests.

## 2026-05-12 - Odds-adjusted rating stream, Phase B (engine wiring)
- Added `_rate_weighted` helper and `WeightedRatingEngine` class in
  `ratings/glicko2_engine.py`. The vendored `_glicko2.py` is untouched
  per its "do not edit" header; the weighted variant lives entirely in
  the engine wrapper and applies a per-result weight `w_i` to each term
  of the Glicko-2 variance and difference accumulators.
- Regression test confirms: with every weight set to 1.0,
  `_rate_weighted` reproduces `Glicko2.rate()` to fp tolerance, and
  `WeightedRatingEngine` reproduces `RatingEngine`'s `mu_canonical`
  trajectory exactly across multiple events.
- `ratings/rate_snapshot.py` now runs a third (optional) pass whenever
  `data/snapshots/<date>/odds_lines.parquet` exists: builds fighter
  appearances, sign-aware empirical distribution, per-result weights,
  then a weighted engine over the full canonical fight set (weight 1.0
  for uncovered bouts). Emits `ratings_history_odds_adjusted.parquet`,
  `odds_adjustment_distribution.parquet`, and merges
  `mu_odds_adjusted / phi_odds_adjusted / sigma_odds_adjusted /
  delta_mu_odds_adjusted / rank_odds_adjusted /
  instant_peak_mu_odds_adjusted / sustained_peak_mu_odds_adjusted /
  odds_adjusted_rating_periods / last_event_date_odds_adjusted` into
  `ratings_current.parquet`.
- When no `odds_lines.parquet` is present (the current production
  state), the odds-adjusted columns and parquet artifacts are NOT
  added — `ratings_current` schema is identical to its Phase A state.
- 11 new tests covering scalar regression, engine regression, upset
  amplification, snapshot integration, and propagation through
  opponent ratings. Suite green at 67 tests.

## 2026-05-12 - Odds-adjusted rating stream, Phase A (scaffolding)
- Added optional market-odds adjustment scaffolding: pure American/decimal
  conversions, no-vig pair removal, sign-aware empirical residual
  distributions, and per-result update-weight mapping live in
  `loaders/odds_loader.py` and `ratings/odds_adjustment.py`. Weight
  tunables centralized in `ratings/constants.py` (`ODDS_WEIGHT_FLOOR`,
  `ODDS_WEIGHT_CEILING_POSITIVE`, `ODDS_WEIGHT_CEILING_NEGATIVE`,
  `ODDS_WEIGHT_POWER`).
- Mapping is **asymmetric**: positive residuals (underdog
  overperformance) get amplified up to +20%, negative residuals
  (favorite collapses) up to +15%; the most-expected outcomes damp to
  the 0.85 floor. Empirical percentile is computed within each sign
  cohort separately so the worst favorite collapse and biggest underdog
  upset both anchor their cohort's ceiling.
- Phase A adds no engine wiring, no parquet artifacts, and no schema
  changes to `canonical_fights` or `ratings_current`. Existing rating
  streams (`mu_canonical`, `mu_method`, `mu_ped_adjusted`) are unchanged.
- 43 new unit tests covering odds math and weight-assignment semantics;
  whole suite still green (56 tests).
- Odds source audit: no historical moneyline/decimal data present in any
  local source (Greco raw, DataLab staged, FightMatrix HTML cache, or
  sibling api_sources). `open_odds_a/open_odds_b` from mmadecoded remain
  pending. Plan for real ingestion is to scrape BestFightOdds.com (using
  `wrcarpenter`'s event-URL seed list) with OddsPortal as cross-check;
  `jasonchanhku/UFC-MMA-Predictor` (1,312 bouts, 2013–2017) is a starter
  cross-check fixture but neither sibling repo carries a LICENSE so none
  of their CSVs are redistributed in this project. See `SOURCE_MATRIX.md`
  for the full ingestion plan.

## 2026-05-12 - Database and notebook v2 audit
- Added `build_database.py` and built `data/ufc_rank_engine.sqlite` from the
  `2026-05-12` snapshot.
- SQLite now includes canonical UFC tables, ratings/dominance outputs,
  PED/exclusion audit tables, staged UFC-DataLab/FightMatrix tables, and
  metadata tables (`source_manifest`, `snapshot_manifest`, `table_row_counts`,
  `source_gaps`).
- Consolidated sustained peak constants in `ratings/constants.py`.
- Expanded `analysis/viz.py` and regenerated `analysis/notebook.ipynb` with
  Glicko vs FightMatrix, rank deltas, source coverage, PED impact, sustained
  peak, division strength, and DataLab scorecard insights.
- Cross-org/pre-UFC bouts remain staged only and are still not integrated into
  the headline UFC-only Glicko stream.

## 2026-05-12 - Ratings and dominance run
- Ratings history/current parquet files produced from the initial Greco snapshot.
- Dominance parquet files produced from significant-strike, submission-attempt,
  and control-time differentials.
- Added fight-level PED confirmation audit columns and
  `ped_confirmed_bouts.csv`; `ratings_current.parquet` now includes
  `mu_ped_adjusted`, `rank_ped_adjusted`, and `delta_mu_ped_adjusted`.
- Added project-local UFC-DataLab and FightMatrix staging outputs:
  `datalab_*.parquet`, `fightmatrix_rankings.parquet`, and summary JSON files.
- Sustained peak switched from single-period max rating to 10-year rolling mean
  with a 5-fight minimum; instant peak retained for context.
- Current top 5 by mu_canonical: Jon Jones, Ilia Topuria, Islam Makhachev,
  Shavkat Rakhmonov, Khabib Nurmagomedov.

## 2026-05-12 — Initial snapshot
- First build of the canonical fight bundle from the local Greco1899 CSVs
  (last refreshed upstream 2026-05-10 11:04).
- Sources used in that first pass: Greco only; DataLab/FightMatrix were staged later.
- Filters applied: UFC 28+ (2000-11-17 cutoff). UFC 1–27 dropped.
- Excluded bouts persisted to `_excluded_bouts.csv`.

(future snapshots: list new events, new fighters, biggest rating movers)

## 2026-05-13 - Refresh run
- Canonical snapshot rebuilt from Greco CSVs: events=743, fights=8346, rounds=39886, excluded=342.
- Ratings and dominance produced: fighters_rated=2507, fighter_event_rows=16692, events_processed=738.
- Streams: canonical (pristine) + method + method_integrity + method_performance + method_integrity_performance.
- Performance sleeve includes quality, market, rank context, championship context, and P4P context.
- Period metrics: 10-year and 5-year windows, opponent-weighted, result-aware, with all qualifying fights counted.
- Top 10 by sustained_peak_headline_mu_method_integrity_performance: Anderson Silva 2472.3; Daniel Cormier 2404.5; Jon Jones 2390.5; Alexander Volkanovski 2369.8; Israel Adesanya 2365.8; Islam Makhachev 2343.8; Kamaru Usman 2340.9; Jose Aldo 2307.0; Chris Weidman 2299.0; Max Holloway 2290.8
- Movers vs 2026-05-12-pre-consolidation by mu_canonical:
  - Up: Julia Polastri +0.0; Anthony Johnson +0.0; Ian Loveland +0.0; Cristiano Marcello +0.0; Alexandre Dantas +0.0; Jessin Ayari +0.0; Mark Eddiva +0.0; Joe Jordan +0.0; Josh Quinlan +0.0; Reese Andy +0.0
  - Down: Uros Medic -0.0; Ben Saunders -0.0; Ramazan Emeev -0.0; Anthony Rocco Martin -0.0; Kyle Noke -0.0; Erik Silva -0.0; Alessio Sakara -0.0; Felipe Olivieri -0.0; Patrick Cote -0.0; Tim Means -0.0

## 2026-06-23 - Refresh run
- Canonical snapshot rebuilt from Greco CSVs: events=748, fights=8402, rounds=40124, excluded=343.
- Ratings and dominance produced: fighters_rated=2524, fighter_event_rows=16804, events_processed=743.
- Streams: wl (canonical) + method_rating + method_clean + method_perf + method_full + whr_rating + whr_clean + whr_perf + whr_full.
- Performance sleeve includes quality, market, rank context, championship context, and P4P context.
- Period metrics: 10-year and 5-year windows, opponent-weighted, result-aware, with all qualifying fights counted.
- Top 10 by Legacy: Jon Jones 2010.6; Georges St-Pierre 1998.5; Amanda Nunes 1981.4; Anderson Silva 1952.1; Demetrious Johnson 1947.1; Islam Makhachev 1934.6; Valentina Shevchenko 1927.9; Alexander Volkanovski 1925.0; Daniel Cormier 1911.3; Jose Aldo 1909.0
- Movers vs 2026-05-13 by mu_canonical:
  - Up: Nicolle Caliari +199.4; Mitch Raposo +172.1; Kai Asakura +145.5; Kevin Borjas +145.3; Ivan Erslan +126.1; Benardo Sopaj +116.4; Tom Nolan +110.1; Gaston Bolanos +103.4; Luis Gurule +101.5; Alice Ardelean +86.6
  - Down: Andre Lima -202.4; Daniel Barez -143.1; Allan Nascimento -137.1; Tuco Tokkos -133.5; Shauna Bannon -132.9; Jacqueline Cavalcanti -108.8; Malcolm Wellmaker -105.4; Cameron Smotherman -103.2; Michael Aswell Jr. -101.9; Daniel Santos -92.9

## 2026-06-23 - Notebook chart expansion

Implemented all 12 ideas in `_archive/20260901-lean-pass/analysis/CHART_PLAN.md`. The dashboard grows from
14 to 23 code cells (22 markdown). New `analysis/viz.py` builders:
`striking_profile_chart`, `dominance_leaderboard_chart`, `snapshot_movers_chart`,
`inactivity_table`, `integrity_ledger_table`, `integrity_impact_chart`,
`legacy_vs_prime_scatter`, `method_mix_timeline_chart`, `title_lineage_chart`.

- New sections: Most Dominant, Legacy vs Prime, Since Last Snapshot, Ring Rust,
  Title Lineage, Market vs Model, Model vs Consensus (FightMatrix), Model
  Accuracy (calibration), Integrity Ledger. Weight Classes gained Division
  parity (entropy) + How fights end (method mix); Tale of the Tape gained the
  striking fingerprint for each fighter.
- Wired the previously-unused `calibration_residuals_chart`,
  `division_entropy_chart`, odds (`favorite_underdog`/`odds_impact`/
  `odds_adjustment_distribution`), and `glicko_fightmatrix_scatter`/
  `rank_delta_table` helpers into live sections.
- `integrity_appearances` added to `viz.TABLE_KEY_MAP` so `load_snapshot`
  exposes it. New sections subscribe to the Control Room (lens/time/division/
  top_n/min_fights) so they re-rank with the rest of the dashboard.
- Fixed `tests/test_viz_smoke.py` (collection-broken since the 2026-05-28
  stream consolidation): `ped_impact_chart` -> `integrity_impact_chart`, dropped
  the removed `integrity_factor_audit_table`, and realigned the stream/lens
  assertions to the 3-stream API. Added `tests/test_chart_additions.py` and
  new-section assertions to `tests/test_notebook_dashboard.py`. Full suite: 169 pass.

## 2026-08-13 - Refresh run
- Canonical snapshot rebuilt from Greco CSVs: events=754, fights=8479, rounds=40440, excluded=343.
- Ratings and dominance produced: fighters_rated=2554, fighter_event_rows=16958, events_processed=749.
- Streams: wl (canonical) + method_rating + method_clean + method_perf + method_full + whr_rating + whr_clean + whr_perf + whr_full.
- Performance sleeve includes quality, market, rank context, championship context, and P4P context.
- Period metrics: 10-year and 5-year windows, opponent-weighted, result-aware, with all qualifying fights counted.
- Top 10 by Legacy: Jon Jones 2027.1; Amanda Nunes 2002.9; Georges St-Pierre 1987.3; Islam Makhachev 1972.7; Alexander Volkanovski 1960.9; Valentina Shevchenko 1958.2; Demetrious Johnson 1950.3; Alex Pereira 1942.5; Daniel Cormier 1929.4; Anderson Silva 1926.8
- Movers vs 2026-06-23 by mu_canonical:
  - Up: Jean-Paul Lebosnoyani +176.3; Matheus Camilo +174.0; Tofiq Musayev +154.7; Felipe Franco +146.4; Diyar Nurgozhay +142.7; Ryan Gandra +140.9; Yadier del Valle +139.3; Axel Sola +135.4; Rizvan Kuniev +133.2; Tommy McMillen +131.1
  - Down: Javier Reyes -169.2; Seokhyeon Ko -145.5; Mark Vologdin -129.9; Tyrell Fortune -128.3; Bruno Lopes -119.6; Alberto Montes -119.2; Saygid Izagakhmaev -111.8; Louie Sutherland -101.4; Kai Kamaka III -100.8; Alvin Hines -95.5

## 2026-08-13 - Strategic ranking and notebook overhaul

- Public notebook default changed from the forward-filter board to men's
  **All-time + Prime**, top 30. Public labels are now Wins / Skill peak /
  All-time; Skill peak correctly uses the integrity+performance stream.
- Added the current FightMatrix all-time absolute table as a diagnostic
  artifact and a reactive dumbbell sanity-check chart. It is not rating input.
- Era-premium ablation over strengths 0/0.25/0.5/0.75/1.0 found Spearman
  agreement 0.73/0.74/0.74/0.72/0.60 against matched FightMatrix all-time
  ranks. `WHR_ERA_PREMIUM_STRENGTH` changed from 1.0 to 0.25.
- New All-time Prime men's top 10: Jon Jones; Georges St-Pierre; Islam
  Makhachev; Anderson Silva; Demetrious Johnson; Alexander Volkanovski;
  Daniel Cormier; Alex Pereira; Jose Aldo; Kamaru Usman.
- Removed the scale-invalid `vs Wins` leaderboard delta, moved model tuning
  below the audit trail, and made its scratch snapshot project-local under
  ignored `data/model_tuning/`.

## 2026-10-24 - Refresh run

- Added 27 UFC bouts: 13 from Buckley vs. Malott (October 17) and all 14 from UFC 333: Volkanovski vs. Evloev (October 24), including both title fights and round statistics. All 8,592 prior canonical UFC bouts are unchanged.
- Greco commit `3e2f3db5751c14b5d4ea52e41921982ca23b9b23` supplies data through October 17; the existing live UFCStats scraper supplies UFC 333. URLs and CSV hashes are in `data/snapshots/2026-10-24/source.json`.
- Sherdog and Fight Matrix use the existing caches; this refresh does not claim current non-UFC event coverage. The versioned Sherdog birth-date extract now includes additional cached profiles, bringing dates used in the fit from 6,104 to 6,205.
- Published model settings are unchanged. Rebuilt All-time, Prime, Current, women's and weight-class boards, the notebook, and the site.
- Canonical snapshot rebuilt from Greco CSVs: events=764, fights=8619, rounds=41162, excluded=343.
- Combined model fight table written for scope majors,pre_unified: rows=82262, model_bouts=81643.
- Ratings and dominance produced: fighters_rated=34150, fighter_event_rows=163286, events_processed=6202.
- Career coverage: 1,827/1,840 eligible fighters (99.3%) have whole-career rows merged; median recorded pre-UFC bouts 11 merged vs 0 unmerged. Run build_sherdog_careers.py if the share is low.
- Streams: canonical binary Glicko-2 comparison + method-aware WHR smoother; binary WHR remains a research comparison.
- Public scores: Public Legacy Score (the core board) and fixed 10-year Prime. Career Skill Mass is the skill diagnostic underneath the board; FightMatrix and the public anchor lists are sanity checks for top-100 outliers, never tuning targets.
- Audit layers (integrity, dominance, odds, opponent context) do not enter the rating likelihood.
- Top 10 by Public Legacy Score: Jon Jones 1813.7; Georges St-Pierre 1563.5; Islam Makhachev 1559.8; Alexander Volkanovski 1406.2; Anderson Silva 1384.4; Jose Aldo 1364.0; Daniel Cormier 1348.0; Demetrious Johnson 1328.9; Stipe Miocic 1214.4; Dominick Cruz 1208.4
- Movers vs 2026-10-14 by mu_canonical:
  - Up: Steven Koslow +341.4; Kody Steele +204.8; Nick Galanti +84.0; Colby Thicknesse +54.7; Abdul Rakhman Yakhyaev +49.7; Lone'er Kavanagh +48.5; Chelsea Chandler +42.8; Jasmine Jasudavicius +39.2; SuYoung You +39.0; Marc-Andre Barriault +37.5
  - Down: Asaf Chopurov -165.2; Louis Jourdain -135.5; Cody Chovancek -124.4; Losene Keita -76.3; Noah Gugnon -74.8; Julien Leblanc -62.8; Chad Anheliger -55.1; Jhonata Diniz -51.5; Erin Blanchfield -48.4; Melissa Croden -45.9

## 2026-12-21 - Refresh run
- Canonical snapshot rebuilt from Greco CSVs: events=770, fights=8696, rounds=41564, excluded=352.
- Staged 83,130 rows across pre_unified,majors,fightmatrix. The published model rated 81,720 bouts.
- UFC results include 77 new bouts across six cards through December 12. Other sources retain October inputs.
- Ratings and dominance produced: fighters_rated=34160, fighter_event_rows=163440, events_processed=28857.
- Career coverage: 1,830/1,850 eligible fighters (98.9%) have whole-career rows merged; median recorded pre-UFC bouts 11 merged vs 0 unmerged. Run build_sherdog_careers.py if the share is low.
- Streams: canonical binary Glicko-2 comparison + method-aware WHR smoother; binary WHR remains a research comparison.
- Public scores: Public Legacy Score (the core board) and fixed 10-year Prime. Career Skill Mass is the skill diagnostic underneath the board; FightMatrix and the public anchor lists are sanity checks for top-100 outliers, never tuning targets.
- Audit layers (integrity, dominance, odds, opponent context) do not enter the rating likelihood.
- Top 10 by Public Legacy Score: Jon Jones 1822.8; Georges St-Pierre 1565.5; Islam Makhachev 1546.7; Alexander Volkanovski 1403.9; Anderson Silva 1386.4; Jose Aldo 1361.2; Daniel Cormier 1351.3; Demetrious Johnson 1350.4; Stipe Miocic 1222.7; Dominick Cruz 1208.4
- Movers vs 2026-10-24 by mu_canonical:
  - Up: Tahir Abdullayev +354.1; Ollie Schmid +324.5; Jose Souza +223.8; Dom Mar Fan +220.4; Dakota Hope +213.2; Lucas Fernando +154.3; Cody Haddon +137.9; Rodrigo Sezinando +132.1; Juan Diaz +118.3; Murtazali Magomedov +103.0
  - Down: Keiichiro Nakamura -228.5; Carlos Calderon -177.5; Aleksandre Topuria -153.0; Theodor Berggren -123.4; Shanelle Dyer -110.3; Islam Dulatov -108.9; Jonny Parsons -107.1; Nilson Rojas -101.9; Nick Klein -101.9; Mantas Kondratavicius -101.3
