# Decade two: 2010/11 - 2019/20

Assignment (parent, Dec 25 2026): extend the archive with the next ten seasons, same
structure and standard as the first ten. Existing seasons 2000/01-2009/10 stay untouched.

## Sources (downloaded to /workspace/src, converted to dl_*.txt)

| file | holds |
| --- | --- |
| dl_eng{Y}.txt | Premier League (final table, rounds and/or cross-table), FA Cup, League Cup |
| dl_span{Y}.txt | La Liga (final table, rounds, scorers), Copa del Rey |
| dl_egy{Y}.txt | Egyptian Premier League table, sometimes rounds; Egypt Cup |
| dl_ec{Y}{Y+1}.txt | Champions League + Europa League + Super Cup (rsssf.org/ec/ecYYYYYY.html) |
| dl_afcup{Y}.txt | CAF Champions League |
| tables/{Y}a.html (not yet fetched) | AFCON finals 2012, 2013, 2015, 2017, 2019 |

Y = the second calendar year of the season (2010/11 -> 2011).

## What the sources actually carry (audited Dec 25)

- eng2011: PL rounds 1-9 only, then a full cross-table (380 results, no dates, no scorers).
- eng2012: PL rounds partial; eng2013 onward: full 38 rounds with dates and scorers.
- span2011: full La Liga (38 rounds, dates, scorers) + full Copa del Rey.
- span2012: thin (10KB).
- egy2011: final table only, no league results; Egypt Cup complete with scorers.
- egy2012: 1.8KB, effectively nothing.
- ec files: full CL and EL, same layout as 2009/10 (rounds, group tables, finals, lineups).

Rule applied: where the source has no per-match dates or scorers, the page says so
rather than leaving blanks (parent, Dec 24 06:31).

## Parsers

scripts/d2parse.py holds the shared parsers: pl_parse, es_parse, eg_parse, cup_parse
(FA Cup / League Cup / Copa del Rey), plus the table recompute-and-compare check.

Verified so far:
- PL 2010/11: 380 results from the cross-table, table recomputes with 0 mismatches.
- La Liga 2010/11: 38 rounds, 380 matches, 0 mismatches.
- Egyptian PL 2010/11: table only (source has no results).
- FA Cup 2010/11: rounds 1 to final, 147 matches, dates and aet/pen notes.
- League Cup 2010/11: rounds 1 to final; final Arsenal 1-2 Birmingham City.
- Copa del Rey 2010/11: 16 rounds to the final; Real Madrid 1-0 Barcelona aet, Mestalla.

## Status per season

| season | state |
| --- | --- |
| 2010/11 | parsing under way |
| 2011/12 .. 2019/20 | not started |

## Notes

- data file names follow the existing convention: pl{Y}.json, es{y}-{y+1}.json,
  eg{y}-{y+1}.json, cl{Y}.json, europa{Y}.json, facup{Y}.json, leagcup{Y}.json,
  copadelrey{y}-{y+1}.json, cafcl{Y}.json, afcon{Y}.json.
- generic builders: build_pl_season, build_la_liga_season, build_league_season already
  take parameters; the cup, European, CAF and AFCON builders for this decade still have
  to be written generically.
- the homepage SEASONS list already covers 2000-2026; OPEN is the set to extend.
