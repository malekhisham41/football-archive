p = '/workspace/site/build.py'
s = open(p).read()

# 1. season-aware source note and "what is not here" text in the Premier League builder
old = ("    <p>All 380 results with dates and scorers, the final table and the table after each round. Not carried on this page yet: "
       "the squad lists and transfer lists for these 20 clubs, the half-time scores, attendances, and watch links &#8212; no footage has been "
       "checked for this season, so every match row says so rather than guessing. The club pages linked from 2000/01 are that season's squads "
       "and are not linked here for that reason.</p></div>")
new = ("    <p>All 380 results with dates and scorers, the final table and the table after each round, and a page for every club built from this "
       "season's own results. Not carried: half-time scores, attendances, and watch links &#8212; no footage has been checked for this season, "
       "so the match rows carry none rather than a guess.{extra_note}</p></div>")
assert old in s
s = s.replace(old, new, 1)

old = ("    <p>All 380 results, dates and scorers from the RSSSF archive of the 2001/02 English season, and the final table from the same file. "
       "Single source so far: not yet cross-checked match by match against a second archive, which the 2000/01 page has been.</p></div>")
new = ("    <p>All 380 results, dates and scorers from the RSSSF archive of the {season_label} English season, and the final table from the same "
       "file. Single source for this season: not yet cross-checked match by match against a second archive.</p></div>")
assert old in s
s = s.replace(old, new, 1)

# 2. the optional extra note
old = "def build_pl_season(season_label, rounds_file, table_file, out_name, season_page, opened, final_day, champions):"
new = ("def build_pl_season(season_label, rounds_file, table_file, out_name, season_page, opened, final_day, champions, extra_note=\"\"):")
assert old in s
s = s.replace(old, new, 1)

# 3. pass the note for 2009/10
old = ('build_pl_season("2009/10", "pl2010.json", "pl2010_table.json", "premier-league-2009-10", '
       '"season-2009-10.html", "15 August 2009", "9 May 2010", "Chelsea");')
new = ('build_pl_season("2009/10", "pl2010.json", "pl2010_table.json", "premier-league-2009-10", '
       '"season-2009-10.html", "15 August 2009", "9 May 2010", "Chelsea", '
       'extra_note=" Portsmouth\u2019s row carries a nine-point deduction: their results give 28 points and the table prints 19.");')
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('patched')
