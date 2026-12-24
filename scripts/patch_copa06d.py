p = 'build.py'
s = open(p).read()
old = '''    titles = {"Preliminary Round": "Preliminary round", "Round 1": "Round 1", "Round 2": "Round 2",
              "Round 3": "Round 3", "Round 4": "Round 4",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals", "Final": "Final"}'''
new = '''    titles = {"Preliminary Round": "Preliminary round", "Round 1": "Round 1", "Round 2": "Round 2",
              "Round 3": "Round 3", "Round 4": "Round 4", "1/8 Finals": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals", "Final": "Final"}'''
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('titles patched')
