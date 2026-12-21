# MMA Career Rankings

Interactive site: <https://symonyeal.github.io/MMA-Career-Rankings/>

## Problem

- Rank fighters by their whole career (All-time), their best ten years (Prime) and their recent form
  (Current), for men and women.
- All-time and Prime rankings cover the UFC, PRIDE, WEC, Strikeforce, Affliction, Bellator and RIZIN.
  The rating uses recorded professional fights from all promotions and the regional circuit.
- Current and weight-class boards cover UFC fighters.

## Methods

### Rating

- **Whole-History Rating** (after Coulom, 2008). A one-pass rating like Elo never goes back; here a win
  counts for more when the beaten opponent later becomes a champion. Fitting all careers together also
  keeps fighters from different decades on one scale.
- **Solver**: not Coulom's exact fit. It takes one Newton step per fighter per pass, clipped to 1.5 on
  the natural scale, runs a fixed 50 passes, and re-centres the mean rating after each pass.
  `rating_run.json` records the order of magnitude of the largest rating change in the last pass.
- **Neutral starting bout**: without it a fighter at 2-0 has no upper limit and can top the board. With it
  an unbeaten record has to keep growing against real opposition to climb.
- **Graded results**: a knockout says more about who was better than a split decision does.
- **Contender line for each year**: the rating scale drifts upward over time, so each year is measured
  against that year's contenders. A 2007 win and a 2023 win then compare fairly.
- **Win probability raised to a power**: a long run of borderline wins cannot outscore a few elite ones.
  The third power was chosen after tests of powers from 1 to 6.
- **Promotion weights, pulled toward average**: keeping promotion out of the rating lets results decide
  how strong each pool was. The weight then accounts for depth of competition, and pulling thin evidence
  toward the average stops a handful of labelled fights from deciding a whole career.
- **Best ten-year window**: measures a peak without punishing a fighter for a long career before or after it.

### Rules

- Weight classes are separate pools. Career division is where a fighter competed most; current division
  changes only after a UFC title win. Men and women remain separate.
- Each year is measured against its division's top ten percent, roughly the fifth-best fighter. Classes
  with fewer than 30 fighter-years use the sport-wide line.
- The fight rating ignores promotion. Exposure is applied later: UFC `1.00`, PRIDE `0.95`, Affliction
  `0.90`, WEC and Strikeforce `0.88`, Bellator `0.65`, and PFL, RIZIN, ONE and DREAM `0.60`. Thin
  evidence shrinks toward the average.
- Result values: a knockout or submission `1.00`, a unanimous decision `0.95`, a split or majority
  decision `0.90`, a disqualification `0.85`, and a draw `0.50` for each fighter. No-contests are excluded.
- Careers are fitted together, so later results can revalue earlier fights. Ratings sit around 1,500, and
  a neutral virtual bout checks tiny unbeaten records.
- Duplicate fights are removed and whole careers are required.

### Score

```text
All-time = 1,000 × (30% √title + 17.5% √skill + 52.5% √résumé)
```

Each part is divided by the average of its own top 100, then square-rooted, before
weighting. A part of 1.0 still means "as much as a typical top-100 career", but
doubling a part adds only about 41%, so a career is paid for breadth across the
three parts more than for an extreme in one.

| Part | Weight | What it measures | Exact rule |
| --- | ---: | --- | --- |
| Title | 30% | Title fights won, valued by who was beaten | Each title win is worth `q⁴`, where `q` is the chance the opponent beats a contender-level fighter, using the opponent's rating going in against that division's contender level that year. A major-promotion title win is worth at least `0.05`. |
| Résumé | 52.5% | Wins over contenders, valued by how strong they were | Counts a win over an opponent rated at least 1,750 going in, with eight or more UFC bouts. Each is worth `q³` against 1,750: `0.13` just over the line, `0.26` at 100 points above, `0.61` at 300 above. At most `1.0` per calendar year. |
| Skill | 17.5% | How far the fighter's own rating stood above contender level | For every year with a fight: the fighter's average rating that year minus the division's contender level that year (about its fifth-best fighter). Years below the line add almost nothing; years above add the excess. Summed over the career. |

The rating behind all three is one model of every recorded fight, so beating a
fighter counts more the better that fighter proved to be. Skill and résumé are
then multiplied by the promotion exposure above, between 0.20 and 1.00. An
opponent returning from a long absence is marked down 90 points per excess
layoff, up to four. Because `q³` rises steeply, one win over an opponent 300
points above the line is worth about five wins over borderline contenders.

All-time and Prime read every rating against its own year's contender line. The
model's scale drifts upward over time: on this fit the 60th-best man stood at
1,834 in 2007 and 1,918 in 2023, so without this era adjustment a 2023 win
would be priced on a scale about 85 points higher than a 2007 win. Current,
whose fighters are all contemporaries, reads the unadjusted ratings.

**The score is a points total, not a ratio.** Jon Jones's 1,823 against Georges
St-Pierre's 1,566 does not mean Jones was 16% better. It means his three parts
add up to more points: title 621 against 483, résumé 819 against 780, skill 383
against 303. Most of the résumé gap is two elite wins: Daniel Cormier at 334
points above the line and Ciryl Gane at 276, where St-Pierre's best was Sean
Sherk at 188. For who was better at their best, read Prime: 2,195 against
2,110, an 85-point edge, which the rating turns into about a 62% chance of
winning.

Prime takes the ten-year stretch with the most wins over contenders, using the
same contender rule as the résumé, and needs four. It ranks by those wins times
the stretch's average rating above the lowest qualifying average. Current uses
the All-time formula over the last 18 months: title wins and contender wins in
that window, plus the latest rating above 1,750, capped at the best opponent the
fighter has ever beaten so an unbeaten run against weak opposition cannot keep
climbing. It needs 13 rated appearances, eight UFC bouts and a UFC bout within
18 months. Integrity deductions never alter a published board.

Each weight class has its own board, and it is UFC only: the All-time score counted
only from the title wins, contender wins and career years earned in UFC bouts in
that class. All-time and Prime count every promotion; the class boards and Current
count the UFC. What a fighter earned outside the UFC stays in their All-time score
but in no class, so their class scores add up to their All-time score less that
remainder. A champion in two classes is ranked in both.

## Published rankings

The full boards are in [Published MMA Rankings](RANKINGS.md) and on the
[interactive site](https://symonyeal.github.io/MMA-Career-Rankings/). The men's
headline boards are repeated below; RANKINGS.md adds the three women's boards and
the weight-class boards. These blocks are generated: edit the generator in `src/`, not the tables.

<!-- PUBLICATION:RELEASE:BEGIN -->

| Release fact | Value |
| --- | ---: |
| Dataset | 2026-12-21 |
| Data through | 2026-12-12 |
| Included records | UFC, early UFC and major-promotion careers |
| All-time basis | All-time career score |
| Rated fights | 81,720 |
| Rated fighters | 34,160 |
| Available fight records | 83,130 |
| Whole-career coverage | 1,830 of 1,850 eligible fighters (98.9%) |
| Prime contender threshold | 1,750 — reached by 25.2% of established fighters |
| Prime qualifiers | 103 men; 7 women |

<!-- PUBLICATION:RELEASE:END -->

### All-time, men, top 100

**Prime** and **Prime rank** come from the Prime board below, and **Elite
wins** is the evidence behind that rank. A blank rank means the fighter did not
qualify.

<!-- BOARD:TOP100:BEGIN -->

| # | Fighter | Division | Score | Prime | Prime rank | Elite wins |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 1 | Jon Jones | Light Heavyweight | 1822.8 | 2195 | 1 | 11 |
| 2 | Georges St-Pierre | Welterweight | 1565.5 | 2110 | 2 | 12 |
| 3 | Islam Makhachev | Lightweight | 1546.7 | 2156 | 6 | 7 |
| 4 | Alexander Volkanovski | Featherweight | 1403.9 | 2031 | 5 | 10 |
| 5 | Anderson Silva | Middleweight | 1386.4 | 1954 | 3 | 14 |
| 6 | Jose Aldo | Featherweight | 1361.2 | 1913 | 12 | 9 |
| 7 | Daniel Cormier | Light Heavyweight | 1351.3 | 2055 | 7 | 8 |
| 8 | Demetrious Johnson | Flyweight | 1350.4 | 1951 | 25 | 6 |
| 9 | Stipe Miocic | Heavyweight | 1222.7 | 1951 | 26 | 6 |
| 10 | Dominick Cruz | Bantamweight | 1208.4 | 1933 | 43 | 5 |
| 11 | Fedor Emelianenko | Heavyweight | 1194.7 | 2084 | 4 | 9 |
| 12 | Francis Ngannou | Heavyweight | 1149.4 | 1994 | 19 | 6 |
| 13 | Matt Hughes | Welterweight | 1143.9 | 1975 | 54 | 4 |
| 14 | Lyoto Machida | Light Heavyweight | 1135.5 | 2011 | 10 | 7 |
| 15 | Randy Couture | Heavyweight | 1098.8 | 1878 | 16 | 9 |
| 16 | Ilia Topuria | Featherweight | 1070.1 | 2073 | 30 | 4 |
| 17 | Khabib Nurmagomedov | Lightweight | 1068.3 | 2131 | 23 | 4 |
| 18 | Max Holloway | Featherweight | 1054.6 | 1918 | 11 | 9 |
| 19 | BJ Penn | Lightweight | 1054.6 | 1887 | 14 | 9 |
| 20 | Chuck Liddell | Light Heavyweight | 1047.8 | 1882 | 15 | 9 |
| 21 | Israel Adesanya | Middleweight | 1044.5 | 1853 | 40 | 7 |
| 22 | Tito Ortiz | Light Heavyweight | 1031.8 | 1868 | 47 | 6 |
| 23 | Benson Henderson | Lightweight | 1005.4 | 1851 | 42 | 7 |
| 24 | Dan Henderson | Middleweight | 1000.2 | 1945 | 17 | 7 |
| 25 | Frankie Edgar | Lightweight | 990.9 | 1909 | 9 | 10 |
| 26 | Cain Velasquez | Heavyweight | 972.5 | 1962 | 21 | 6 |
| 27 | Alex Pereira | Light Heavyweight | 965.0 | 1938 | 20 | 7 |
| 28 | Antonio Rodrigo Nogueira | Heavyweight | 964.9 | 2041 | 8 | 7 |
| 29 | Mauricio Rua | Light Heavyweight | 956.0 | 1854 | 38 | 7 |
| 30 | Ciryl Gane | Heavyweight | 938.7 | 2033 | 41 | 4 |
| 31 | Justin Gaethje | Lightweight | 938.1 | 1954 | 57 | 4 |
| 32 | Junior Dos Santos | Heavyweight | 935.9 | 1908 | 32 | 6 |
| 33 | Petr Yan | Bantamweight | 934.1 | 1919 | 65 | 4 |
| 34 | Sean Strickland | Middleweight | 923.2 | 1875 | 22 | 8 |
| 35 | Merab Dvalishvili | Bantamweight | 921.6 | 1923 | 46 | 5 |
| 36 | Aljamain Sterling | Bantamweight | 920.6 | 1867 | 62 | 5 |
| 37 | Dricus Du Plessis | Middleweight | 913.0 | 1999 | 18 | 6 |
| 38 | Chris Weidman | Middleweight | 907.7 | 1853 | 39 | 7 |
| 39 | Wanderlei Silva | Light Heavyweight | 891.7 | 1891 | 70 | 4 |
| 40 | Kamaru Usman | Welterweight | 879.7 | 1923 | 28 | 6 |
| 41 | Charles Oliveira | Lightweight | 852.7 | 1896 | 37 | 6 |
| 42 | Vitor Belfort | Middleweight | 848.1 | 1812 | 72 | 5 |
| 43 | Khamzat Chimaev | Middleweight | 847.8 | 2045 | 36 | 4 |
| 44 | Sean Sherk | Lightweight | 839.6 | 1984 | 13 | 7 |
| 45 | Henry Cejudo | Flyweight | 833.0 | 1833 | 77 | 4 |
| 46 | Patricio Freire | Featherweight | 824.7 | 1907 |  | 3 |
| 47 | Rashad Evans | Light Heavyweight | 819.7 | 1873 | 31 | 7 |
| 48 | Gegard Mousasi | Middleweight | 815.8 | 1918 | 48 | 5 |
| 49 | Anthony Pettis | Lightweight | 815.8 | 1755 | 86 | 5 |
| 50 | Ryan Bader | Light Heavyweight | 815.6 | 1905 | 52 | 5 |
| 51 | Fabricio Werdum | Heavyweight | 813.5 | 1907 | 34 | 6 |
| 52 | Dustin Poirier | Lightweight | 811.4 | 1893 | 69 | 4 |
| 53 | Rich Franklin | Middleweight | 807.8 | 1908 | 33 | 6 |
| 54 | Conor McGregor | Featherweight | 804.2 | 1804 | 84 | 4 |
| 55 | Vadim Nemkov | Light Heavyweight | 800.1 | 2022 | 24 | 5 |
| 56 | Mark Coleman | Heavyweight | 798.9 | 1873 |  | 3 |
| 57 | Mirko Filipovic | Heavyweight | 794.3 | 1864 | 63 | 5 |
| 58 | Quinton Jackson | Light Heavyweight | 783.3 | 1873 | 60 | 5 |
| 59 | Josh Barnett | Heavyweight | 753.5 | 1993 | 51 | 4 |
| 60 | Andrei Arlovski | Heavyweight | 747.3 | 1811 | 73 | 5 |
| 61 | Eddie Alvarez | Lightweight | 745.2 | 1725 | 96 | 4 |
| 62 | Joshua Van | Flyweight | 744.0 | 1948 |  | 3 |
| 63 | Luke Rockhold | Middleweight | 732.6 | 1841 | 67 | 5 |
| 64 | Sean O'Malley | Bantamweight | 729.8 | 1908 | 66 | 4 |
| 65 | Jake Shields | Welterweight | 725.4 | 1833 | 35 | 8 |
| 66 | Phil Davis | Light Heavyweight | 720.8 | 1935 | 61 | 4 |
| 67 | Matt Serra | Welterweight | 713.1 | 1765 |  | 3 |
| 68 | Jens Pulver | Lightweight | 705.4 | 1714 | 94 | 5 |
| 69 | Forrest Griffin | Light Heavyweight | 688.3 | 1850 | 55 | 6 |
| 70 | Tim Sylvia | Heavyweight | 684.4 | 1855 |  | 3 |
| 71 | Deiveson Figueiredo | Flyweight | 684.1 | 1775 | 89 | 4 |
| 72 | Tyron Woodley | Welterweight | 682.5 | 1765 | 91 | 4 |
| 73 | Robert Whittaker | Middleweight | 672.5 | 1841 | 56 | 6 |
| 74 | Carlos Condit | Welterweight | 667.4 | 1704 | 100 | 4 |
| 75 | Kevin Randleman | Heavyweight | 665.1 | 1703 | 101 | 4 |
| 76 | Tom Aspinall | Heavyweight | 657.4 | 1885 |  | 3 |
| 77 | Ricardo Arona |  | 654.4 | 1924 | 45 | 5 |
| 78 | Renan Barao | Bantamweight | 649.6 | 1617 |  | 3 |
| 79 | Demian Maia | Welterweight | 645.3 | 1847 | 27 | 8 |
| 80 | Urijah Faber | Bantamweight | 641.8 | 1799 |  | 3 |
| 81 | Frank Mir | Heavyweight | 638.4 | 1757 | 92 | 4 |
| 82 | Rafael Dos Anjos | Lightweight | 633.9 | 1725 | 93 | 5 |
| 83 | Frank Shamrock | Light Heavyweight | 630.6 | 1781 |  | 2 |
| 84 | TJ Dillashaw | Bantamweight | 624.0 | 1801 |  | 3 |
| 85 | Leon Edwards | Welterweight | 619.5 | 1800 |  | 2 |
| 86 | Anthony Johnson | Light Heavyweight | 616.5 | 1921 | 29 | 6 |
| 87 | Kazushi Sakuraba | Welterweight | 616.3 | 1778 |  | 3 |
| 88 | Jan Blachowicz | Light Heavyweight | 611.8 | 1755 |  | 3 |
| 89 | Pedro Rizzo | Heavyweight | 600.7 | 1833 | 76 | 4 |
| 90 | Robbie Lawler | Welterweight | 598.3 | 1671 |  | 3 |
| 91 | Diego Sanchez | Welterweight | 594.0 | 1806 | 83 | 4 |
| 92 | Magomed Ankalaev | Light Heavyweight | 590.5 | 1934 |  | 2 |
| 93 | Rogerio Nogueira | Light Heavyweight | 586.8 | 1862 | 64 | 5 |
| 94 | Alistair Overeem | Heavyweight | 580.1 | 1780 | 88 | 4 |
| 95 | Mike Brown | Featherweight | 579.6 | 1682 |  | 2 |
| 96 | Jeremy Horn | Middleweight | 577.9 | 1874 | 44 | 6 |
| 97 | Movsar Evloev | Featherweight | 576.2 | 1993 | 50 | 4 |
| 98 | Kyoji Horiguchi | Bantamweight | 576.2 | 1881 |  | 3 |
| 99 | Johny Hendricks | Welterweight | 573.8 | 1777 | 79 | 5 |
| 100 | Alexander Volkov | Heavyweight | 573.7 | 1873 | 59 | 5 |

<!-- BOARD:TOP100:END -->

### Prime, elite-tested, men, top 50

The table prints both inputs, not the internal ordering index.

<!-- BOARD:ELITEPRIME50:BEGIN -->

| # | Fighter | Division | Prime | Elite wins |
| ---: | --- | --- | ---: | ---: |
| 1 | Jon Jones | Light Heavyweight | 2195 | 11 |
| 2 | Georges St-Pierre | Welterweight | 2110 | 12 |
| 3 | Anderson Silva | Middleweight | 1954 | 14 |
| 4 | Fedor Emelianenko | Heavyweight | 2084 | 9 |
| 5 | Alexander Volkanovski | Featherweight | 2031 | 10 |
| 6 | Islam Makhachev | Lightweight | 2156 | 7 |
| 7 | Daniel Cormier | Light Heavyweight | 2055 | 8 |
| 8 | Antonio Rodrigo Nogueira | Heavyweight | 2041 | 7 |
| 9 | Frankie Edgar | Lightweight | 1909 | 10 |
| 10 | Lyoto Machida | Light Heavyweight | 2011 | 7 |
| 11 | Max Holloway | Featherweight | 1918 | 9 |
| 12 | Jose Aldo | Featherweight | 1913 | 9 |
| 13 | Sean Sherk | Lightweight | 1984 | 7 |
| 14 | BJ Penn | Lightweight | 1887 | 9 |
| 15 | Chuck Liddell | Light Heavyweight | 1882 | 9 |
| 16 | Randy Couture | Heavyweight | 1878 | 9 |
| 17 | Dan Henderson | Middleweight | 1945 | 7 |
| 18 | Dricus Du Plessis | Middleweight | 1999 | 6 |
| 19 | Francis Ngannou | Heavyweight | 1994 | 6 |
| 20 | Alex Pereira | Light Heavyweight | 1938 | 7 |
| 21 | Cain Velasquez | Heavyweight | 1962 | 6 |
| 22 | Sean Strickland | Middleweight | 1875 | 8 |
| 23 | Khabib Nurmagomedov | Lightweight | 2131 | 4 |
| 24 | Vadim Nemkov | Light Heavyweight | 2022 | 5 |
| 25 | Demetrious Johnson | Flyweight | 1951 | 6 |
| 26 | Stipe Miocic | Heavyweight | 1951 | 6 |
| 27 | Demian Maia | Welterweight | 1847 | 8 |
| 28 | Kamaru Usman | Welterweight | 1923 | 6 |
| 29 | Anthony Johnson | Light Heavyweight | 1921 | 6 |
| 30 | Ilia Topuria | Featherweight | 2073 | 4 |
| 31 | Rashad Evans | Light Heavyweight | 1873 | 7 |
| 32 | Junior Dos Santos | Heavyweight | 1908 | 6 |
| 33 | Rich Franklin | Middleweight | 1908 | 6 |
| 34 | Fabricio Werdum | Heavyweight | 1907 | 6 |
| 35 | Jake Shields | Welterweight | 1833 | 8 |
| 36 | Khamzat Chimaev | Middleweight | 2045 | 4 |
| 37 | Charles Oliveira | Lightweight | 1896 | 6 |
| 38 | Mauricio Rua | Light Heavyweight | 1854 | 7 |
| 39 | Chris Weidman | Middleweight | 1853 | 7 |
| 40 | Israel Adesanya | Middleweight | 1853 | 7 |
| 41 | Ciryl Gane | Heavyweight | 2033 | 4 |
| 42 | Benson Henderson | Lightweight | 1851 | 7 |
| 43 | Dominick Cruz | Bantamweight | 1933 | 5 |
| 44 | Jeremy Horn | Middleweight | 1874 | 6 |
| 45 | Ricardo Arona |  | 1924 | 5 |
| 46 | Merab Dvalishvili | Bantamweight | 1923 | 5 |
| 47 | Tito Ortiz | Light Heavyweight | 1868 | 6 |
| 48 | Gegard Mousasi | Middleweight | 1918 | 5 |
| 49 | Curtis Blaydes | Heavyweight | 1866 | 6 |
| 50 | Movsar Evloev | Featherweight | 1993 | 4 |

<!-- BOARD:ELITEPRIME50:END -->

### Current, men, top 30

<!-- BOARD:CURRENT30:BEGIN -->

| # | Fighter | Division | Score | Title wins | Contender wins | UFC bouts | Last UFC bout |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Islam Makhachev | Welterweight | 1892 | 2 | 2 | 19 | 2026-08-15 |
| 2 | Justin Gaethje | Lightweight | 1860 | 2 | 2 | 16 | 2026-06-14 |
| 3 | Joshua Van | Flyweight | 1782 | 3 | 4 | 12 | 2026-09-19 |
| 4 | Alexander Volkanovski | Featherweight | 1744 | 2 | 2 | 19 | 2026-10-24 |
| 5 | Petr Yan | Bantamweight | 1700 | 2 | 2 | 17 | 2026-10-24 |
| 6 | Sean Strickland | Middleweight | 1600 | 1 | 2 | 25 | 2026-05-09 |
| 7 | Ciryl Gane | Heavyweight | 1472 | 2 | 1 | 14 | 2026-11-14 |
| 8 | Diego Lopes | Featherweight | 1441 | 1 | 3 | 11 | 2026-12-12 |
| 9 | Alex Pereira | Light Heavyweight | 1440 | 1 | 2 | 14 | 2026-12-12 |
| 10 | Khamzat Chimaev | Middleweight | 1407 | 1 | 1 | 10 | 2026-05-09 |
| 11 | Ilia Topuria | Lightweight | 1235 | 1 | 1 | 10 | 2026-06-14 |
| 12 | Carlos Ulberg | Light Heavyweight | 1155 | 1 | 2 | 11 | 2026-04-11 |
| 13 | Charles Oliveira | Lightweight | 946 | 0 | 2 | 37 | 2026-12-12 |
| 14 | Merab Dvalishvili | Bantamweight | 893 | 1 | 1 | 18 | 2026-10-24 |
| 15 | Manel Kape | Flyweight | 830 | 0 | 2 | 11 | 2026-06-20 |
| 16 | Carlos Prates | Welterweight | 826 | 0 | 2 | 8 | 2026-05-02 |
| 17 | Sean O'Malley | Bantamweight | 812 | 0 | 2 | 15 | 2026-06-14 |
| 18 | Nassourdine Imavov | Middleweight | 797 | 0 | 1 | 11 | 2025-09-06 |
| 19 | Gregory Rodrigues | Middleweight | 763 | 0 | 2 | 14 | 2026-08-22 |
| 20 | Movsar Evloev | Featherweight | 761 | 0 | 1 | 11 | 2026-10-24 |
| 21 | Song Yadong | Bantamweight | 749 | 0 | 1 | 18 | 2026-08-29 |
| 22 | Umar Nurmagomedov | Bantamweight | 746 | 0 | 1 | 10 | 2026-08-29 |
| 23 | Paulo Costa | Middleweight | 726 | 0 | 2 | 12 | 2026-04-11 |
| 24 | Brendan Allen | Middleweight | 716 | 0 | 2 | 20 | 2026-10-10 |
| 25 | Alexander Volkov | Heavyweight | 705 | 0 | 2 | 20 | 2026-10-24 |
| 26 | Ian Machado Garry | Welterweight | 698 | 0 | 1 | 13 | 2026-12-05 |
| 27 | Max Holloway | Featherweight | 686 | 0 | 1 | 33 | 2026-07-11 |
| 28 | Kyoji Horiguchi | Bantamweight | 667 | 0 | 2 | 12 | 2026-11-21 |
| 29 | Dricus Du Plessis | Middleweight | 665 | 0 | 1 | 11 | 2026-07-18 |
| 30 | Dominick Reyes | Light Heavyweight | 635 | 0 | 2 | 16 | 2026-10-24 |

<!-- BOARD:CURRENT30:END -->

## Limitations

- All-time is retrospective, elite wins reward opportunity, and the age curve misses decline in fighters
  who never returned.
- Promotion labels are missing from 54% of rated fights; 11% of filled weight classes are estimated wrong.
- Twenty of 1,850 eligible fighters lack merged whole-career records. The coverage check found
  no unresolved source-ID conflicts. This refresh updates UFC results only.
- The model has not yet been shown to predict fights better than a simpler rating. That test is recorded
  as open in the [release check](docs/RELEASE_CHECK.md).
- The rankings are a measured judgement of careers, not a betting model.

See the [decision register](docs/DECISIONS.md).

## Interactive site

Published at <https://symonyeal.github.io/MMA-Career-Rankings/>; open `site/index.html` locally. Sections:

- [Rankings](https://symonyeal.github.io/MMA-Career-Rankings/#rankings): All-time, Prime and Current,
  filtered by roster, weight class, board size and minimum rated bouts. A weight-class board shows each
  champion's share of their All-time score earned in that class.
- [Score anatomy](https://symonyeal.github.io/MMA-Career-Rankings/#anatomy): each score split into
  championships, career skill and contender résumé; two sliders change the exchange rate and re-rank the board.
- [Rating method](https://symonyeal.github.io/MMA-Career-Rankings/#math): each method behind the rankings,
  and why it was chosen.
- [Career arcs and tale of the tape](https://symonyeal.github.io/MMA-Career-Rankings/#fighters): up to six
  fighters' ratings overlaid fight by fight; records, ranks and class placements side by side.
- [Where a career score comes from](https://symonyeal.github.io/MMA-Career-Rankings/#careers): a
  year-by-year breakdown that sums to the career score.
- [Risers, fallers and streaks](https://symonyeal.github.io/MMA-Career-Rankings/#movers): the biggest
  rating moves of any year, and the longest UFC win streaks by length and by the strength of the
  opponents beaten.
- [Biggest upsets](https://symonyeal.github.io/MMA-Career-Rankings/#upsets): the UFC wins the betting
  market rated least likely, and how often favourites win.
- [Weight classes and eras](https://symonyeal.github.io/MMA-Career-Rankings/#divisions): UFC only. Class
  strength year by year, each class's top five in any year, and how fights end.
- [Title lineage](https://symonyeal.github.io/MMA-Career-Rankings/#lineage): every reign in every class,
  with defences.
- [Age and layoffs against the odds](https://symonyeal.github.io/MMA-Career-Rankings/#age): win rate against
  the market's price by age and by time since the last fight, with 95% intervals.
- [Integrity policy and outside check](https://symonyeal.github.io/MMA-Career-Rankings/#policy): the PED,
  disqualification and missed-weight ledger, and where the board disagrees with FightMatrix.
- [Forecast accuracy](https://symonyeal.github.io/MMA-Career-Rankings/#checks): a stats model that uses
  no information from after each fight, the rating alone and no-vig betting odds, each scored on the same UFC
  bouts with every year forecast from earlier years ([method](docs/FORECAST.md)); and how often favourites
  won against the probability they were given, with 95% intervals.

Each chart includes a finding calculated from the data under the current controls. The page follows the
reader's light or dark setting and reduced-motion setting. On a phone, **Explore the rankings** opens the
filters, and wide tables scroll inside their panels. Weight-class buttons work with a keyboard.

## Repository files

- [`RANKINGS.md`](RANKINGS.md): full rankings.
- `src/`: the model in Rust: ratings, scores, boards, this README's tables and figures, site data.
- `loaders/`, `refresh.py`, `build_sherdog_*.py`: source acquisition and staging in Python.
- `data/snapshots/<date>/`: the release: inputs, fitted ratings and boards, all versioned.
- [`docs/`](docs/): method and decisions.
- [`docs/FORECAST.md`](docs/FORECAST.md): the pre-fight forecast benchmark against betting odds, and the
  selection leak it avoids.
- [`docs/RELEASE_CHECK.md`](docs/RELEASE_CHECK.md): source freshness, fresh-checkout reproduction and the
  limits of current predictive evidence.
- [`site/`](site/): the interactive site.
- `tests/`: staging tests (Python) and the site browser test.

## Execution

Rebuild every published output from the committed snapshot with a Rust toolchain
([rustup](https://rustup.rs)):

```text
cargo run --release -- data/snapshots/2026-12-21
```

- It writes the fitted ratings and boards into the snapshot, `RANKINGS.md`, this README's tables and
  narrative figures, and `site/data.js`, plus a local top-100 audit in `data/model_tuning/` that is not
  committed.
- `python gate.py` runs it and fails if a committed text or Parquet output changes.
- Each rebuild records source, input and output hashes in the snapshot's `release_manifest.json`. It
  computes a separate generation before updating the checkout; recovery and reader guarantees are in
  [the decision register](docs/DECISIONS.md#valid-inputs-and-accepted-releases-2026-11-06).
- After the checks pass, publish the contents of `site/` to the root of `gh-pages`.
- `previous.json` holds the prior release's ranked positions by board and roster. The site compares
  published positions across all classes. Class filters show positions within the selection.

`refresh.py` stages new source data into a dated snapshot and then runs the same command. The
staging code is Python; use the system Python:

```text
python -m pip install -r requirements.txt
python -m pytest -q
python refresh.py --snapshot-date <YYYY-MM-DD>
```

Site browser checks (search positions, roster filters, fighter comparisons, analysis charts, phone layouts
and dark mode; not run by `python gate.py`):

```text
npm ci
npx playwright install chromium
npm test
```

`index.html` loads each asset as `name?v=<content hash>`, so a browser never pairs the page with a
cached older asset. The rebuild re-stamps it; after editing `app.js` or `style.css` alone, run
`cargo run --release -- stamp`.

A rating change must pass the held-out test first: `cargo run --release -- heldout
data/snapshots/2026-12-21` scores the published rating against a candidate setting on predictions made
from a moving cut-off date. Both this comparison and the forecast benchmark restrict history to
card-enumerated sources, excluding retrospectively selected whole-career crawls.
