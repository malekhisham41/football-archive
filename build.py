# -*- coding: utf-8 -*-
"""Anno Zero — static site builder.
season selector -> season page -> competition pages
"""
import os, re, html, hashlib

OUT = "/workspace/site"

def esc(t): return html.escape(t, quote=False)

def _legrow(dl, h, a, hs, as_, sc=""):
    row = (f'<div class="ko-leg" style="display:flex;justify-content:space-between;gap:16px;padding:11px 0;'
           f'border-top:1px solid rgba(255,255,255,.06);font-size:14px">'
           f'<span style="font-family:var(--mono);font-size:10px;letter-spacing:.14em;'
           f'text-transform:uppercase;color:var(--dim);min-width:78px">{dl}</span>'
           f'<span style="flex:1">{esc(h)}</span>'
           f'<span style="font-weight:600;color:var(--brass)">{hs}&#8211;{as_}</span>'
           f'<span style="flex:1;text-align:right">{esc(a)}</span></div>')
    if sc:
        row += f'<div style="font-size:11.5px;color:var(--dim);padding:0 0 10px;line-height:1.5">{esc(sc)}</div>'
    return row

def _sc2(s):
    nums = re.findall(r'\d+', s or "")
    return (nums[0], nums[1]) if len(nums) >= 2 else ("", "")

def _v(fn):
    try:
        return hashlib.md5(open(os.path.join(OUT, fn), "rb").read()).hexdigest()[:8]
    except OSError:
        return "0"

# ---------------------------------------------------------------- shared shell
HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{root}fonts.css">
<link rel="stylesheet" href="{root}fonts2.css">
<link rel="stylesheet" href="{root}styles.css?v={cssv}">
</head>
<body>
<header>
  <a class="brand" href="{root}index.html">
    <div class="mark">00</div><div class="wordmark">Anno Zero</div>
  </a>
  <nav>
    <a href="{root}index.html" class="{n_home}">Seasons</a>
    <a href="{root}{nav_season}" class="{n_season}">{nav_label}</a>
    <a href="{root}{nav_season}#competitions">Competitions</a>
    <a href="{root}{nav_season}#clubs">Clubs</a>
    <a href="{root}{nav_season}#matches">Matches</a>
  </nav>
  <div class="nav-right">
    <div class="season-tag">{nav_label}</div>
    <a class="btn" href="{root}index.html">Choose season</a>
  </div>
</header>
"""

FOOT_2000 = """Season 2000/01 · Stage 01 — The Opening"""

SRC_2000 = """Wikipedia season pages (club seasons 2000/01, Egyptian Premier League 2000/01 and 1999/2000,
    Premier League 1999/2000, African Cup Winners' Cup 2000, Champions League 2000/01, AFCON 2000 and 2002,
    2002 World Cup qualification) · Zamalek archive (zamalek-eg.net, footballdatabase.eu,
    national-football-teams.com) · YouTube links opened and checked by title, channel and duration, 23 December 2026."""

FOOT_2001 = """Season 2001/02 · The second season"""

SRC_2001 = """RSSSF archives — the 2001/02 English, Spanish and Egyptian seasons, the European club competitions
    2001/02 and the African club competitions 2002 · Zamalek archive (zamalek-eg.net) for the Egyptian scorers
    and the topscorer list · every group table on this site recomputed from that group's matches and checked
    against the source's own table. Watch links are opened and checked before they are published."""

SRC_2002 = """RSSSF archives for the 2002/03 season, beginning with the English season; each competition page
    carries its own source note and says where it is single-sourced. Records and splits are computed from
    the results rather than copied. Watch links are opened and checked before they are published."""

FOOT = """
<footer>
  <div class="foot-row">
    <div class="f">Anno Zero — a football archive</div>
    <div class="f">{foot_season}</div>
    <div class="lang"><b>EN</b><span>/</span><span>AR</span></div>
  </div>
  <div class="foot-src">
    Sources: {foot_src}
  </div>
</footer>
</body>
</html>
"""

def page(title, body, root="", active="", nav_season="season-2000-01.html", nav_label="Season 2000/01",
         foot_season=None, foot_src=None):
    head = HEAD.format(title=esc(title), root=root, cssv=_v("styles.css"),
                       n_home="on" if active == "home" else "",
                       n_season="on" if active == "season" else "",
                       nav_season=nav_season, nav_label=nav_label)
    return head + body + FOOT.format(foot_season=foot_season or FOOT_2000, foot_src=foot_src or SRC_2000)

# ---------------------------------------------------------------- data: seasons
SRC_2003 = """RSSSF archives for the 2003/04 season, beginning with the English season; each competition page
carries its own source note."""

SRC_2004 = """RSSSF archives for the 2004/05 season, beginning with the English season; each competition page
carries its own source note."""

SRC_2005 = """RSSSF archives for the 2005/06 season, beginning with the English season; each competition page
carries its own source note."""

SRC_2006 = """RSSSF archives for the 2006/07 season, beginning with the English season; each competition page
carries its own source note."""

SRC_2007 = """RSSSF archives for the 2007/08 season, beginning with the English season; each competition page
carries its own source note."""

SRC_2008 = """RSSSF archives for the 2008/09 season, beginning with the English season; each competition page
carries its own source note."""

SRC_2009 = """RSSSF archives for the 2009/10 season, beginning with the English season; each competition page
carries its own source note."""

SEASONS = [(y, f"{y}/{(y+1)%100:02d}") for y in range(2000, 2027)]
OPEN = {2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009}

# ---------------------------------------------------------------- data: clubs
CLUBS = [
 dict(no="01", name="Zamalek", anchor="zamalek", country="Egypt", league="Egyptian Premier League",
   colour="#E8E2D6", ghost="Z",
   facts=[("Manager","Otto Pfister (Germany)"),("Shape","3-5-2"),("Stadium","Cairo Stadium"),
          ("President","Kamal Darwish"),("1999/2000","Third · 52 pts")],
   body=["Pfister arrived in December 1999, so 2000/01 is his first full season in charge. He works with a 3-5-2 and a staff that includes Holmy Toulan as general manager, with Ashraf Kasem and Ahmed Ramzy alongside him.",
         "The side that finished third spent the summer making the loudest signing in Egypt: Hossam and Ibrahim Hassan, both Al Ahly icons, joined on free transfers on 4 August. Hazem Emam came back in September on a six-month loan from Udinese."],
   said="Zamalek had bigger names than their league position, and the time for names was over.",
   keys=["Tarek El Said (22)","Walid Salah Abdel Latif (23)","Hossam Hassan (34, captain)","Ibrahim Hassan (34)",
         "Haitham Farouk","Bashir El Tabei","Hossam Abdel Moneim","Khaled El Ghandour","Tamer Abdel Hamid",
         "Abdel Wahed El Sayed (GK)","Mohamed Abdel Monsef (GK)"],
   moves=[("Hossam Hassan","Free · 4 Aug","Al Ain (UAE) → in",1),("Ibrahim Hassan","Free · 4 Aug","Al Ahly → in",1),
          ("Tamer Abdel Hamid","—","El Mansoura → in",1),("Walid Salah Abdel Latif","—","El Mansoura → in",1),
          ("El Hassan Mohamed","—","El Masry → in",1),("Hazem Emam","Loan · 6 months","Udinese → in",1)],
   first="African Cup Winners' Cup quarter-final against Ndiambour of Senegal (5/6 and 19/20 August), then Arab Cup qualifiers against Al Merreikh (27 August) and Al Nasr (29 August). The league opened on 15 September with 14 clubs and 182 matches."),

 dict(no="02", name="Real Madrid", anchor="real-madrid", country="Spain", league="La Liga",
   colour="#C6A15B", ghost="R",
   facts=[("Manager","Vicente del Bosque"),("President","Florentino Pérez"),("1999/2000","Fifth in La Liga · European champions"),
          ("Stadium","Santiago Bernabéu"),("Europe","Group A — Spartak, Leverkusen, Sporting")],
   body=["Del Bosque took the team in November 1999 and in May 2000 won the Champions League in Paris against Valencia. Before the new season a new president arrived: Florentino Pérez, with one large election promise, and he kept it.",
         "Luís Figo moved from Barcelona for €60m, the biggest fee in the game at the time. Claude Makélélé, Flávio Conceição, Pedro Munitis and Santiago Solari followed him in. Fernando Redondo left for Milan."],
   said="Favourites for Europe, not clear favourites for La Liga, because Deportivo were the champions.",
   keys=["Raúl (23)","Fernando Morientes","Roberto Carlos","Fernando Hierro","Claude Makélélé","Guti",
         "Santiago Solari","Steve McManaman","Sávio","Iker Casillas (19)","Bodo Illgner","César"],
   moves=[("Luís Figo","€60m","Barcelona → in",1),("Flávio Conceição","€25m","Deportivo → in",1),
          ("Claude Makélélé","€14m","Celta Vigo → in",1),("Pedro Munitis","€12m","Racing → in",1),
          ("César","€7m","Valladolid → in",1),("Santiago Solari","€4m","Atlético → in",1),
          ("Fernando Redondo","—","→ Milan",0),("Nicolas Anelka","—","→ Paris Saint-Germain",0),
          ("Christian Karembeu","—","→ Middlesbrough",0),("Samuel Eto'o","—","→ Mallorca",0)],
   first="UEFA Super Cup against Galatasaray in Monaco on 25 August. The La Liga opener at the Bernabéu against Valencia on 9 September, and the first Champions League match in Lisbon against Sporting on 12 September."),

 dict(no="03", name="Manchester United", anchor="manchester-united", country="England", league="Premier League",
   colour="#DA291C", ghost="M",
   facts=[("Manager","Sir Alex Ferguson"),("Captain","Roy Keane"),("1999/2000","Champions · 91 pts"),
          ("Stadium","Old Trafford"),("Europe","Group G — Anderlecht, PSV, Dynamo Kyiv")],
   body=["Champions of England for the sixth time in the Premier League, by 18 points. The summer was quiet: one signing, Fabien Barthez from Monaco in May 2000.",
         "The reason was obvious. Goalkeeping had been the weak point through injuries and errors in 1999/2000, and Barthez arrived as a world and European champion with France."],
   said="Was there a team in England that could stop them? Arsenal was the only logical answer.",
   keys=["Roy Keane (captain)","David Beckham","Paul Scholes","Ryan Giggs","Andy Cole","Dwight Yorke",
         "Teddy Sheringham","Ole Gunnar Solskjær","Gary Neville","Jaap Stam","Ronny Johnsen","Denis Irwin"],
   moves=[("Fabien Barthez","May 2000","Monaco → in",1),("Danny Higginbotham","£2m","→ Derby",0),
          ("Massimo Taibi","£2.5m","→ Reggina",0),("Jordi Cruyff","Free","→ Alavés",0),
          ("Alex Notman","—","→ Norwich",0)],
   first="The Charity Shield against Chelsea at Wembley on 13 August, the last match at the old stadium. Newcastle at Old Trafford on 20 August, then Anderlecht in the Champions League on 13 September."),

 dict(no="04", name="Arsenal", anchor="arsenal", country="England", league="Premier League",
   colour="#EF0107", ghost="A",
   facts=[("Manager","Arsène Wenger"),("Captain","Tony Adams"),("1999/2000","Second · 73 pts"),
          ("Stadium","Highbury"),("Europe","Group B — Lazio, Shakhtar, Sparta Prague")],
   body=["Arsenal spent the summer rebuilding the midfield from scratch: Overmars to Barcelona for £25m and Petit to Barcelona for £7m, the heart of the team in one move.",
         "Wenger answered quickly: Pires from Marseille, Lauren from Mallorca, Edu from Corinthians, and Wiltord from Bordeaux at the end of August for a club record of about £13m."],
   said="Everyone saw Arsenal as United's only real challenge, on one condition: could Pires and Wiltord replace Overmars and Petit in their first season?",
   keys=["Thierry Henry (23)","Dennis Bergkamp","Patrick Vieira","Freddie Ljungberg","Robert Pires",
         "Tony Adams","Martin Keown","David Seaman"],
   moves=[("Lauren","30 May","Mallorca → in",1),("Robert Pires","3 Jul","Marseille → in",1),
          ("Edu","3 Jul","Corinthians → in",1),("Sylvain Wiltord","~£13m · 26 Aug","Bordeaux → in",1),
          ("Marc Overmars","£25m","→ Barcelona",0),("Emmanuel Petit","£7m","→ Barcelona",0),
          ("Nigel Winterburn","Free","→ West Ham",0),("Davor Šuker","Free","→ West Ham",0)],
   first="Sunderland away on 19 August, Liverpool at Highbury on 21 August, Charlton on 26 August and Chelsea on 6 September. The first Champions League match came on 12 September."),

 dict(no="05", name="Chelsea", anchor="chelsea", country="England", league="Premier League",
   colour="#2E6BB0", ghost="C",
   facts=[("Manager","Gianluca Vialli"),("1999/2000","Fifth · 65 pts · FA Cup winners"),
          ("Stadium","Stamford Bridge"),("Europe","UEFA Cup"),("Pressure","The highest in the league")],
   body=["An Italian manager with five trophies in two and a half years, the last of them the 2000 FA Cup. The problem was that they were cups, and the league had never been close: fifth on 65 points.",
         "The summer was aggressive in the market: Hasselbaink from Atlético for a club-record fee, Gudjohnsen from Bolton, Stanić from Parma, Jokanović, Bogarde free from Barcelona, and Panucci on loan from Inter."],
   said="Could Vialli turn a cup team into a league team? The board wanted the title.",
   keys=["Marcel Desailly (captain)","Frank Leboeuf","Graeme Le Saux","Dennis Wise","Gustavo Poyet",
         "Roberto Di Matteo","Gianfranco Zola (34)","Jimmy Floyd Hasselbaink","Carlo Cudicini","Ed de Goey"],
   moves=[("Jimmy Floyd Hasselbaink","Club record","Atlético → in",1),("Eiður Guðjohnsen","—","Bolton → in",1),
          ("Mario Stanić","—","Parma → in",1),("Winston Bogarde","Free","Barcelona → in",1),
          ("Christian Panucci","Loan","Inter → in",1)],
   first="The Charity Shield against United at Wembley on 13 August, West Ham at Stamford Bridge on 19 August, Bradford away on 22 August, and St. Gallen in the UEFA Cup on 14 September."),

 dict(no="06", name="Liverpool", anchor="liverpool", country="England", league="Premier League",
   colour="#C8102E", ghost="L",
   facts=[("Manager","Gérard Houllier"),("Captain","Sami Hyypiä"),("1999/2000","Fourth · 67 pts"),
          ("Stadium","Anfield"),("Europe","UEFA Cup")],
   body=["Houllier's third year, and the project was clear: a team built from the back, a few young English players, a few cheap and clever Europeans. Fourth on 67 points the season before.",
         "Every signing was value for money: Babbel free from Bayern, McAllister free from Coventry, Barmby £6m from Everton, Ziege £5.5m from Middlesbrough, Diomède £3m from Auxerre."],
   said="Liverpool had become hard to beat. Did they have the goals to challenge for the title, and could Owen play a full season without injury?",
   keys=["Michael Owen (20)","Robbie Fowler","Emile Heskey","Steven Gerrard (20)","Sami Hyypiä (captain)",
         "Markus Babbel","Christian Ziege","Dietmar Hamann","Vladimír Šmicer","Patrik Berger"],
   moves=[("Markus Babbel","Free","Bayern → in",1),("Gary McAllister","Free","Coventry → in",1),
          ("Nick Barmby","£6m","Everton → in",1),("Christian Ziege","£5.5m","Middlesbrough → in",1),
          ("Bernard Diomède","£3m","Auxerre → in",1),("Dominic Matteo","£4.75m","→ Leeds",0),
          ("David Thompson","£2.75m","→ Coventry",0),("Phil Babb","Free","→ Sporting",0)],
   first="Bradford at Anfield on 19 August, Arsenal away on 21 August, Southampton away on 26 August, and Rapid Bucharest in the UEFA Cup in Romania on 14 September."),

 dict(no="07", name="Manchester City", anchor="manchester-city", country="England", league="Premier League",
   colour="#6CABDD", ghost="M",
   facts=[("Manager","Joe Royle"),("Promoted","Second in the First Division"),("Target","Survival"),
          ("Stadium","Maine Road"),("1999/2000","Promoted")],
   body=["City came back to the Premier League after four years away, and quickly: promoted from the second tier to the first, then promoted again in the same season. Joe Royle did it.",
         "Teams that climb that fast usually pay for it. The signings were limited: Paulo Wanchope from Derby and Alf Inge Håland from Leeds, real additions but not enough on their own."],
   said="City were the first candidates for relegation, not because they were bad, but because teams promoted that fast need two or three seasons to build, and there was no time.",
   keys=["Shaun Goater","Paulo Wanchope","Alf Inge Håland","Steve Howey","Richard Dunne","Steve Vickers",
         "Kevin Horlock","Danny Tiatto","Paul Dickov","Nicky Weaver (GK)"],
   moves=[("Paulo Wanchope","—","Derby → in",1),("Alf Inge Håland","—","Leeds → in",1),
          ("Richard Dunne","—","Everton → in",1)],
   first="Charlton away on 19 August, Sunderland at Maine Road on 23 August, Coventry on 26 August, Leeds away on 5 September and Liverpool at Anfield on 9 September."),
]

# ---------------------------------------------------------------- data: matches
MATCHES = [
 ("13 Aug","Charity Shield · Wembley","Chelsea v Manchester United","Full match","1:48","https://www.youtube.com/watch?v=187yUNoTcGw","full"),
 ("19 Aug","Premier League","Chelsea v West Ham","24 minutes","24:00","https://www.youtube.com/watch?v=WB3raL7oMM0",""),
 ("19 Aug","Premier League","Sunderland v Arsenal","Full match · Spanish commentary","1:38","https://www.youtube.com/watch?v=64QCfpsnyYc","full"),
 ("19 Aug","Premier League","Sunderland v Arsenal","Short highlights","6:41","https://www.youtube.com/watch?v=_ARMndCzm30",""),
 ("20 Aug","Premier League","Manchester United v Newcastle","Full match","1:37","https://www.youtube.com/watch?v=wfUlLzbXT-k","full"),
 ("21 Aug","Premier League","Arsenal v Liverpool","Full match","3:03","https://www.youtube.com/watch?v=tgGMfEUnzLg","full"),
 ("23 Aug","Premier League","Manchester City v Sunderland","Highlights","25:00","https://www.youtube.com/watch?v=fUaqPnpfeJg",""),
 ("25 Aug","UEFA Super Cup · Monaco","Galatasaray v Real Madrid","Full match · club channel","—","https://www.youtube.com/watch?v=9Gp0r242Igo","full"),
 ("26 Aug","Premier League","Arsenal v Charlton","Highlights · HD","—","https://www.youtube.com/watch?v=L5FAGVvQJHU",""),
 ("5 Sep","Premier League","Manchester United v Bradford","Extended highlights","21:00","https://www.youtube.com/watch?v=nU0_JFRKz34",""),
 ("12 Sep","Champions League","Sporting Lisbon v Real Madrid","Full match","1:39","https://www.youtube.com/watch?v=nW3tG8A1eNw","full"),
 ("13 Sep","Champions League","Manchester United v Anderlecht","Highlights","8:32","https://www.youtube.com/watch?v=jGLK1WGZmog",""),
 ("15 Sep","Egyptian Premier League","El Koroum v Zamalek","Highlights · Ahmed Shobeir","11:29","https://www.youtube.com/watch?v=ufR1FFDzVJU",""),
 ("21 Sep","Egyptian Premier League","Zamalek v El Tersana","Highlights","8:23","https://www.youtube.com/watch?v=0eUEi6ElrCg",""),
 ("5/6 Aug","African Cup Winners' Cup","Zamalek v Ndiambour","Nile TV report","—","https://www.youtube.com/watch?v=m2SjJxp3OV4",""),
]

# ---------------------------------------------------------------- data: competitions
COMPS = [
 # id, name, region, group, format, status, note, [facts], intro, matches, sections
 dict(id="premier-league", name="Premier League", short="Premier League",
   region="England", group="Domestic · England", format="20 clubs · 38 rounds · Aug — May",
   status="open",
   facts=[("Clubs","20"),("Rounds","38"),("Opened","19 August 2000"),("Champions 1999/2000","Manchester United · 91 pts")],
   intro="The English top flight in 2000/01 opened on 19 August. Manchester United came in as champions by 18 points, Arsenal as runners-up on 73, and two promoted clubs — Manchester City and Ipswich Town — came up into it.",
   note="This page holds the opening weeks: the fixtures from 19 August to 5 September with a link for each. The full 380-match calendar is being mapped and is not on the page yet.",
   matches=[m for m in MATCHES if m[1].startswith("Premier League")]),

 dict(id="la-liga", name="La Liga", short="La Liga",
   region="Spain", group="Domestic · Spain", format="20 clubs · 38 rounds · 380 matches",
   status="open",
   facts=[("Clubs","20"),("Rounds","38"),("Matches","380"),("Champions","Real Madrid · 80 pts"),("Relegated","Oviedo, Racing, Numancia")],
   intro="Real Madrid won the 2000/01 Spanish league with 80 points, eight clear of Deportivo. All 380 matches are on the page, round by round, with the table as it stood after each one.",
   note="Complete: all 380 matches with dates, scores and scorers, the final table, and the table after every round. Not carried: lineups, attendance, minutes played, and video — none verified for this season yet."),

 dict(id="egyptian-premier-league", name="Egyptian Premier League", short="Egyptian PL",
   region="Egypt", group="Domestic · Egypt", format="14 clubs · 26 rounds · 182 matches",
   status="open",
   facts=[("Clubs","14"),("Matches","182"),("Opened","15 September 2000"),("Champions","Zamalek · 65 pts"),("Relegated","Dina Farms, Koroum, Sohag Railways")],
   intro="Zamalek took the 2000/01 Egyptian Premier League with 65 points, losing one match all season, eight clear of Al Ahly. All 182 matches are on the page, round by round, with the table as it stood after each one.",
   note="Complete: all 182 matches with dates, scores and scorers, the final table, and the table after every round. Not carried: lineups, attendance, minutes played, and video — none verified for this season yet.",
   matches=[m for m in MATCHES if m[1].startswith("Egyptian")]),

 dict(id="champions-league", name="UEFA Champions League", short="Champions League",
   region="Europe", group="European", format="32 clubs · two group stages · knockout rounds",
   status="open",
   facts=[("Clubs","32 in the group stage"),("Format","Two group stages"),("Opened","12 September 2000"),("Final","23 May 2001 · San Siro"),("Champions","Bayern Munich")],
   intro="The 2000/01 Champions League ran two group stages before the knockout rounds. Bayern Munich won it at San Siro, beating Valencia on penalties after a 1-1 draw.",
   note="Complete: all 96 first-stage matches, all 48 second-stage matches, both legs of every quarter-final and semi-final, and the final. Not carried: the three qualifying rounds from July and August 2000.",
   matches=[m for m in MATCHES if m[1].startswith("Champions")]),

 dict(id="uefa-super-cup", name="UEFA Super Cup", short="UEFA Super Cup",
   region="Europe", group="European", format="One match · Monaco",
   status="open",
   facts=[("Date","25 August 2000"),("Venue","Stade Louis II, Monaco"),("Real Madrid","Champions League winners"),("Galatasaray","UEFA Cup winners")],
   intro="The European Super Cup was a single match in Monaco: the winners of the Champions League against the winners of the UEFA Cup.",
   note="The full match is available on Galatasaray's official channel.",
   matches=[m for m in MATCHES if "Super Cup" in m[1]]),

 dict(id="charity-shield", name="FA Charity Shield", short="Charity Shield",
   region="England", group="Domestic · England", format="One match · Wembley",
   status="open",
   facts=[("Date","13 August 2000"),("Venue","Wembley"),("Chelsea","FA Cup winners"),("Manchester United","League champions")],
   intro="The traditional curtain-raiser: the league champions against the FA Cup winners. In 2000 it was also the last match played at the old Wembley.",
   note="The full match is on YouTube.",
   matches=[m for m in MATCHES if "Charity Shield" in m[1]]),

 dict(id="cup-winners-cup", name="African Cup Winners' Cup", short="Cup Winners' Cup",
   region="Africa", group="African", format="Two-legged knockout",
   status="open",
   facts=[("Zamalek","Entered at the quarter-final"),("Opponent","Ndiambour (Senegal)"),("First leg","5/6 August 2000"),("Second leg","19/20 August 2000")],
   intro="Zamalek's African season started before the Egyptian league did, in the quarter-final of the Cup Winners' Cup against Ndiambour of Senegal.",
   note="Only a television report of the first leg exists; there is no full match.",
   matches=[m for m in MATCHES if "Cup Winners" in m[1]]),

 dict(id="fa-cup", name="FA Cup", short="FA Cup", region="England", group="Domestic · England",
   format="Knockout with replays, first round to the final", status="open",
   facts=[("Winner","Liverpool"),("Final","2&#8211;1 v Arsenal")],
   intro="The 2000/01 FA Cup ran from November to May; Liverpool won it in Cardiff.",
   note="Built: every match including replays, first round to the final."),

 dict(id="league-cup", name="League Cup", short="League Cup", region="England", group="Domestic · England",
   format="Two-legged early rounds, then one match", status="open",
   facts=[("Winner","Liverpool"),("Final","1&#8211;1, 5&#8211;4 on penalties v Birmingham City")],
   intro="The English League Cup ran alongside the league through the autumn and winter; Liverpool won it in Cardiff.",
   note="Built: every tie and match from the first round to the final."),

 dict(id="copa-del-rey", name="Copa del Rey", short="Copa del Rey", region="Spain", group="Domestic · Spain",
   format="Two-legged rounds, one match in the final", status="open",
   facts=[("Winner","Real Zaragoza"),("Final","3&#8211;1 v Celta de Vigo")],
   intro="The Spanish cup ran from August to June; Zaragoza won the final in Seville.",
   note="Built: every tie and match from the preliminary round to the final."),

 dict(id="supercopa", name="Supercopa de España", short="Supercopa", region="Spain", group="Domestic · Spain",
   format="Two legs", status="open",
   facts=[("Winner","Deportivo La Coru&#241;a"),("Aggregate","2&#8211;0 v Espanyol")],
   intro="The Spanish season opener between the league champions and the cup winners; Deportivo won it in August 2000.",
   note="Built: both legs with venues, attendances and referees."),

 dict(id="egypt-cup", name="Egypt Cup", short="Egypt Cup", region="Egypt", group="Domestic · Egypt",
   format="Knockout · 27 matches", status="open",
   facts=[("Clubs","17 reached the last sixteen"),("Matches","27"),("Winner","Al Ahly"),("Final","Cairo · 15 June 2001")],
   intro="Al Ahly won the 2001 Egypt Cup, beating Al Mehalla 2-0 after extra time in Cairo in front of 50,000.",
   note="Complete from the round of 16 to the final: both legs of every tie, the aggregates, the scorers and the final. Not carried: the preliminary rounds before the last sixteen, lineups, and video."),

 dict(id="uefa-cup", name="UEFA Cup", short="UEFA Cup", region="Europe", group="European",
   format="Two-legged knockout, one match in the final", status="open",
   facts=[("Winner","Liverpool"),("Final","5&#8211;4 after extra time v Alav&#233;s")],
   intro="The UEFA Cup ran through the season with two-legged rounds; Liverpool won it in Dortmund in May.",
   note="Built: 143 ties from the qualifying round to the final, with the final's goal list."),

 dict(id="intertoto", name="UEFA Intertoto Cup", short="Intertoto", region="Europe", group="European",
   format="Summer qualifying route into the UEFA Cup", status="open",
   facts=[("Winners","Udinese, Celta de Vigo, VfB Stuttgart"),("Ties","57")],
   intro="The summer route into Europe, played before the domestic seasons started.",
   note="Built: all 57 ties, five rounds, with aggregates."),

 dict(id="caf-champions-league", name="CAF Champions League", short="CAF Champions League", region="Africa",
   group="African", format="Two-legged knockout, two groups of four, then a two-legged final", status="open",
   facts=[("Champion","Al Ahly"),("Final","1&#8211;1 and 0&#8211;3 v Mamelodi Sundowns")],
   intro="Africa's club championship, played across the calendar year. Al Ahly won it in December 2001.",
   note="Built: every tie of the 2001 competition, both group tables, and the two-legged final."),

 dict(id="caf-cup", name="CAF Cup", short="CAF Cup", region="Africa", group="African",
   format="Two-legged knockout", status="open",
   facts=[("Champion","JS Kabylie"),("Final","2&#8211;2 on away goals v Etoile du Sahel")],
   intro="Africa's second club competition, for league runners-up; JS Kabylie won it in 2001.",
   note="Built: every tie from the first round to the final."),

 dict(id="caf-super-cup", name="CAF Super Cup", short="CAF Super Cup", region="Africa", group="African",
   format="One match", status="open",
   facts=[("Winner","Al Ahly"),("Score","4&#8211;1 v Kaizer Chiefs")],
   intro="The African season opener between the Champions League and Cup Winners' Cup holders.",
   note="Built: the match in Cairo, with scorers and attendance."),

 dict(id="arab-cup", name="Arab Cup", short="Arab Cup", region="Arab world", group="Local · Egypt and Africa",
   format="Zonal mini-leagues, then a final tournament", status="open",
   facts=[("Edition","17th &#183; 2001"),("Winner","Al-Sadd (Doha)"),("Final","3&#8211;1 v MC Oran")],
   intro="The 17th Arab Club Champions Cup, the edition that ran through this season and the last before the competition was merged. Zamalek were Egypt's entrant and played their qualifying ties in August 2000.",
   note="Built: final stage complete, Zone 1 complete; Zones 2-4 with participants and qualifiers only, as the source gives."),

 dict(id="wc-qualifying", name="World Cup 2002 qualifying", short="World Cup qualifying",
   region="International", group="International", format="Confederation groups · Apr 2000 — Jul 2001",
   status="mapped",
   facts=[("Started","7 April 2000"),("Ended","29 July 2001"),("Egypt's group","Senegal, Morocco, Algeria, Namibia")],
   intro="Qualification for Korea and Japan ran through the whole season. Egypt were drawn with Senegal, Morocco, Algeria and Namibia.",
   note="Mapped, not built. Egypt's qualifiers go into the stage they fall in."),

 dict(id="afcon-qualifying", name="AFCON 2002 qualifying", short="AFCON qualifying", region="International",
   group="International", format="Groups through 2000 and 2001", status="open",
   facts=[("Egypt","Won Group 7 with 13 points"),("Groups","Seven, plus a preliminary round")],
   intro="Qualification for the 2002 Africa Cup of Nations ran through the season.",
   note="Built: every qualifying match and all seven group tables."),

 dict(id="olympics-2000", name="Olympic football · Sydney 2000", short="Sydney 2000", region="International",
   group="International", format="Under-23 tournament · September 2000", status="open",
   facts=[("Gold","Cameroon"),("Final","2&#8211;2, 5&#8211;3 on penalties v Spain")],
   intro="The men's Olympic tournament in Sydney was the first international event inside the season; Cameroon won it.",
   note="Built: all 32 matches, four group tables and the knockout rounds."),

 dict(id="confederations-2001", name="FIFA Confederations Cup 2001", short="Confederations Cup",
   region="International", group="International", format="Korea and Japan · 30 May — 10 June 2001",
   status="mapped", facts=[("Dates","30 May — 10 June 2001")],
   intro="The Confederations Cup closed the season, in Korea and Japan.", note="Mapped, not built."),
]

NOT_HELD = [
 ("Africa Cup of Nations","AFCON 2000 finished on 13 February 2000, six months before this season; the next one is in Mali in January 2002."),
 ("FIFA World Cup","Korea and Japan, 31 May — 30 June 2002, after the season ends."),
 ("European Championship","Euro 2000 finished on 2 July 2000, before the season started."),
 ("Copa América","Played in the summer after the European season ends."),
 ("CAF Confederation Cup","Did not exist yet — it began in 2004."),
]

# ---------------------------------------------------------------- renderers
def hero_home():
    late = sorted(y for y in OPEN if y != 2000)[-3:]
    open_links = "".join(
        f'<a href="season-{y}-{(y+1)%100:02d}.html" style="color:var(--brass);margin-left:10px">'
        f'{y}/{(y+1)%100:02d} &#8594;</a>' for y in late)
    years = ""
    for y, lab in SEASONS:
        cls = "year"
        if y in OPEN: cls += " open"
        if y == 2000: cls += " sel"
        years += f'<button class="{cls}" data-y="{y}" data-lab="{lab}" data-open="{1 if y in OPEN else 0}"><span>{lab}</span><i class="pip"></i></button>'
    return f"""
<section class="hero">
  <div class="hero-media"><img src="assets/hero.png" alt=""></div>
  <div class="scrim"></div><div class="grain"></div>
  <div class="rail"><span>Volume I</span><div class="ln"></div><span>Season 01 / 26</span></div>
  <div class="hero-inner">
    <div class="kicker"><div class="rule"></div><span>Choose a season</span></div>
    <div>
      <div class="season-line"><div class="dot"></div><span id="selLabel">Season</span></div>
      <h1 class="season" id="selNum">2000<em>/01</em></h1>
      <div class="standfirst" id="selLine">The season as it began.<br>Nothing after it has happened yet.</div>
      <div class="hero-meta">
        <a class="cta" id="selCta" href="season-2000-01.html"><span id="ctaText">Open 2000/01</span><span class="arrow">&#8594;</span></a>
        <div class="hero-note" id="selNote"><b>{len(OPEN)} seasons are open.</b>{open_links}<br>The rest open when their research is done.</div>
      </div>
    </div>
  </div>
</section>

<section class="selector">
  <div class="sel-label">
    <div class="k">The Seasons</div>
    <div class="v">2000 &#8594; 2026</div>
  </div>
  <div class="sel-grid" id="rail">{years}</div>
  <div class="sel-note"><b>{len(SEASONS)} seasons</b><br>{len(OPEN)} open<br>{len(SEASONS)-len(OPEN)} in research</div>
</section>
"""

def clubs_row():
    out = ""
    for c in CLUBS:
        out += f"""
      <a class="club" href="season-2000-01.html#{c['anchor']}">
        <div class="bar" style="background:{c['colour']}"></div>
        <div class="top"><div class="no">{c['no']}</div><div class="cty">{c['country']}</div></div>
        <div class="ghost">{c['ghost']}</div>
        <div class="name"><div class="n">{c['name']}</div><div class="l">{c['league']}</div></div>
      </a>"""
    return f"""
<div class="sec-head" style="padding-left:56px;padding-right:56px">
  <div class="no">02</div><h2>The seven, built in depth</h2><div class="fill"></div>
  <div class="meta">7 clubs · 3 leagues</div>
</div>
<div class="clubs">{out}</div>
<p style="padding:18px 56px 0;font-family:'JetBrains Mono',monospace;font-size:8.5px;letter-spacing:.16em;text-transform:uppercase;color:rgba(242,236,225,.30)">
  The rest of the three leagues — all 54 clubs in 2000/01 — arrive with the season map.</p>
"""

def stages_row():
    items = [
      ("01","The squads as they stood","Managers, formations and the eleven each club began the season with.","Squads","season-2000-01.html#clubs","on"),
      ("02","Summer 2000","Every arrival and departure that reshaped the seven before a ball was kicked.","Transfers","season-2000-01.html#market","on"),
      ("03","Matchday one","The opening fixtures, with the full match where one survives, highlights where it does not.","Matches","season-2000-01.html#matches","on"),
      ("04","The rivalries","The derbies and the fixtures that give the calendar its shape.","Fixtures","#","locked"),
      ("05","The table, as it stood","Standings week by week, frozen at the moment you are reading.","Standings","#","locked"),
    ]
    out = ""
    for no,t,d,l,href,state in items:
        arrow = "&#8594;" if state == "on" else "&#8226;"
        out += f"""
      <a class="stage {state}" href="{href}">
        <div><div class="no">{no}</div><h3>{t}</h3><p>{d}</p></div>
        <div class="foot"><span>{l}</span><span class="ar">{arrow}</span></div>
      </a>"""
    return f"""
<div class="sec-head" style="padding-left:56px;padding-right:56px">
  <div class="no">02</div><h2>Inside a season</h2><div class="fill"></div>
  <div class="meta">Stages 01 — 05</div>
</div>
<div class="stages">{out}</div>
"""

HOME_JS = """
<script>
  const rail = document.getElementById('rail');
  const num = document.getElementById('selNum');
  const cta = document.getElementById('selCta');
  const ctaText = document.getElementById('ctaText');
  const note = document.getElementById('selNote');
  const line = document.getElementById('selLine');
  const selLabel = document.getElementById('selLabel');
  rail.addEventListener('click', e => {
    const b = e.target.closest('.year'); if (!b) return;
    rail.querySelectorAll('.year').forEach(x => x.classList.remove('sel'));
    b.classList.add('sel');
    const lab = b.dataset.lab, y = b.dataset.y, open = b.dataset.open === '1';
    const parts = lab.split('/');
    num.innerHTML = parts[0] + '<em>/' + parts[1] + '</em>';
    selLabel.textContent = 'Season ' + lab;
    if (open) {
      const nx = String((Number(y) + 1) % 100).padStart(2, '0');
      cta.href = 'season-' + y + '-' + nx + '.html'; cta.classList.remove('off');
      ctaText.textContent = 'Open ' + lab;
      line.innerHTML = 'The season as it began.<br>Nothing after it has happened yet.';
      note.innerHTML = '<b>' + lab + ' is open.</b>Every competition of the season,<br>each table built from its own results.';
    } else {
      cta.href = '#'; cta.classList.add('off');
      ctaText.textContent = 'In research';
      line.innerHTML = 'Not built yet.<br>The season opens when its map is done.';
      note.innerHTML = '<b>' + lab + ' is in research.</b>Built so far: 2000/01.<br>The rail shows every season to come.';
    }
  });
</script>
"""

def build_home():
    body = hero_home() + stages_row() + HOME_JS
    html_doc = page("Anno Zero — choose a season", body, root="", active="home")
    open(os.path.join(OUT, "index.html"), "w").write(html_doc)

# ---------------- season page
def comp_row(c):
    st = c["status"]
    label = {"open":"Open","mapped":"Mapped","out":"—"}[st]
    href = f'c/{c["id"]}.html' if st == "open" else "#"
    tag = "a" if st == "open" else "div"
    return f"""<{tag} class="comp" {'href="'+href+'"' if st=='open' else ''}>
        <div class="cn">{c['name']}</div>
        <div class="cr">{c['region']}</div>
        <div class="cf">{c['format']}</div>
        <div class="st {st}">{label}</div>
      </{tag}>"""

COMP_ORDER = [
  ("The first three", ["premier-league","la-liga","champions-league"]),
  ("Local \u00b7 Egypt and Africa", ["egyptian-premier-league","egypt-cup","caf-champions-league","cup-winners-cup","caf-cup","caf-super-cup","arab-cup"]),
  ("England and Spain, the rest", ["fa-cup","league-cup","charity-shield","copa-del-rey","supercopa"]),
  ("Europe", ["uefa-cup","uefa-super-cup","intertoto"]),
  ("International", ["wc-qualifying","afcon-qualifying","olympics-2000","confederations-2001"]),
]

def competitions_section():
    byid = {c["id"]: c for c in COMPS}
    seen = set()
    out = ""
    order = list(COMP_ORDER)
    # his rule: a World Cup outranks everything in any season that has one
    wc = [c["id"] for c in COMPS if c.get("world_cup")]
    if wc:
        order = [("The World Cup", wc)] + order
    for title, ids in order:
        rows = ""
        for i in ids:
            c = byid.get(i)
            if not c:
                continue
            seen.add(i)
            rows += comp_row(c)
        if rows:
            out += f'<div class="comp-group"><h3>{title}</h3>{rows}</div>'
    rest = [c for c in COMPS if c["id"] not in seen]
    if rest:
        out += '<div class="comp-group"><h3>Also in this season</h3>' + "".join(comp_row(c) for c in rest) + '</div>'
    notheld = "".join(
        f'<div class="comp"><div class="cn" style="color:rgba(242,236,225,.55)">{n}</div>'
        f'<div class="cr">\u2014</div><div class="cf">{d}</div><div class="st out">Not held</div></div>'
        for n, d in NOT_HELD)
    out += f'<div class="comp-group"><h3>Not in this season</h3>{notheld}</div>'
    return out

def picture():
    items = [
      ("England","Manchester United finished champions on 91 points, Arsenal second on 73, Leeds third on 69, Liverpool fourth on 67, Chelsea fifth on 65. United were chasing a fourth title in a row; Arsenal were looking for a way to close an 18-point gap."),
      ("Europe","Real Madrid won the 1999/2000 Champions League in Paris against Valencia on 24 May 2000, having knocked Manchester United out at Old Trafford in the quarter-final. United came into the summer with a wound; Madrid came in as champions."),
      ("National teams","Euro 2000 in Belgium and the Netherlands ended with France beating Italy on 2 July 2000. The 2000 Africa Cup of Nations, in Ghana and Nigeria from 22 January to 13 February, was won by Cameroon."),
      ("Egypt","Al Ahly took the 1999/2000 Egyptian league on 60 points, Ismaily second on 54 and Zamalek third on 52 — so Zamalek started the new season without the title, which framed everything they did in the summer."),
    ]
    out = "".join(f'<div class="pic"><div class="k">{k}</div><p>{t}</p></div>' for k, t in items)
    return f'<div class="picture">{out}</div>'

def club_blocks():
    out = ""
    for c in CLUBS:
        facts = "".join(f"<div>{k}<b>{v}</b></div>" for k, v in c["facts"])
        keys = "".join(f"<div>{k}</div>" for k in c["keys"])
        moves = ""
        for p, fee, ctx, isin in c["moves"]:
            cls = "tr" if isin else "tr out"
            moves += f'<div class="{cls}"><div class="p">{p}</div><div class="f">{fee}</div><div class="c">{ctx}</div></div>'
        body = "".join(f"<p>{p}</p>" for p in c["body"])
        out += f"""
      <div class="club-block" id="{c['anchor']}">
        <div class="club-top">
          <div class="left"><div class="idx">{c['no']}</div>{crest(c['name'], root="")}<h3>{c['name']}</h3></div>
          <div class="facts">{facts}</div>
        </div>
        <div class="club-body">
          <div>{body}<div class="said">{c['said']}</div></div>
          <div><div class="col-k">Key players</div><div class="klist">{keys}</div></div>
          <div><div class="col-k">Summer 2000</div>{moves}</div>
        </div>
      </div>"""
    return out

MARKET = [
 ("Luís Figo","Barcelona","Real Madrid","€60m","Biggest fee in the game at the time"),
 ("Flávio Conceição","Deportivo","Real Madrid","€25m","Midfield"),
 ("Claude Makélélé","Celta Vigo","Real Madrid","€14m","The holding player who freed the stars"),
 ("Pedro Munitis","Racing","Real Madrid","€12m","Forward"),
 ("Santiago Solari","Atlético","Real Madrid","€4m","Winger"),
 ("Fernando Redondo","Real Madrid","Milan","—","The biggest exit of the summer"),
 ("Nicolas Anelka","Real Madrid","Paris Saint-Germain","—","Forward"),
 ("Marc Overmars","Arsenal","Barcelona","£25m","Winger"),
 ("Emmanuel Petit","Arsenal","Barcelona","£7m","Midfield"),
 ("Sylvain Wiltord","Bordeaux","Arsenal","~£13m","Arsenal record"),
 ("Robert Pires","Marseille","Arsenal","—","Overmars' replacement"),
 ("Fabien Barthez","Monaco","Manchester United","—","United's only signing"),
 ("Jimmy Floyd Hasselbaink","Atlético","Chelsea","Club record","Forward"),
 ("Eiður Guðjohnsen","Bolton","Chelsea","—","Forward"),
 ("Winston Bogarde","Barcelona","Chelsea","Free","Huge contract, a season on the bench"),
 ("Markus Babbel","Bayern","Liverpool","Free","Right-back"),
 ("Gary McAllister","Coventry","Liverpool","Free","Experience in midfield"),
 ("Nick Barmby","Everton","Liverpool","£6m","A move between neighbours"),
 ("Christian Ziege","Middlesbrough","Liverpool","£5.5m","Left-back"),
 ("Hossam Hassan","Al Ain (UAE)","Zamalek","Free","The Al Ahly twins in white"),
 ("Ibrahim Hassan","Al Ahly","Zamalek","Free","The Al Ahly twins in white"),
 ("Tamer Abdel Hamid","El Mansoura","Zamalek","—","Midfield"),
 ("Walid Salah Abdel Latif","El Mansoura","Zamalek","—","Forward"),
 ("Hazem Emam","Udinese","Zamalek","Loan · 6 months","Playmaker"),
 ("Paulo Wanchope","Derby","Manchester City","—","Forward"),
 ("Alf Inge Håland","Leeds","Manchester City","—","Midfield"),
]

def market_table():
    rows = ""
    for p, f, t, fee, why in MARKET:
        rows += f"<tr><td class='p'>{p}</td><td class='m'>{f}</td><td class='m'>{t}</td><td class='f'>{fee}</td><td class='w'>{why}</td></tr>"
    return f"""<table class="mkt">
      <thead><tr><th style="width:22%">Player</th><th style="width:16%">From</th><th style="width:16%">To</th><th style="width:12%">Fee</th><th>Why it mattered</th></tr></thead>
      <tbody>{rows}</tbody></table>"""

def match_rows(ms):
    out = ""
    for d, comp, m, kind, dur, url, cls in ms:
        out += f"""<div class="match">
        <div class="d">{d}</div>
        <div class="t"><a href="{url}" target="_blank" rel="noopener">{m}</a></div>
        <div class="c">{comp}</div>
        <div class="b {cls}">{kind}{' · '+dur if dur not in ('—','') else ''}</div>
        <a class="go" href="{url}" target="_blank" rel="noopener">Watch &#8599;</a>
      </div>"""
    return out

def calendar():
    items = [
      ("Before the season","Africa Cup of Nations 2000","22 Jan — 13 Feb 2000 · Ghana & Nigeria"),
      ("Before the season","Euro 2000","10 Jun — 2 Jul 2000 · Belgium & Netherlands"),
      ("Inside the season","Olympic football, Sydney","September 2000"),
      ("Inside the season","World Cup 2002 qualifying","7 Apr 2000 — 29 Jul 2001"),
      ("Inside the season","AFCON 2002 qualifying","Through 2000 and 2001"),
      ("End of the season","Confederations Cup 2001","30 May — 10 Jun 2001 · Korea & Japan"),
      ("After the season","Africa Cup of Nations 2002","19 Jan — 10 Feb 2002 · Mali"),
      ("After the season","World Cup 2002","31 May — 30 Jun 2002 · Korea & Japan"),
    ]
    out = "".join(f'<div class="c"><div class="w">{w}</div><div class="n">{n}</div><div class="d">{d}</div></div>' for w,n,d in items)
    return f'<div class="cal">{out}</div>'

def stage_index():
    rows = [
      ("01","The opening","now"),
      ("02","October — November 2000",""),
      ("03","December — January",""),
      ("04","February — March 2001",""),
      ("05","April — May 2001",""),
    ]
    out = ""
    for i,t,state in rows:
        cls = "now" if state else ""
        tag = f'<span class="tag">You are here</span>' if state else ''
        out += f'<div class="{cls}"><span class="i">{i}</span><span>{t}</span>{tag}</div>'
    return f"""<div class="stage-index">
      <div class="k">This season · five stages</div>{out}
    </div>"""

def build_season():
    body = f"""
<section class="season-head">
  <div>
    <div class="kicker"><div class="rule"></div><span>Season One — The Opening</span></div>
    <h1>2000<em>/01</em></h1>
    <div class="standfirst">Seven clubs, every competition, read in the order it happened.</div>
  </div>
  {stage_index()}
</section>

<div class="dateline">
  <div>Stage <b>01</b> · 5 August — 27 September 2000</div>
  <div>Every competition of the season</div>
  <div><b>Every result</b> in the open</div>
</div>

<div class="wrap">
  <div class="sec-head" id="competitions">
    <div class="no">01</div><h2>Every competition of 2000/01</h2><div class="fill"></div>
    <div class="meta">{sum(1 for c in COMPS if c['status']=='open')} open · {sum(1 for c in COMPS if c['status']=='mapped')} mapped</div>
  </div>
  {competitions_section()}

  <div class="sec-head">
    <div class="no">02</div><h2>Before the first whistle</h2><div class="fill"></div>
    <div class="meta">Summer 2000</div>
  </div>
  {picture()}

  <div class="sec-head" id="clubs">
    <div class="no">03</div><h2>The seven, as they stood</h2><div class="fill"></div>
    <div class="meta">Managers · squads · expectations</div>
  </div>
  {club_blocks()}

  <div class="sec-head" id="market">
    <div class="no">04</div><h2>Summer 2000 — the market</h2><div class="fill"></div>
    <div class="meta">26 deals</div>
  </div>
  {market_table()}

  <div class="sec-head" id="matches">
    <div class="no">05</div><h2>The first matches</h2><div class="fill"></div>
    <div class="meta">15 links · checked 23 Dec 2026</div>
  </div>
  {match_rows(MATCHES)}
  <div class="note">
    <div class="k">Spoilers</div>
    <p>YouTube titles and thumbnails give results away. Open the link without reading the title and without enlarging the thumbnail, or play the video straight from the link. Nothing on this page tells you a score.</p>
  </div>

  <div class="sec-head">
    <div class="no">06</div><h2>The clock around the season</h2><div class="fill"></div>
    <div class="meta">What sat before, inside and after</div>
  </div>
  {calendar()}

  <div class="next">
    <div>
      <div class="k">Stage 02</div>
      <h3>October — November 2000</h3>
      <p>The season starts to show who is serious: the first clásico at Camp Nou on 21 October, the Champions League second group stage, Zamalek's African run into the semi-final, and the first managerial changes in the Premier League.</p>
    </div>
    <div class="lock"><b>Locked</b>Opens when you say stage 01 is done</div>
  </div>
</div>
"""
    open(os.path.join(OUT, "season-2000-01.html"), "w").write(page("Season 2000/01 — Anno Zero", body + REVEAL_JS, active="season"))

# ---------------- competition pages
def build_comps():
    os.makedirs(os.path.join(OUT, "c"), exist_ok=True)
    for c in COMPS:
        if c["status"] != "open":
            continue
        facts = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in c.get("facts", []))
        matches = ""
        if c.get("matches"):
            matches = f"""
      <div class="sec-head"><div class="no">02</div><h2>Matches with a link</h2><div class="fill"></div>
        <div class="meta">{len(c['matches'])} links</div></div>
      {match_rows(c['matches'])}
"""
        body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>{c['group']}</span></div>
  <h1>{c['name']}</h1>
  <div class="comp-sub">{c['format']}</div>
  <div class="facts-row">{facts}</div>
</section>
<div class="wrap">
  <div class="sec-head"><div class="no">01</div><h2>What this competition was</h2><div class="fill"></div>
    <div class="meta">2000/01</div></div>
  <p class="lede">{c['intro']}</p>
  <div class="note"><div class="k">Coverage</div><p>{c['note']}</p></div>
  {matches}
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3>
      <p>Every competition of the season, the seven clubs and the opening matches.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
        doc = page(f"{c['name']} 2000/01 — Anno Zero", body + REVEAL_JS, root="../", active="season")
        open(os.path.join(OUT, "c", c["id"] + ".html"), "w").write(doc)


REVEAL_JS = """
<script>
  document.addEventListener('click', e => {
    const s = e.target.closest('.score');
    if (s) {
      s.classList.toggle('on');
      if (s.classList.contains('on')) {
        const v = s.dataset.score;
        s.querySelector('.v').textContent = v ? v : '—';
        s.querySelector('.k').textContent = v ? '' : 'not verified';
      } else {
        s.querySelector('.v').textContent = '—';
        s.querySelector('.k').textContent = 'Result';
      }
      return;
    }
    const all = e.target.closest('.reveal-all');
    if (all) {
      const on = all.classList.toggle('on');
      all.textContent = on ? 'Hide all results' : 'Show all results';
      document.querySelectorAll('.score').forEach(s => {
        s.classList.toggle('on', on);
        const v = s.dataset.score;
        s.querySelector('.v').textContent = '—';
        s.querySelector('.k').textContent = on ? (v ? '' : 'not verified') : 'Tap to see';
        if (on && v) s.querySelector('.v').textContent = v;
      });
    }
  });
</script>
"""

# ---------------------------------------------------------------- premier league, full season
PL_TABLE = [
 (1,"Manchester United","C",24,8,6,79,31,80),
 (2,"Arsenal","",20,10,8,63,38,70),
 (3,"Liverpool","",20,9,9,71,39,69),
 (4,"Leeds United","",20,8,10,64,43,68),
 (5,"Ipswich Town","",20,6,12,57,42,66),
 (6,"Chelsea","",17,10,11,68,45,61),
 (7,"Sunderland","",15,12,11,46,41,57),
 (8,"Aston Villa","",13,15,10,46,43,54),
 (9,"Charlton Athletic","",14,10,14,50,57,52),
 (10,"Southampton","",14,10,14,40,48,52),
 (11,"Newcastle United","",14,9,15,44,50,51),
 (12,"Tottenham Hotspur","",13,10,15,47,54,49),
 (13,"Leicester City","",14,6,18,39,51,48),
 (14,"Middlesbrough","",9,15,14,44,44,42),
 (15,"West Ham United","",10,12,16,45,50,42),
 (16,"Everton","",11,9,18,45,59,42),
 (17,"Derby County","",10,12,16,37,59,42),
 (18,"Manchester City","R",8,10,20,41,65,34),
 (19,"Coventry City","R",8,10,20,36,63,34),
 (20,"Bradford City","R",5,11,22,30,70,26),
]

PL_SCORERS = [
 (1,"Jimmy Floyd Hasselbaink","Chelsea",23),
 (2,"Marcus Stewart","Ipswich Town",19),
 (3,"Thierry Henry","Arsenal",17),
 (3,"Mark Viduka","Leeds United",17),
 (5,"Michael Owen","Liverpool",16),
 (6,"Teddy Sheringham","Manchester United",15),
 (7,"Emile Heskey","Liverpool",14),
 (7,"Kevin Phillips","Sunderland",14),
 (9,"Alen Bokšić","Middlesbrough",12),
 (10,"Jonatan Johansson","Charlton Athletic",11),
]

PL_STORY = [
 "Manchester United won the title with <b>80 points</b>, ten clear of Arsenal, and it was their third in a row. They lost six matches doing it and still finished eight points better than anyone else could manage.",
 "The story of the season was <b>Ipswich Town</b>. Promoted the summer before, they finished fifth on 66 points, above Chelsea and Sunderland, and their striker Marcus Stewart scored 19 — second only to Hasselbaink.",
 "None of the top six clubs had an English manager. The highest-placed English manager was Peter Reid, whose Sunderland side spent most of the year around the European places and finished seventh.",
 "At the bottom, <b>Manchester City, Coventry City and Bradford City</b> went down. Bradford won five matches all season and scored 30 goals. Derby County stayed up on 42 points in a four-way tie with Everton, West Ham and Middlesbrough, separated only by goal difference.",
 "Liverpool finished third and, away from the league, won the FA Cup, the League Cup and the UEFA Cup — a treble of the cups in the same season.",
]

PL_JS = """
<script>
document.addEventListener('click', e => {
  const btn = e.target.closest('.score');
  if (btn) {
    const on = btn.classList.toggle('on');
    const v = btn.dataset.score || '';
    btn.querySelector('.v').textContent = on ? (v || '—') : '—';
    btn.querySelector('.k').textContent = on ? (v ? 'Result' : 'not verified') : 'Tap to see';
    const pm = btn.closest('.pm'); if (pm) pm.classList.toggle('on', on);
    return;
  }
  const all = e.target.closest('.reveal-all');
  if (all) {
    const on = all.classList.toggle('on');
    all.textContent = on ? 'Hide all results' : 'Show all results';
    document.querySelectorAll('.pm').forEach(pm => {
      pm.classList.toggle('on', on);
      const s = pm.querySelector('.score'); if (!s) return;
      s.classList.toggle('on', on);
      const v = s.dataset.score || '';
      s.querySelector('.v').textContent = on ? (v || '—') : '—';
      s.querySelector('.k').textContent = on ? (v ? 'Result' : 'not verified') : 'Tap to see';
    });
    return;
  }
  const tb = e.target.closest('.reveal-tbl');
  if (tb) {
    const g = tb.closest('.covgroup');
    const on = g.classList.toggle('revealed');
    tb.textContent = on ? 'Cover it again' : tb.dataset.label;
    const body = g.querySelector('tbody[data-sortable]');
    if (body) {
      const rows = [...body.querySelectorAll('tr')];
      rows.sort((a, b) => on ? (+a.dataset.pos - +b.dataset.pos) : a.dataset.name.localeCompare(b.dataset.name));
      rows.forEach(r => body.appendChild(r));
    }
  }
});

function plTableAfter(n) {
  const st = {};
  PLDATA.teams.forEach(t => st[t] = {p:0,w:0,d:0,l:0,gf:0,ga:0,pts:0});
  PLDATA.rounds.forEach(r => {
    if (r.n > n) return;
    r.matches.forEach(([h,a,hs,as]) => {
      const H = st[h], A = st[a];
      H.p++; A.p++; H.gf += hs; H.ga += as; A.gf += as; A.ga += hs;
      if (hs > as) { H.w++; A.l++; H.pts += 3; }
      else if (hs < as) { A.w++; H.l++; A.pts += 3; }
      else { H.d++; A.d++; H.pts++; A.pts++; }
    });
  });
  const rows = Object.keys(st).map(t => Object.assign({t: t, gd: st[t].gf - st[t].ga}, st[t]));
  rows.sort((x,y) => y.pts - x.pts || y.gd - x.gd || y.gf - x.gf || x.t.localeCompare(y.t));
  rows.forEach((r,i) => r.pos = i + 1);
  return rows;
}

function plRenderStand(host) {
  if (host.dataset.done) return;
  const n = +host.dataset.r;
  const rows = plTableAfter(n);
  let h = '<table class="pl-tbl gw"><thead><tr><th class="l">#</th><th class="l">Club</th><th>P</th><th>W</th><th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th>Pts</th></tr></thead><tbody>';
  rows.forEach(r => {
    const gd = r.gd > 0 ? '+' + r.gd : r.gd;
    h += '<tr><td class="pos">' + r.pos + '</td><td class="l">' + r.t + '</td>'
      + '<td>' + r.p + '</td><td>' + r.w + '</td><td>' + r.d + '</td><td>' + r.l + '</td>'
      + '<td>' + r.gf + '</td><td>' + r.ga + '</td><td>' + gd + '</td><td class="pts">' + r.pts + '</td></tr>';
  });
  h += '</tbody></table>';
  host.innerHTML = h;
  host.dataset.done = '1';
}

document.addEventListener('toggle', e => {
  const d = e.target;
  if (d && d.matches && d.matches('details.rnd') && d.open) {
    const host = d.querySelector('.gw-stand');
    if (host) plRenderStand(host);
  }
}, true);

window.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('details.rnd[open] .gw-stand').forEach(plRenderStand);
  // a watch link inside a match row must open the video, not expand the row
  document.querySelectorAll('details.pm summary a').forEach(a =>
    a.addEventListener('click', e => e.stopPropagation()));
});
</script>
"""

PL_CLUBS = [
 ("Arsenal","Highbury","38,419"),
 ("Aston Villa","Villa Park","42,573"),
 ("Bradford City","Valley Parade","25,136"),
 ("Charlton Athletic","The Valley","20,043"),
 ("Chelsea","Stamford Bridge","42,055"),
 ("Coventry City","Highfield Road","23,489"),
 ("Derby County","Pride Park","33,597"),
 ("Everton","Goodison Park","40,569"),
 ("Ipswich Town","Portman Road","30,300"),
 ("Leeds United","Elland Road","40,242"),
 ("Leicester City","Filbert Street","22,000"),
 ("Liverpool","Anfield","45,522"),
 ("Manchester City","Maine Road","35,150"),
 ("Manchester United","Old Trafford","68,174"),
 ("Middlesbrough","Riverside Stadium","35,049"),
 ("Newcastle United","St James' Park","52,387"),
 ("Southampton","The Dell","15,200"),
 ("Sunderland","Stadium of Light","49,000"),
 ("Tottenham Hotspur","White Hart Lane","36,240"),
 ("West Ham United","Boleyn Ground","35,647"),
]

def parse_goals(seg):
    """'Andy Hunt 10, John Robinson 42pen, Mario Stanic 78, 90' ->
    [{'name':'Andy Hunt','mins':[('10','')]}, ...]"""
    out, cur = [], None
    for chunk in (seg or "").split(","):
        c = chunk.strip()
        if not c:
            continue
        m = re.match(r"^(\d+)(pen|og)?$", c)
        if m and cur:
            cur["mins"].append((m.group(1), m.group(2) or ""))
            continue
        mm = re.match(r"^(.*?)\s+(\d+)(pen|og)?$", c)
        if mm:
            cur = {"name": mm.group(1).strip(), "mins": [(mm.group(2), mm.group(3) or "")]}
        else:
            cur = {"name": c, "mins": []}
        out.append(cur)
    return out

def goal_lines(players, side):
    """Home goals read '10' Andy Hunt' toward the score; away goals mirror it."""
    if not players:
        return ""
    rows = ""
    for p in players:
        mins = ", ".join(f"{mi}&#8242;{' ' + t if t else ''}" for mi, t in p["mins"])
        nm = p["name"].replace("&", "&amp;")
        rows += f'<span class="g">{nm}<i>{mins}</i></span>'
    return rows

def _fd(d):
    if not d: return ""
    p = d.split()
    return f"{p[1]} {p[0]}" if len(p) == 2 else d

CREST = {
 "Arsenal":"arsenal","Aston Villa":"aston-villa","Bradford City":"bradford","Charlton Athletic":"charlton",
 "Chelsea":"chelsea","Coventry City":"coventry","Derby County":"derby","Everton":"everton",
 "Ipswich Town":"ipswich","Leeds United":"leeds","Leicester City":"leicester","Liverpool":"liverpool",
 "Manchester City":"man-city","Manchester United":"man-utd","Middlesbrough":"middlesbrough",
 "Newcastle United":"newcastle","Southampton":"southampton","Sunderland":"sunderland",
 "Tottenham Hotspur":"tottenham","West Ham United":"west-ham",
 "Real Madrid":"real-madrid","Zamalek":"zamalek",
 "Sparta Prague":"sparta-prague","Monaco":"monaco","Bayer Leverkusen":"leverkusen","Bayern Munich":"bayern",
 "Besiktas":"besiktas","Deportivo La Coruña":"deportivo","Dynamo Kyiv":"dynamo-kyiv","Barcelona":"barcelona",
 "Galatasaray":"galatasaray","Hamburger SV":"hamburg","Helsingborg":"helsingborg","Juventus":"juventus",
 "Lazio":"lazio","AC Milan":"milan","Olympiacos":"olympiacos","Lyon":"lyon","PSV Eindhoven":"psv",
 "Panathinaikos":"panathinaikos","Paris Saint-Germain":"psg","Anderlecht":"anderlecht","Rangers":"rangers",
 "Rosenborg":"rosenborg","Heerenveen":"heerenveen","Sturm Graz":"sturm-graz","Shakhtar Donetsk":"shakhtar",
 "Spartak Moscow":"spartak","Sporting CP":"sporting","Valencia":"valencia",
}

FULLNAME = {
 "Arsenal":"Arsenal","Aston Villa":"Aston Villa","Bradford":"Bradford City","Charlton":"Charlton Athletic",
 "Chelsea":"Chelsea","Coventry":"Coventry City","Derby":"Derby County","Everton":"Everton",
 "Ipswich":"Ipswich Town","Leeds":"Leeds United","Leicester":"Leicester City","Liverpool":"Liverpool",
 "Man City":"Manchester City","Man Utd":"Manchester United","Middlesbrough":"Middlesbrough",
 "Newcastle":"Newcastle United","Southampton":"Southampton","Sunderland":"Sunderland",
 "Tottenham":"Tottenham Hotspur","West Ham":"West Ham United",
}
def fullname(club):
    return FULLNAME.get(club, club)

DARK_CRESTS = {"derby", "tottenham", "juventus"}

def crest(club, root="../", cls="crest"):
    slug = CREST.get(club)
    if slug and os.path.exists(os.path.join(OUT, "assets", "crests", slug + ".png")):
        extra = " cd" if slug in DARK_CRESTS else ""
        return f'<img class="{cls}{extra}" src="{root}assets/crests/{slug}.png" alt="" loading="lazy">'
    words = [w for w in club.replace("-", " ").replace("(", " ").replace(")", " ").split() if w and w[0].isalnum()]
    init = "".join(w[0] for w in words[:2]).upper() if words else "?"
    return f'<span class="{cls} mono" aria-hidden="true">{init}</span>'

def _pl_links():
    full, hi = {}, {}
    short = {"Manchester United":"Man Utd","Manchester City":"Man City"}
    for d, comp, m, kind, dur, url, cls in MATCHES:
        if comp != "Premier League":
            continue
        h, a = [x.strip() for x in m.split(" v ")]
        h, a = short.get(h, h), short.get(a, a)
        if kind.lower().startswith("full match"):
            full[(h, a)] = (url, kind, dur)
        else:
            hi[(h, a)] = (url, kind, dur)
    return full, hi

# verified watch links for the opening round: label says exactly what the video is
PL_WATCH = {
 ("Charlton","Man City"): {"hl": ("https://youtu.be/4lWFabbA_O4", "Extended highlights", "22:01", "")},
 ("Chelsea","West Ham"): {"hl": ("https://youtu.be/WB3raL7oMM0", "Clip", "0:25", "clip")},
 ("Coventry","Middlesbrough"): {"hl": ("https://youtu.be/dxEqjNdKF9U", "Highlights", "5:02", "")},
 ("Derby","Southampton"): {"hl": ("https://youtu.be/im6cC_DnnTI", "Goals", "2:06", "clip")},
 ("Leeds","Everton"): {"hl": ("https://youtu.be/vmDajw61GEQ", "Clip", "0:28", "clip")},
 ("Leicester","Aston Villa"): {"hl": ("https://youtu.be/-2o2BX1fbhQ", "Clip", "0:50", "clip")},
 ("Liverpool","Bradford"): {"hl": ("https://youtu.be/-lXmMf0ZpRk", "Goals", "1:47", "clip")},
 ("Sunderland","Arsenal"): {"full": ("https://youtu.be/64QCfpsnyYc", "Full match", "1:37:47", ""),
                            "hl": ("https://youtu.be/_ARMndCzm30", "Highlights", "6:41", "")},
 ("Tottenham","Ipswich"): {"hl": ("https://youtu.be/3HwocAGSKsM", "Highlights", "4:01", "")},
 ("Man Utd","Newcastle"): {"full": ("https://youtu.be/wfUlLzbXT-k", "Full match", "1:37:16", ""),
                           "hl": ("https://youtu.be/BR8shaKGYE0", "Extended highlights", "21:52", "")},
}

def wbtn(entry, missing):
    if not entry:
        return f'<span class="wl off">{missing}</span>'
    url, label, dur, kind = entry
    cls = "wl on" + (" clip" if kind == "clip" else "")
    dur_html = f'<i>{dur}</i>' if dur else ""
    return (f'<a class="{cls}" href="{url}" target="_blank" rel="noopener">'
            f'{label}{dur_html} &#8599;</a>')


# ---------------------------------------------------------------- Champions League 2000/01
CL_NAME = {
 "Spartak Moskva":"Spartak Moscow","Sporting CP (Lisboa)":"Sporting CP","Bayer Leverkusen":"Bayer Leverkusen",
 "Real Madrid":"Real Madrid","Arsenal":"Arsenal","Lazio":"Lazio","Shakhtar Donetsk":"Shakhtar Donetsk",
 "AC Sparta Praha":"Sparta Prague","Feyenoord":"Feyenoord","Bayern München":"Bayern Munich",
 "PSV (Eindhoven)":"PSV Eindhoven","Panathinaikos":"Panathinaikos","Deportivo (La Coruña)":"Deportivo La Coruña",
 "Deportivo La Coruña":"Deportivo La Coruña","Paris Saint-Germain":"Paris Saint-Germain","Milan AC":"AC Milan",
 "Milan":"AC Milan","Galatasaray":"Galatasaray","SK Sturm Graz":"Sturm Graz","AS Monaco":"Monaco",
 "Rosenborg BK":"Rosenborg","Helsingborg IF":"Helsingborg","RSC Anderlecht":"Anderlecht",
 "Manchester United":"Manchester United","Valencia CF":"Valencia","Leeds United":"Leeds United",
 "Dynamo Kyiv":"Dynamo Kyiv","Olympique Lyonnais":"Lyon","Besiktas":"Besiktas","FC Barcelona":"Barcelona",
 "Juventus":"Juventus","Hamburger SV":"Hamburger SV","SC Heerenveen":"Heerenveen","Olympiakos (Peraías)":"Olympiacos",
 "Rangers":"Rangers",
}
def clname(t):
    return CL_NAME.get(t, t)

def cl_goals(players, side):
    if not players: return ""
    rows = ""
    for p in players:
        mins = ", ".join(f"{m}&#8242;{' ' + f if f else ''}" for m, f in p["m"])
        nm = p["n"].replace("&", "&amp;")
        rows += f'<span class="g">{nm}<i>{mins}</i></span>'
    return rows

WATCH = {
 # ---- Egyptian Premier League 2000/01 ----
 ("Zamalek","Al Ahly"): [("Highlights","6:54","i_AuSkGL5qs","hi"),("Highlights","11:53","y_vtdgzMfSo","hi"),
                         ("Highlights","31:02","_lAdlecgjbI","hi"),("Highlights","18:11","UZMqzNOrwQ4","hi"),
                         ("Full match · leg not stated","1:35:01","vkzbLrfDOHM","full"),
                         ("Full match · leg not stated","2:37:08","yujKSwLxpls","full"),
                         ("Full match · leg not stated","1:36:38","3kS-xrSVnQg","full")],
 ("Al Ahly","Zamalek"): [("Highlights","13:07","rAjyTDTOwJA","hi")],
 ("Zamalek","Al Tersana"): [("Highlights","8:24","0eUEi6ElrCg","hi")],
 ("Zamalek","Qanat"): [("Highlights","6:38","Lq5i7CHnpQM","hi")],
 ("Qanat","Zamalek"): [("Highlights","6:44","BozJsC0fX0w","hi")],
 ("Zamalek","Dina Farms"): [("Highlights","19:22","6kB1Io9YHSw","hi")],
 ("Zamalek","Koroum"): [("Highlights","8:37","keIItzHSYBY","hi")],
 ("Zamalek","Al Masry"): [("Highlights","12:41","pls4QrvAok0","hi")],
 ("Al Masry","Zamalek"): [("Highlights","9:27","KvPyJSWurVk","hi")],
 ("Al Mehalla","Al Ahly"): [("Highlights","10:22","rOHC56POjkk","hi")],
 ("Qanat","Al Ahly"): [("Highlights","6:42","avPyqvRrgA0","hi")],
 ("Al Ahly","Ismaily"): [("Highlights","8:22","kgxgCgoFi3w","hi")],
 ("Ismaily","Zamalek"): [("Full match","1:34:17","MgmikkOqezE","full"),("Full match","1:35:22","5UElXbAp4GA","full"),
                         ("Full match","1:37:13","sClkmcMD644","full")],
 ("Zamalek","Ismaily"): [("Highlights","11:29","eTnRF-YHqLs","hi"),("Highlights","4:38","MfClp0Xymxc","hi")],
 ("Sohag Railways","Zamalek"): [("Goals","1:22","ePLPs5_uYUI","clip")],
 ("Ittihad Alexandria","Zamalek"): [("Full match","1:30:44","U5ZRcrK_ZPA","full")],
 # ---- Champions League 2000/01 ----
 ("Manchester United","Bayern Munich"): [("Extended highlights","9:28","psTZZKdzkP0","hi")],
 ("Bayern Munich","Manchester United"): [("Clip","2:09","aVUa9CdYYyg","clip")],
 ("Real Madrid","Bayern Munich"): [("Clip","0:31","6j7ZVWEgw78","clip")],
 ("Bayern Munich","Real Madrid"): [("Clip","0:39","fzLIDPO5frg","clip")],
 ("Valencia","Leeds United"): [("Full match","1:41:45","x2pJYAXO1Jo","full")],
 # ---- La Liga 2000/01 ----
 ("Barcelona","Real Madrid"): [("Highlights","5:39","UfkYjE84-LQ","hi"),("Full match","1:43:16","lVnXC5GRz4c","full")],
 ("Real Madrid","Barcelona"): [("Goals &amp; highlights","15:56","OrS8hfkFPmY","hi")],
 ("Deportivo La Coru\u00f1a","Real Madrid"): [("Goals &amp; highlights","25:28","Wevzag7neo8","hi")],
}

def cl_row(n, d, h, a, hs, as_, hht, aht, hg, ag, extra=""):
    ht = ""
    if hht != "" and aht != "":
        ht = f'<span class="pm-htk">HT</span> {hht}&#8211;{aht}'
    gh_html = cl_goals(hg, 'h') or ('<span class="g">No goals</span>' if str(hs) == '0' else '<span class="g">Scorers not in the source</span>')
    ga_html = cl_goals(ag, 'a') or ('<span class="g">No goals</span>' if str(as_) == '0' else '<span class="g">Scorers not in the source</span>')
    detail = f"""<div class="pm-more">
            <div class="pm-gh"><span class="gt">{h}</span>{gh_html}</div>
            <div class="pm-ht">{d}{(" &#183; " if d and ht else "")}{ht}</div>
            <div class="pm-ga"><span class="gt">{a}</span>{ga_html}</div>
          </div>"""
    links = WATCH.get((h, a))
    if links:
        btns = "".join(wbtn((f"https://youtu.be/{vid}", label, dur, kind), "") for label, dur, vid, kind in links)
        wrap_open, wrap_close = '<div class="pm-wrap">', f'<div class="pm-watch">{btns}</div></div>'
    else:
        wrap_open, wrap_close = "", ""
    return f"""{wrap_open}<details class="pm nowatch">
          <summary>
            <div class="pm-n">{n}</div>
            <div class="pm-h"><span class="pm-tn">{h}</span>{crest(h, cls='pm-cr')}</div>
            <div class="pm-sc">{hs}&#8211;{as_}</div>
            <div class="pm-a">{crest(a, cls='pm-cr')}<span class="pm-tn">{a}</span></div>
            <div class="pm-caret">&#9656;</div>
          </summary>
          {detail}
        </details>{wrap_close}"""

def cl_table(rows):
    out = '<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
    for i, r in enumerate(rows, 1):
        gd = r["gf"] - r["ga"]
        out += (f'<tr><td class="pos">{i}</td><td class="l"><span class="cnm">{crest(clname(r["team"]))}{clname(r["team"])}</span></td>'
                f'<td>{r["p"]}</td><td>{r["w"]}</td><td>{r["d"]}</td><td>{r["l"]}</td>'
                f'<td>{r["gf"]}</td><td>{r["ga"]}</td><td>{gd:+d}</td><td class="pts">{r["pts"]}</td></tr>')
    return out + "</tbody></table>"

def cl_group(g, idx):
    rows = ""
    last_d = None
    for i, m in enumerate(g["matches"], 1):
        if m["d"] != last_d:
            rows += f'<div class="md-div"><span>{m["d"]}</span></div>'
            last_d = m["d"]
        rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as"], m["hht"], m["aht"], m["hg"], m["ag"])
    return f"""<div class="grp">
      <div class="grp-head"><h3>Group {g['name']}</h3><div class="fill"></div><div class="meta">{len(g['matches'])} matches</div></div>
      {cl_table(g['table'])}
      <details class="rnd"><summary><span class="rn">The six matchdays</span><span class="rd">every result</span><span class="rc">{len(g['matches'])} matches</span></summary>
        <div class="gw-body">{rows}</div>
      </details>
    </div>"""


def watch_section(no, title, meta, rows, lead=""):
    out = [f'<div class="sec-head" id="watch"><div class="no">{no}</div><h2>{title}</h2><div class="fill"></div>'
           f'<div class="meta">{meta}</div></div>']
    if lead:
        out.append(f'<p class="lede">{lead}</p>')
    out.append('<div class="watchlist">')
    for r in rows:
        btns = "".join(wbtn((f"https://youtu.be/{vid}", label, dur, kind), "") for label, dur, vid, kind in r["links"])
        out.append(f'<div class="wrow"><div class="wfix"><span class="wt">{r["fix"]}</span>'
                   f'<span class="wc">{r["ctx"]}</span></div><div class="wb">{btns}</div></div>')
    out.append('</div>')
    return "".join(out)

CL_WATCH_ROWS = [
 {"fix":"Bayern Munich 1&#8211;1 Valencia","ctx":"The final · San Siro · 23 May 2001 · Bayern won 5&#8211;4 on penalties",
  "links":[("Full match","1:35:29","0P4Nev-JjBs","full"),("Highlights","1:58","imGy71tsgtQ","hi"),("Penalty shoot-out","11:24","U2zTwY64ZpM","clip")]},
 {"fix":"Valencia 3&#8211;0 Leeds United","ctx":"Semi-final, second leg · 8 May 2001",
  "links":[("Full match","1:41:45","x2pJYAXO1Jo","full")]},
 {"fix":"Manchester United 0&#8211;1 Bayern Munich","ctx":"Quarter-final, first leg · 3 April 2001",
  "links":[("Extended highlights","9:28","psTZZKdzkP0","hi")]},
 {"fix":"Bayern Munich 2&#8211;1 Manchester United","ctx":"Quarter-final, second leg · 18 April 2001",
  "links":[("Clip","2:09","aVUa9CdYYyg","clip")]},
 {"fix":"Real Madrid 0&#8211;1 Bayern Munich","ctx":"Semi-final, first leg · 1 May 2001",
  "links":[("Clip","0:31","6j7ZVWEgw78","clip")]},
 {"fix":"Bayern Munich 2&#8211;1 Real Madrid","ctx":"Semi-final, second leg · 9 May 2001",
  "links":[("Clip","0:39","fzLIDPO5frg","clip")]},
]

ES_WATCH_ROWS = [
 {"fix":"Barcelona 2&#8211;0 Real Madrid","ctx":"Round 6 · 21 October 2000 · Camp Nou",
  "links":[("Highlights","5:39","UfkYjE84-LQ","hi"),("Full match","1:43:16","lVnXC5GRz4c","full")]},
 {"fix":"Real Madrid 2&#8211;2 Barcelona","ctx":"Round 25 · 3 March 2001 · Bernab&#233;u",
  "links":[("Goals &amp; highlights","15:56","OrS8hfkFPmY","hi")]},
 {"fix":"Deportivo La Coru&#241;a 2&#8211;2 Real Madrid","ctx":"Round 24 · 24 February 2001",
  "links":[("Goals &amp; highlights","25:28","Wevzag7neo8","hi")]},
]

def build_champions_league():
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2001.json")))
    g1, g2, qf, sf, final = d["g1"], d["g2"], d["qf"], d["sf"], d["final"]

    # clubs
    seen, clubs = set(), []
    for g in g1:
        for t in g["table"]:
            nm = clname(t["team"])
            if nm not in seen:
                seen.add(nm); clubs.append(nm)
    clubs.sort()
    _plq = json.load(open(os.path.join(OUT, "data", "clubs_pl_squad.json")))
    _esq = json.load(open(os.path.join(OUT, "data", "clubs_es_squad.json")))
    def _cllink(c):
        sl = CREST.get(c)
        href = None
        if sl and c in _plq: href = f"club/{sl}.html"
        elif sl and c in _esq: href = f"club/es-{sl}.html"
        elif sl and os.path.exists(os.path.join(OUT, "data", "clubs_cl_squad.json")): href = f"club/cl-{sl}.html"
        if href:
            return f'<a class="cglink" href="{href}"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{c}</span></div></div></a>'
        return f'<div class="cg"><div class="cn2">{crest(c, root="../")}<span>{c}</span></div></div>'
    clubgrid = "".join(_cllink(c) for c in clubs)

    g1html = "".join(cl_group(g, i) for i, g in enumerate(g1, 1))
    g2html = "".join(cl_group(g, i) for i, g in enumerate(g2, 1))

    def two_legged(rows, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(rows, 1):
            h, a = clname(m["h"]), clname(m["a"])
            l1, l2 = m["l1"], m["l2"]
            agg = m["agg"].replace("*", "").replace("x", "").replace("y", "")
            out += f"""<div class="ko-pair">
              <div class="ko-head"><div class="ko-n">{i:02d}</div><div class="ko-t">{h} v {a}</div>
                <div class="ko-agg">{agg} on aggregate</div></div>
              {cl_row(1, 'first leg', h, a, l1[0], l1[1], '', '', m['hg'], m['ag'])}
              {cl_row(2, 'second leg', a, h, l2[1], l2[0], '', '', m['ag'], m['hg'])}
            </div>"""
        return out

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final · San Siro, Milan · 23 May 2001</div>
      <div class="fc-line">
        <div class="fc-t"><span>{clname(final['h'])}</span>{crest(clname(final['h']), root='../', cls='fc-cr')}</div>
        <div class="fc-sc">1&#8211;1</div>
        <div class="fc-t">{crest(clname(final['a']), root='../', cls='fc-cr')}<span>{clname(final['a'])}</span></div>
      </div>
      <div class="fc-sub">Bayern Munich won 5&#8211;4 on penalties after extra time</div>
      <div class="fc-goals"><span>Mendieta 3&#8242; pen</span><span>Effenberg 51&#8242; pen</span></div>
    </div>
    <div class="pm-watch" style="padding-left:0">{"".join(wbtn((f"https://youtu.be/{v}", l, d, k), "") for l, d, v, k in [("Full match","1:35:29","0P4Nev-JjBs","full"),("Highlights","1:58","imGy71tsgtQ","hi"),("Penalty shoot-out","11:24","U2zTwY64ZpM","clip")])}</div>"""

    facts = [("Clubs","32 in the group stage"),("Format","Two group stages, then knockout"),
             ("Opened","12 September 2000"),("Final","23 May 2001 · San Siro"),
             ("Champions","Bayern Munich")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs · two group stages · 13 knockout matches · 12 September 2000 — 23 May 2001</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">San Siro · 23 May 2001</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Bayern Munich and Valencia had already met in the group stage, and the final went the way the whole season had: no one giving an inch. Mendieta scored a third-minute penalty, Effenberg equalised from the spot just after the hour, and nothing else went in for seventy minutes. Bayern missed three of their first four penalties in the shootout and still won it, because Valencia missed three in a row at the end.</p>

  <div class="sec-head" id="clubs"><div class="no">03</div><h2>The 32 clubs</h2><div class="fill"></div>
    <div class="meta">Group stage entrants</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="sec-head" id="group1"><div class="no">03</div><h2>The first group stage</h2><div class="fill"></div>
    <div class="meta">8 groups · 96 matches</div></div>
  <p class="lede">Eight groups of four, home and away, six matchdays each. The top two in every group went into the second group stage; the third-placed teams dropped into the UEFA Cup.</p>
  {g1html}

  <div class="sec-head" id="group2"><div class="no">04</div><h2>The second group stage</h2><div class="fill"></div>
    <div class="meta">4 groups · 48 matches</div></div>
  <p class="lede">The sixteen survivors were drawn into four new groups. No one was eliminated here outright except by finishing bottom; the top two went to the quarter-finals. Real Madrid, Bayern, Leeds and Valencia came through.</p>
  {g2html}

  <div class="sec-head" id="knockout"><div class="no">05</div><h2>The knockout rounds</h2><div class="fill"></div>
    <div class="meta">Quarter-finals · semi-finals</div></div>
  {two_legged(qf, 'Quarter-finals')}
  {two_legged(sf, 'Semi-finals')}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>This page carries the two group stages and the knockout rounds: all 96 first-stage matches, all 48 second-stage matches, both legs of every quarter-final and semi-final, and the final. Not carried: the three qualifying rounds from July and August 2000 (96 clubs, 48 ties), lineups, attendance and minutes played. The competition had no single league table — the group tables above are the real standings — so the "final table" on this page is the final itself.</p></div>

  <div class="note"><div class="k">Sources</div>
    <p>Every result, half-time score, goalscorer and group table from the RSSSF archive of the 2000/01 European competitions, prepared by Jirí Slavík and Karel Stokkermans. Club crests from each club's Wikipedia infobox. No verified video links exist for this competition yet; where they are found they will be added match by match.</p></div>

  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3>
      <p>Every competition of the season, the seven clubs and the opening matches.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2000/01 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "champions-league.html"), "w").write(doc)
    print("champions league built:", len(clubs), "clubs,", len(g1), "+", len(g2), "groups")

def build_premier_league():
    import json
    rounds = json.load(open(os.path.join(OUT, "data", "pl2000.json")))
    # rounds
    full, hi = _pl_links()
    rout = ""
    for r in rounds:
        ds = " — ".join(_fd(d) for d in r["dates"]) if r["dates"] else ""
        ms = ""
        for i, m in enumerate(r["matches"], 1):
            sc = m["scorers"].replace("&", "&amp;")
            w = PL_WATCH.get((m["h"], m["a"]))
            if not w:
                w = {}
                f = full.get((m["h"], m["a"]))
                hgl = hi.get((m["h"], m["a"]))
                if f:
                    w["full"] = (f[0], "Full match", "" if f[2] in ("\u2014", "") else f[2], "")
                if hgl:
                    w["hl"] = (hgl[0], "Highlights", "" if hgl[2] in ("\u2014", "") else hgl[2], "")
            slots = wbtn(w.get("full"), "No full match") + wbtn(w.get("hl"), "No highlights")
            score_v = str(m['hs']) + "\u2013" + str(m['as'])
            segs = sc.split(";")
            hg = parse_goals(segs[0]) if sc else []
            ag = parse_goals(segs[1]) if len(segs) > 1 else []
            ht_chip = ""
            if m['ht']:
                ht_chip = '<span class="pm-htk">HT</span> ' + m['ht'].replace("-", "\u2013")
            detail = ""
            if not hg and not ag:
                detail = '<div class="pm-more"><div class="pm-gh"></div><div class="pm-ht">' + ht_chip + \
                         '</div><div class="pm-ga"><span class="none">Goalless</span></div></div>'
            else:
                detail = f"""<div class="pm-more">
            <div class="pm-gh">{goal_lines(hg, 'h')}</div>
            <div class="pm-ht">{ht_chip}</div>
            <div class="pm-ga">{goal_lines(ag, 'a')}</div>
          </div>"""
            ms += f"""<details class="pm">
          <summary>
            <div class="pm-n">{i:02d}</div>
            <div class="pm-h"><span class="pm-tn">{fullname(m['h'])}</span>{crest(fullname(m['h']), cls='pm-cr')}</div>
            <div class="pm-sc">{score_v}</div>
            <div class="pm-a">{crest(fullname(m['a']), cls='pm-cr')}<span class="pm-tn">{fullname(m['a'])}</span></div>
            <div class="pm-caret">&#9656;</div>
            <div class="pm-w">{slots}</div>
          </summary>
          {detail}
        </details>"""
        op = " open" if r["round"] == 1 else ""
        rid = ' id="gw1"' if r["round"] == 1 else ""
        rout += f"""<details class="rnd"{op}{rid}><summary><span class="rn">Gameweek {r['round']}</span><span class="rd">{ds}</span><span class="rc">{len(r['matches'])} matches</span></summary>
        <div class="gw-body">{ms}
          <div class="gw-stand" data-r="{r['round']}"><div class="stand-k">Table after gameweek {r['round']}</div></div>
        </div>
      </details>"""
    # table
    trows = ""
    for pos, club, flag, w, d, l, gf, ga, pts in PL_TABLE:
        cls = "rel" if flag == "R" else ""
        gd = gf - ga
        trows += f"""<tr class="{cls}"><td class="pos">{pos}</td><td class="l"><span class="cnm">{crest(club)}{club}</span></td>
          <td>38</td><td>{w}</td><td>{d}</td><td>{l}</td>
          <td>{gf}</td><td>{ga}</td><td>{gd:+d}</td><td class="pts">{pts}</td></tr>"""
    # scorers
    srows = ""
    for rank, name, club, goals in PL_SCORERS:
        srows += f"""<div class="scorer-row"><div class="n">{rank}</div>
          <div><div class="p">{name}</div><div class="c">{club}</div></div>
          <div class="g">{goals}</div></div>"""
    story = "".join(f"<p>{p}</p>" for p in PL_STORY)
    cg = ""
    for i, (club, ground, cap) in enumerate(PL_CLUBS, 1):
        sl = CREST.get(club, "")
        href = f' href="club/{sl}.html"' if sl else ""
        open_tag = f'<a class="cglink"{href}>' if href else "<div>"
        close_tag = "</a>" if href else "</div>"
        cg += f"""<div class="cg"><div class="no">{i:02d}</div>
          {open_tag}<div class="cn2">{crest(club)}<div class="n">{club}</div></div>
          <div class="g">{ground}<b>{cap}</b></div>{close_tag}</div>"""

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic · England</span></div>
  <h1>Premier League</h1>
  <div class="comp-sub">20 clubs · 38 rounds · 380 matches · 19 August 2000 — 19 May 2001</div>
  <a class="cta" href="#gw1" style="margin-top:26px"><span>Start at gameweek 1</span><span class="arrow">&#8594;</span></a>
  <div class="facts-row">
    <div class="fact"><div class="k">Clubs</div><div class="v">20</div></div>
    <div class="fact"><div class="k">Matches</div><div class="v">380, all present</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">19 August 2000</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">19 May 2001</div></div>
    <div class="fact"><div class="k">Champions</div><div class="v">Manchester United</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head"><div class="no">01</div><h2>The final table</h2><div class="fill"></div>
    <div class="meta">After gameweek 38 · the end of the season</div></div>
  <table class="pl-tbl">
    <thead><tr><th class="l">#</th><th class="l">Club</th><th>P</th><th>W</th><th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th>Pts</th></tr></thead>
    <tbody>{trows}</tbody>
  </table>

  <div class="sec-head"><div class="no">02</div><h2>The 20 clubs</h2><div class="fill"></div>
    <div class="meta">Grounds as they stood</div></div>
  <div class="clubgrid">{cg}</div>

  <div class="sec-head"><div class="no">03</div><h2>The 38 rounds</h2><div class="fill"></div>
    <div class="meta">380 matches · every result</div></div>
  <p class="lede">Every match of the season in the order it was played, with the score between the clubs. Tap any match for the half-time score and who scored.</p>
  <div class="rounds">{rout}</div>

  <div class="sec-head"><div class="no">04</div><h2>The scorers</h2><div class="fill"></div>
    <div class="meta">League goals only</div></div>
  <div class="scorers">{srows}</div>

  <div class="sec-head"><div class="no">05</div><h2>What the season was</h2><div class="fill"></div>
    <div class="meta">Spoils the ending</div></div>
  <details class="story">
    <summary>Read the season</summary>
    <div class="story-body">{story}</div>
  </details>

  <div class="note" style="margin-top:34px"><div class="k">Sources</div>
    <p>All 380 results and dates from the RSSSF archive of the 2000/01 English season, then cross-checked match by match against the openfootball England 2000/01 dataset: all 380 agree on scoreline and matchday, and the half-time scores come from that second source. The final table and the top-scorer list are cross-checked against Wikipedia's 2000–01 FA Premier League, and the goal totals reconcile exactly with the 380 results. What none of these carry: lineups, attendance, or the minutes played.</p></div>

  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3>
      <p>Every competition of the season, the seven clubs and the opening matches.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    import json as _json
    payload = {"teams": sorted({m["h"] for r in rounds for m in r["matches"]}),
               "rounds": [{"n": r["round"], "matches": [[m["h"], m["a"], m["hs"], m["as"]] for m in r["matches"]]} for r in rounds]}
    data_js = "<script>const PLDATA = " + _json.dumps(payload, ensure_ascii=False) + ";</script>"
    doc = page("Premier League 2000/01 — Anno Zero", body + data_js + PL_JS, root="../", active="season")
    open(os.path.join(OUT, "c", "premier-league.html"), "w").write(doc)


# ---------------- La Liga 2000/01 ----------------
ES_CREST = {
 "Real Madrid":"real-madrid","Deportivo La Coruña":"deportivo","Mallorca":"mallorca","Barcelona":"barcelona",
 "Valencia":"valencia","Celta Vigo":"celta","Villarreal":"villarreal","Málaga":"malaga","Espanyol":"espanyol",
 "Alavés":"alaves","Las Palmas":"las-palmas","Athletic Bilbao":"athletic","Real Sociedad":"sociedad",
 "Rayo Vallecano":"rayo","Osasuna":"osasuna","Valladolid":"valladolid","Zaragoza":"zaragoza","Oviedo":"oviedo",
 "Racing Santander":"racing","Numancia":"numancia",
}
CREST.update(ES_CREST)

def es_scorers(seg, hs=None, as_=None):
    """'Rivaldo 30, 36; Dario Silva 75' -> ([{'n','m'}], [{'n','m'}]) oriented to the scoreline."""
    seg = (seg or "").strip()
    if not seg: return [], []
    seg = seg.replace("(", " ").replace(")", " ")
    if ";" not in seg and re.search(r"\d\s*:\s*[A-Z]", seg):
        seg = re.sub(r"(\d)\s*:\s*(?=[A-Z])", r"\1;", seg)
    parts = [x for x in seg.split(";")]
    if len(parts) > 2:
        parts = [parts[0], ";".join(parts[1:])]
    sides = []
    for side in parts[:2]:
        players, cur = [], None
        for tok in side.replace(";", ",").split(","):
            tok = tok.strip()
            if not tok: continue
            mm = re.match(r"^(.*?)\s+(\d+)\s*(pen|og)?$", tok)
            if mm and mm.group(1).strip():
                cur = {"n": mm.group(1).strip(), "m": [(int(mm.group(2)), mm.group(3) or "")]}
                players.append(cur)
                continue
            m2 = re.match(r"^(\d+)\s*(pen|og)?$", tok)
            if m2 and cur:
                cur["m"].append((int(m2.group(1)), m2.group(2) or ""))
                continue
            # minute followed by a new name and another minute: "67 Jorge Lopez 41"
            m3 = re.match(r"^(\d+)\s+([A-Za-z][^,]*?)\s+(\d+)\s*(pen|og)?$", tok)
            if m3:
                if cur: cur["m"].append((int(m3.group(1)), ""))
                cur = {"n": m3.group(2).strip(), "m": [(int(m3.group(3)), m3.group(4) or "")]}
                players.append(cur)
                continue
            # a name with no minutes at all
            if re.match(r"^[A-Za-z]", tok):
                cur = {"n": tok, "m": []}
                players.append(cur)
        sides.append(players)
    while len(sides) < 2: sides.append([])
    a, b = sides[0], sides[1]
    def _n(pl): return sum(len(x["m"]) or (1 if x["m"] == [] else 0) for x in pl)
    ca, cb = _n(a), _n(b)
    if not b:
        if hs is not None and as_ is not None:
            if as_ and not hs: return [], a
            if hs and not as_: return a, []
            if ca == as_ and ca != hs: return [], a
        return a, []
    if hs is not None and as_ is not None and ca == as_ and cb == hs and not (ca == hs and cb == as_):
        return b, a
    return a, b

def es_notes(note):
    n = re.sub(r"\[[^\]]*\]", "", note or "").strip()
    n = n.replace("Qualifiying", "qualifying")
    return n

def es_table(rows, cls="pl-tbl"):
    out = (f'<table class="{cls}"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th><th>L</th>'
           '<th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>')
    for i, r in enumerate(rows, 1):
        gd = r["gf"] - r["ga"]
        out += (f'<tr><td class="pos">{i}</td><td class="l"><span class="cnm">{crest(r["team"])}{r["team"]}</span></td>'
                f'<td>{r["p"]}</td><td>{r["w"]}</td><td>{r["d"]}</td><td>{r["l"]}</td>'
                f'<td>{r["gf"]}</td><td>{r["ga"]}</td><td>{gd:+d}</td><td class="pts">{r["pts"]}</td></tr>')
    return out + "</tbody></table>"

def es_standings(played):
    st = {}
    for m in played:
        for t in (m["h"], m["a"]):
            st.setdefault(t, {"team": t, "p": 0, "w": 0, "d": 0, "l": 0, "gf": 0, "ga": 0, "pts": 0})
        h, a = st[m["h"]], st[m["a"]]
        h["p"] += 1; a["p"] += 1
        h["gf"] += m["hg"]; h["ga"] += m["ag"]
        a["gf"] += m["ag"]; a["ga"] += m["hg"]
        if m["hg"] > m["ag"]: h["w"] += 1; a["l"] += 1; h["pts"] += 3
        elif m["hg"] < m["ag"]: a["w"] += 1; h["l"] += 1; a["pts"] += 3
        else: h["d"] += 1; a["d"] += 1; h["pts"] += 1; a["pts"] += 1
    return sorted(st.values(), key=lambda r: (-r["pts"], -(r["gf"] - r["ga"]), -r["gf"], r["team"]))

def build_la_liga():
    import json
    d = json.load(open(os.path.join(OUT, "data", "es2001.json")))
    rounds, table = d["rounds"], d["table"]

    clubs = sorted(r["team"] for r in table)
    _esq = json.load(open(os.path.join(OUT, "data", "clubs_es_squad.json")))
    def _cglink(c):
        sl = CREST.get(c)
        if sl and c in _esq:
            return f'<a class="cglink" href="club/es-{sl}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{c}</span></div></div></a>'
        return f'<div class="cg"><div class="cn2">{crest(c, root="../")}<span>{c}</span></div></div>'
    clubgrid = "".join(_cglink(c) for c in clubs)

    def note_for(t):
        for r in table:
            if r["team"] == t: return es_notes(r.get("note", ""))
        return ""

    final_tbl = es_table(table)
    legend = ('<div class="legend"><span><b>1&#8211;4</b> Champions League</span>'
              '<span><b>5&#8211;6</b> UEFA Cup</span><span><b>18&#8211;20</b> Relegated</span></div>')

    played, rhtml = [], ""
    for r in rounds:
        for m in r["matches"]:
            played.append(m)
        rows_html, last_d = "", None
        for i, m in enumerate(r["matches"], 1):
            if m["d"] != last_d:
                rows_html += f'<div class="md-div"><span>{m["d"]}</span></div>'
                last_d = m["d"]
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            rows_html += cl_row(i, m["d"], m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        dates = [m["d"] for m in r["matches"] if m["d"]]
        span = dates[0] if len(set(dates)) == 1 else (f"{dates[0]} &#8211; {dates[-1]}" if dates else "")
        rhtml += f"""<details class="rnd" id="r{r['n']}">
        <summary><span class="rn">Round {r['n']}</span><span class="rd">{span}</span><span class="rc">10 matches</span></summary>
          <div class="gw-body">{rows_html}
            {"" if any(WATCH.get((m["h"], m["a"])) for m in r["matches"]) else '<div class="nowatch-note">No verified video for these ten matches yet.</div>'}
            <div class="tbl-after"><div class="k">The table after round {r['n']}</div>{es_table(es_standings(played))}</div>
          </div>
        </details>"""

    facts = [("Clubs", "20"), ("Rounds", "38"), ("Matches", "380"),
             ("Champions", "Real Madrid · 80 pts"), ("Relegated", "Oviedo, Racing, Numancia")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic · Spain</span></div>
  <h1>La<br>Liga</h1>
  <div class="comp-sub">20 clubs · 38 rounds · 380 matches · 9 September 2000 — 17 June 2001</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="table"><div class="no">01</div><h2>The final table</h2><div class="fill"></div>
    <div class="meta">Real Madrid · 80 points</div></div>
  {final_tbl}
  {legend}
  <p class="lede" style="margin-top:26px">Real Madrid won it with 80 points, eight clear of Deportivo, and the title was settled with two rounds to spare. Mallorca finished third, matching the best finish in their history. At the other end Oviedo, Racing Santander and Numancia went down.</p>

  <div class="sec-head" id="clubs"><div class="no">02</div><h2>The 20 clubs</h2><div class="fill"></div>
    <div class="meta">Every club of the season</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="sec-head" id="rounds"><div class="no">03</div><h2>The 38 rounds</h2><div class="fill"></div>
    <div class="meta">Every match · the table after each round</div></div>
  <p class="lede">Open a round for its ten fixtures, the scorers behind each score, and the table as it stood when that round finished.</p>
  {rhtml}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All 380 matches of the 2000/01 Primera División are on this page with their dates, scores and goalscorers, and every round carries the table as it stood afterwards. Not carried: lineups, attendance, minutes played, and video — no verified match video for this season's La Liga has been found yet. Espanyol v Real Sociedad in round 4 was abandoned at half-time (1-2) in torrential rain and completed on 18 October, only the second half played; the page shows the completed result.</p></div>

  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final table from the RSSSF archive of the Spanish 2000/01 season, prepared by José Vicente Tejedor Carnicero. Club crests from each club's Wikipedia infobox.</p></div>

  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3>
      <p>Every competition of the season, the seven clubs and the opening matches.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("La Liga 2000/01 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "la-liga.html"), "w").write(doc)
    print("la liga built:", len(clubs), "clubs,", len(rounds), "rounds")



# ---------------- Egyptian Premier League 2000/01 ----------------
EG_CREST = {"Zamalek":"zamalek","Al Ahly":"ahly","Ismaily":"ismaily","Al Masry":"masry",
 "Mokawloon al-Arab":"mokawloon","Al Mehalla":"mehalla","Al Tersana":"tersana","Qanat":"qanat",
 "Ittihad Alexandria":"ittihad","Mansoura":"mansoura","Koroum":"koroum","Sohag Railways":"sohag",
 "Dina Farms":"dina","Ma'aden":"maaden"}
CREST.update(EG_CREST)

EG_WATCH_ROWS = [
 {"fix":"Zamalek 1&#8211;1 Al Ahly","ctx":"Round 8 &#183; 16 November 2000 &#183; the first Cairo derby of the season",
  "links":[("Highlights","6:54","i_AuSkGL5qs","hi"),("Highlights","11:53","y_vtdgzMfSo","hi")]},
 {"fix":"Al Ahly 1&#8211;3 Zamalek","ctx":"Round 21 &#183; 2 March 2001 &#183; the second derby",
  "links":[("Highlights","13:07","rAjyTDTOwJA","hi")]},
 {"fix":"Zamalek 2&#8211;1 Ismaily","ctx":"Round 10 &#183; 19 December 2000",
  "links":[("Highlights","11:29","eTnRF-YHqLs","hi"),("Highlights","4:38","MfClp0Xymxc","hi")]},
 {"fix":"Al Ahly v Zamalek","ctx":"Cairo derby, season 2000/01 &#183; the upload does not say which of the two meetings",
  "links":[("Full match","1:35:01","vkzbLrfDOHM","full"),("Full match","2:37:08","yujKSwLxpls","full"),("Full match","1:36:38","3kS-xrSVnQg","full")]},
]

def build_egypt_pl():
    import json
    d = json.load(open(os.path.join(OUT, "data", "eg2001.json")))
    rounds, table = d["rounds"], d["table"]

    clubs = [r["team"] for r in table]
    _egq = json.load(open(os.path.join(OUT, "data", "clubs_eg_squad.json")))
    def _eglink(c):
        if c in _egq:
            sl = CREST.get(c) or re.sub(r"[^a-z0-9]+", "-", c.lower()).strip("-")
            return f'<a class="cglink" href="club/eg-{sl}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{c}</span></div></div></a>'
        return f'<div class="cg"><div class="cn2">{crest(c, root="../")}<span>{c}</span></div></div>'
    clubgrid = "".join(_eglink(c) for c in clubs)

    final_tbl = es_table(table)
    legend = ('<div class="legend"><span><b>1</b> Champions</span>'
              '<span><b>12&#8211;14</b> Relegated</span></div>')

    played, rhtml = [], ""
    for r in rounds:
        for m in r["matches"]:
            played.append(m)
        rows_html, last_d = "", None
        for i, m in enumerate(r["matches"], 1):
            if m["d"] != last_d:
                rows_html += f'<div class="md-div"><span>{m["d"]}</span></div>'
                last_d = m["d"]
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            rows_html += cl_row(i, m["d"], m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        dates = [m["d"] for m in r["matches"] if m["d"]]
        span = dates[0] if len(set(dates)) == 1 else (f"{dates[0]} &#8211; {dates[-1]}" if dates else "")
        rhtml += f"""<details class="rnd" id="r{r['n']}">
        <summary><span class="rn">Round {r['n']}</span><span class="rd">{span}</span><span class="rc">7 matches</span></summary>
          <div class="gw-body">{rows_html}
            {"" if any(WATCH.get((m["h"], m["a"])) for m in r["matches"]) else '<div class="nowatch-note">No verified video for these matches yet.</div>'}
            <div class="tbl-after"><div class="k">The table after round {r['n']}</div>{es_table(es_standings(played))}</div>
          </div>
        </details>"""

    facts = [("Clubs", "14"), ("Rounds", "26"), ("Matches", "182"),
             ("Champions", "Zamalek · 65 pts"), ("Relegated", "Dina Farms, Koroum, Sohag Railways")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic · Egypt</span></div>
  <h1>Egyptian<br>Premier League</h1>
  <div class="comp-sub">14 clubs · 26 rounds · 182 matches · 15 September 2000 — May 2001</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="table"><div class="no">01</div><h2>The final table</h2><div class="fill"></div>
    <div class="meta">Zamalek · 65 points</div></div>
  {final_tbl}
  {legend}
  <p class="lede" style="margin-top:26px">Zamalek won the league with 65 points from 26 matches, losing once, eight clear of Al Ahly. Al Masry finished third and Ismaily fourth. Dina Farms, Koroum and Sohag Railways went down.</p>

  <div class="sec-head" id="clubs"><div class="no">02</div><h2>The 14 clubs</h2><div class="fill"></div>
    <div class="meta">Every club of the season</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="sec-head" id="rounds"><div class="no">03</div><h2>The 26 rounds</h2><div class="fill"></div>
    <div class="meta">Every match · the table after each round</div></div>
  <p class="lede">Open a round for its seven fixtures, the scorers behind each score, and the table as it stood when that round finished.</p>
  {rhtml}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All 182 matches of the 2000/01 Egyptian Premier League are on this page with their dates, scores and goalscorers, and every round carries the table as it stood afterwards. Not carried: lineups, attendance, minutes played, and video — no verified match video for this season has been found yet. Some clubs have no crest on the page because no usable badge file exists for them; their names stand alone rather than carrying a guessed badge.</p></div>

  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final table from the RSSSF archive of the Egyptian 2000/01 season. Club crests from each club's Wikipedia entry.</p></div>

  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3>
      <p>Every competition of the season, the seven clubs and the opening matches.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Egyptian Premier League 2000/01 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "egyptian-premier-league.html"), "w").write(doc)
    print("egypt built:", len(clubs), "clubs,", len(rounds), "rounds")



# ---------------- Club pages ----------------
PL_WIKI = {"Arsenal":"Arsenal F.C.","Aston Villa":"Aston Villa F.C.","Bradford City":"Bradford City A.F.C.",
"Charlton Athletic":"Charlton Athletic F.C.","Chelsea":"Chelsea F.C.","Coventry City":"Coventry City F.C.",
"Derby County":"Derby County F.C.","Everton":"Everton F.C.","Ipswich Town":"Ipswich Town F.C.",
"Leeds United":"Leeds United A.F.C.","Leicester City":"Leicester City F.C.","Liverpool":"Liverpool F.C.",
"Manchester City":"Manchester City F.C.","Manchester United":"Manchester United F.C.","Middlesbrough":"Middlesbrough F.C.",
"Newcastle United":"Newcastle United F.C.","Southampton":"Southampton F.C.","Sunderland":"Sunderland A.F.C.",
"Tottenham Hotspur":"Tottenham Hotspur F.C.","West Ham United":"West Ham United F.C."}

def _wikikey(club):
    t = "2000–01 " + PL_WIKI.get(club, club) + " season"
    return re.sub(r"[^a-z0-9]+", "-", t.lower())

def _clean_transfers(rows, side):
    out = []
    for r in rows:
        pl = (r.get("player") or "").strip()
        if not pl or not re.match(r"^[A-Za-zÀ-ÿ'’. \-]{3,}$", pl):
            continue
        club = ((r.get("from") if side == "in" else r.get("to")) or "").strip()
        if not club:
            continue
        if re.search(r"\d{4}", club):
            continue
        fee = re.sub(r"\[\d+\]", "", (r.get("fee") or "")).strip()
        date = re.sub(r"\[\d+\]", "", (r.get("date") or "")).strip()
        out.append({"player": pl, "club": club, "fee": fee, "date": date,
                    "loan": "loan" in (fee + " " + club).lower()})
    return out

def build_club_pages():
    import json
    sq = json.load(open(os.path.join(OUT, "data", "clubs_pl_squad.json")))
    tr = json.load(open(os.path.join(OUT, "data", "clubs_pl_transfers.json")))
    ver = json.load(open(os.path.join(OUT, "data", "club_verify.json")))
    vertr = json.load(open(os.path.join(OUT, "data", "club_verify_tr.json")))
    os.makedirs(os.path.join(OUT, "c", "club"), exist_ok=True)
    grounds = {c: (g, cap) for c, g, cap in PL_CLUBS}
    made = 0
    for club, d in sq.items():
        slug = CREST.get(club) or d["slug"]
        squad = d["squad"]
        t = tr.get(_wikikey(club), {"in": [], "out": []})
        ins = _clean_transfers(t.get("in", []), "in")
        outs = _clean_transfers(t.get("out", []), "out")
        g, cap = grounds.get(club, ("", ""))
        squad_rows = "".join(
            f'<tr><td class="pos">{pl["no"]}</td><td class="l">{esc(pl["name"])}</td>'
            f'<td>{pl["pos"]}</td><td>{esc(pl["dob"])}</td><td class="l">{esc(pl["birth"])}</td>'
            f'<td class="l">{esc(pl["prev"])}</td></tr>' for pl in squad)
        squad_tbl = ('<table class="pl-tbl"><thead><tr><th>No</th><th class="l">Player</th><th>Pos</th>'
                     '<th>Born</th><th class="l">Birthplace</th><th class="l">Previous club</th></tr></thead>'
                     f'<tbody>{squad_rows}</tbody></table>')
        def trows(rows, side):
            if not rows:
                return '<p class="lede">No transfer list for this club has been sourced yet. The archive will not guess one.</p>'
            html = ""
            for r in rows:
                tag = ' <span class="loan">loan</span>' if r["loan"] else ""
                html += (f'<tr><td class="l">{esc(r["player"])}{tag}</td><td class="l">{esc(r["club"])}</td>'
                         f'<td>{esc(r["fee"])}</td><td>{esc(r["date"])}</td></tr>')
            col = "From" if side == "in" else "To"
            return ('<table class="pl-tbl tr-tbl"><thead><tr><th class="l">Player</th><th class="l">' + col +
                    '</th><th>Fee</th><th>Date</th></tr></thead><tbody>' + html + '</tbody></table>')
        v = ver.get(club) or {}
        if v.get("fs"):
            only = v.get("fs_only") or []
            if only:
                only_txt = ("These %d appear only in the FootballSquads list. Some are reserve or youth "
                            "players, others are the same man under a different spelling; they are kept "
                            "rather than dropped: %s. ") % (len(only), ", ".join(only))
            else:
                only_txt = "Every name appears in both lists. "
            verify_html = ('<div class="note" style="margin-top:34px"><div class="k">Cross-check</div><p>'
                           "The squad above is checked against Transfermarkt's 2000/01 squad list for this club: "
                           "%d of %d names appear in both. " % (v["match"], v["fs"])
                           + only_txt +
                           "Transfermarkt lists %d players for the season; the difference is squad depth, "
                           "not a contradiction.</p></div>" % v.get("tm", 0))
        else:
            verify_html = ('<div class="note" style="margin-top:34px"><div class="k">Cross-check</div>'
                           '<p>No second source has been compared for this club yet.</p></div>')
        vt = vertr.get(club) or {}
        if vt.get("in"):
            tr_verify_html = ('<div class="note" style="margin-top:34px"><div class="k">Cross-check on the transfers</div><p>'
                "Transfermarkt lists %d arrivals and %d departures for this club's 2000/01 season. "
                "The tables above come from the club's Wikipedia season article, which lists %d and %d. "
                "Of the names in the tables, %d arrivals and %d departures also appear in Transfermarkt's list; "
                "the rest of Transfermarkt's list is mostly loans and youth-team moves, which the article does not carry."
                "</p></div>") % (vt["in"]["tm"], vt["out"]["tm"], vt["in"]["wiki"], vt["out"]["wiki"],
                                  vt["in"]["matched"], vt["out"]["matched"])
        else:
            tr_verify_html = ""
        body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../../c/premier-league.html">Premier League</a></div>
  <div class="kicker"><div class="rule"></div><span>Premier League &#183; 2000/01</span></div>
  <h1>{esc(club)}</h1>
  <div class="comp-sub">{len(squad)} players in the squad list &#183; {esc(g)}{(" &#183; " + cap) if cap else ""}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="squad"><div class="no">01</div><h2>The squad</h2><div class="fill"></div>
    <div class="meta">{len(squad)} players</div></div>
  {squad_tbl}
  <div class="sec-head" id="in"><div class="no">02</div><h2>Arrivals</h2><div class="fill"></div>
    <div class="meta">{len(ins)} listed</div></div>
  {trows(ins, "in")}
  <div class="sec-head" id="out"><div class="no">03</div><h2>Departures</h2><div class="fill"></div>
    <div class="meta">{len(outs)} listed</div></div>
  {trows(outs, "out")}
  {tr_verify_html}
  {verify_html}
  <div class="note" style="margin-top:44px"><div class="k">Sources and what is missing</div>
    <p>The squad list, with shirt numbers, positions, dates of birth, birthplaces and previous clubs, comes from the FootballSquads archive of the 2000/01 Premier League. The transfer lists come from the club's Wikipedia 2000/01 season article. The squad and the transfer lists are both cross-checked against Transfermarkt, as the two Cross-check notes above record. Where the two sources differ in extent, the notes say so rather than hiding it. Lineups, appearances and goals are not carried yet.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Premier League 2000/01</h3><p>The table, the 20 clubs and all 380 matches.</p></div>
    <div class="lock"><b>Next</b><a href="../../c/premier-league.html" style="color:var(--brass)">Back to the league &#8594;</a></div>
  </div>
</div>
"""
        doc = page(f"{club} 2000/01 — Anno Zero", body, root="../../", active="season")
        open(os.path.join(OUT, "c", "club", slug + ".html"), "w").write(doc)
        made += 1
    print("club pages built:", made)



def build_es_club_pages():
    import json
    sq = json.load(open(os.path.join(OUT, "data", "clubs_es_squad.json")))
    ver = json.load(open(os.path.join(OUT, "data", "club_verify_es.json")))
    trx = json.load(open(os.path.join(OUT, "data", "clubs_es_transfers.json")))
    os.makedirs(os.path.join(OUT, "c", "club"), exist_ok=True)
    made = 0
    for club, d in sq.items():
        slug = CREST.get(club) or d["slug"]
        squad = d["squad"]
        squad_rows = "".join(
            f'<tr><td class="pos">{pl["no"]}</td><td class="l">{esc(pl["name"])}</td>'
            f'<td>{pl["pos"]}</td><td>{esc(pl["dob"])}</td><td class="l">{esc(pl["birth"])}</td>'
            f'<td class="l">{esc(pl["prev"])}</td></tr>' for pl in squad)
        squad_tbl = ('<table class="pl-tbl"><thead><tr><th>No</th><th class="l">Player</th><th>Pos</th>'
                     '<th>Born</th><th class="l">Birthplace</th><th class="l">Previous club</th></tr></thead>'
                     f'<tbody>{squad_rows}</tbody></table>')
        v = ver.get(club) or {}
        if v.get("fs"):
            only = v.get("fs_only") or []
            if only:
                only_txt = ("These %d appear only in the FootballSquads list; some are reserve or youth "
                            "players, others the same man under another spelling: %s. ") % (len(only), ", ".join(only))
            else:
                only_txt = "Every name appears in both lists. "
            verify_html = ('<div class="note" style="margin-top:34px"><div class="k">Cross-check</div><p>'
                           "Checked against Transfermarkt's 2000/01 squad for this club: %d of %d names appear "
                           "in both. " % (v["match"], v["fs"]) + only_txt +
                           "Transfermarkt lists %d players for the season.</p></div>" % v.get("tm", 0))
        else:
            verify_html = ""
        tx = trx.get(club) or {"in": [], "out": []}
        t_in, t_out = tx.get("in", []), tx.get("out", [])
        def _trows(rows, col):
            if not rows:
                return '<p class="lede">No list for this club.</p>'
            html = "".join('<tr><td class="l">' + esc(r.get("player", "")) + '</td><td class="l">' +
                           esc(r.get("club", "")) + '</td><td>' + esc(r.get("fee", "")) + '</td></tr>'
                           for r in rows)
            return ('<table class="pl-tbl tr-tbl"><thead><tr><th class="l">Player</th><th class="l">' + col +
                    '</th><th>Fee</th></tr></thead><tbody>' + html + '</tbody></table>')
        tr_html = ('<div class="tsec">In</div>' + _trows(t_in, "From") +
                   '<div class="tsec">Out</div>' + _trows(t_out, "To"))
        body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../../c/la-liga.html">La Liga</a></div>
  <div class="kicker"><div class="rule"></div><span>La Liga &#183; 2000/01</span></div>
  <h1>{esc(club)}</h1>
  <div class="comp-sub">{len(squad)} players in the squad list</div>
</section>
<div class="wrap">
  <div class="sec-head" id="squad"><div class="no">01</div><h2>The squad</h2><div class="fill"></div>
    <div class="meta">{len(squad)} players</div></div>
  {squad_tbl}
  {verify_html}
  <div class="sec-head" id="in"><div class="no">02</div><h2>Arrivals and departures</h2><div class="fill"></div>
    <div class="meta">{len(t_in)} in &#183; {len(t_out)} out</div></div>
  {tr_html}
  <div class="note" style="margin-top:44px"><div class="k">Sources and what is missing</div>
    <p>The squad list, with shirt numbers, positions, dates of birth, birthplaces and previous clubs, comes from the FootballSquads archive of the 2000/01 Spanish league, and is cross-checked against Transfermarkt as the note above records. The transfer lists come from Transfermarkt and are single-sourced for now: no second list for this season has been compared against them yet. Not carried: lineups, appearances and goals.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>La Liga 2000/01</h3><p>The table, the 20 clubs and all 380 matches.</p></div>
    <div class="lock"><b>Next</b><a href="../../c/la-liga.html" style="color:var(--brass)">Back to the league &#8594;</a></div>
  </div>
</div>
"""
        doc = page(f"{club} 2000/01 — Anno Zero", body, root="../../", active="season")
        open(os.path.join(OUT, "c", "club", "es-" + slug + ".html"), "w").write(doc)
        made += 1
    print("la liga club pages built:", made)



def _trx_block(tx):
    t_in = (tx or {}).get("in", []); t_out = (tx or {}).get("out", [])
    def rows(rs, col):
        if not rs:
            return '<p class="lede">No list for this club.</p>'
        html = "".join('<tr><td class="l">' + esc(r.get("player", "")) + '</td><td class="l">' +
                       esc(r.get("club", "")) + '</td><td>' + esc(r.get("fee", "")) + '</td></tr>' for r in rs)
        return ('<table class="pl-tbl tr-tbl"><thead><tr><th class="l">Player</th><th class="l">' + col +
                '</th><th>Fee</th></tr></thead><tbody>' + html + '</tbody></table>')
    return ('<div class="tsec">In</div>' + rows(t_in, "From") +
            '<div class="tsec">Out</div>' + rows(t_out, "To")), len(t_in), len(t_out)

def build_cl_club_pages():
    import json
    sq = json.load(open(os.path.join(OUT, "data", "clubs_cl_squad.json")))
    trx = json.load(open(os.path.join(OUT, "data", "clubs_cl_transfers.json")))
    os.makedirs(os.path.join(OUT, "c", "club"), exist_ok=True)
    made = 0
    for club, d in sq.items():
        slug = CREST.get(club)
        if not slug:
            continue
        squad = d["players"]
        tr_html, t_in_n, t_out_n = _trx_block(trx.get(club))
        rows = "".join(
            f'<tr><td class="l">{esc(pl["name"])}</td><td class="l">{esc(pl.get("pos",""))}</td></tr>'
            for pl in squad)
        tbl = ('<table class="pl-tbl tr-tbl"><thead><tr><th class="l">Player</th><th class="l">Position</th>'
               f'</tr></thead><tbody>{rows}</tbody></table>')
        body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../../c/champions-league.html">Champions League</a></div>
  <div class="kicker"><div class="rule"></div><span>Champions League &#183; 2000/01</span></div>
  <h1>{esc(club)}</h1>
  <div class="comp-sub">{len(squad)} players in the squad list</div>
</section>
<div class="wrap">
  <div class="sec-head" id="squad"><div class="no">01</div><h2>The squad</h2><div class="fill"></div>
    <div class="meta">{len(squad)} players</div></div>
  {tbl}
  <div class="sec-head" id="in"><div class="no">02</div><h2>Arrivals and departures</h2><div class="fill"></div>
    <div class="meta">{t_in_n} in &#183; {t_out_n} out</div></div>
  {tr_html}
  <div class="note" style="margin-top:44px"><div class="k">Sources and what is missing</div>
    <p>The squad list and the transfer lists for this club come from Transfermarkt's 2000/01 pages. Both are single-sourced: the FootballSquads archive does not cover this club's league for 2000/01, so no second list has been compared against them yet. Shirt numbers and dates of birth are not carried here.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Champions League 2000/01</h3><p>The two group stages, the knockouts and the final.</p></div>
    <div class="lock"><b>Next</b><a href="../../c/champions-league.html" style="color:var(--brass)">Back to the competition &#8594;</a></div>
  </div>
</div>
"""
        doc = page(f"{club} 2000/01 — Anno Zero", body, root="../../", active="season")
        open(os.path.join(OUT, "c", "club", "cl-" + slug + ".html"), "w").write(doc)
        made += 1
    print("CL club pages built:", made)



def build_eg_club_pages():
    import json
    sq = json.load(open(os.path.join(OUT, "data", "clubs_eg_squad.json")))
    trx = json.load(open(os.path.join(OUT, "data", "clubs_eg_transfers.json")))
    os.makedirs(os.path.join(OUT, "c", "club"), exist_ok=True)
    made = 0
    for club, d in sq.items():
        slug = CREST.get(club) or re.sub(r"[^a-z0-9]+", "-", club.lower()).strip("-")
        squad = d["players"]
        tr_html, t_in_n, t_out_n = _trx_block(trx.get(club))
        rows = "".join(
            f'<tr><td class="l">{esc(pl["name"])}</td><td class="l">{esc(pl.get("pos",""))}</td></tr>'
            for pl in squad)
        tbl = ('<table class="pl-tbl tr-tbl"><thead><tr><th class="l">Player</th><th class="l">Position</th>'
               f'</tr></thead><tbody>{rows}</tbody></table>')
        body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../../c/egyptian-premier-league.html">Egyptian Premier League</a></div>
  <div class="kicker"><div class="rule"></div><span>Egyptian Premier League &#183; 2000/01</span></div>
  <h1>{esc(club)}</h1>
  <div class="comp-sub">{len(squad)} players in the squad list</div>
</section>
<div class="wrap">
  <div class="sec-head" id="squad"><div class="no">01</div><h2>The squad</h2><div class="fill"></div>
    <div class="meta">{len(squad)} players</div></div>
  {tbl}
  <div class="sec-head" id="in"><div class="no">02</div><h2>Arrivals and departures</h2><div class="fill"></div>
    <div class="meta">{t_in_n} in &#183; {t_out_n} out</div></div>
  {tr_html}
  <div class="note" style="margin-top:44px"><div class="k">Sources and what is missing</div>
    <p>The squad list and the transfer lists come from Transfermarkt's 2000/01 pages for this club. Both are single-sourced: no second list for most Egyptian clubs of that season exists to compare against, and none has been run yet. Shirt numbers and dates of birth are not carried here.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Egyptian Premier League 2000/01</h3><p>The table, the 14 clubs and all 182 matches.</p></div>
    <div class="lock"><b>Next</b><a href="../../c/egyptian-premier-league.html" style="color:var(--brass)">Back to the league &#8594;</a></div>
  </div>
</div>
"""
        doc = page(f"{club} 2000/01 — Anno Zero", body, root="../../", active="season")
        open(os.path.join(OUT, "c", "club", "eg-" + slug + ".html"), "w").write(doc)
        made += 1
    print("egypt club pages built:", made)



def build_egypt_cup():
    import json
    d = json.load(open(os.path.join(OUT, "data", "egcup2001.json")))
    rounds = {r["name"]: r for r in d}
    order = [("1/8 Finals", "Round of 16"), ("Quarterfinals", "Quarter-finals"),
             ("Semifinals", "Semi-finals"), ("Final", "The final")]
    parts = []
    for key, label in order[:3]:
        r = rounds.get(key)
        if not r: continue
        ties = {}
        for m in r["matches"]:
            k = frozenset([m["h"], m["a"]])
            ties.setdefault(k, []).append(m)
        html = ""
        for i, (k, legs) in enumerate(sorted(ties.items(), key=lambda kv: sorted(kv[0])), 1):
            home = legs[0]["h"]
            names = sorted(k)
            agg = {}
            for m in legs:
                agg[m["h"]] = agg.get(m["h"], 0) + m["hg"]
                agg[m["a"]] = agg.get(m["a"], 0) + m["ag"]
            if len(legs) == 2:
                agg_txt = "%s %d&#8211;%d %s on aggregate" % (names[0], agg.get(names[0], 0), agg.get(names[1], 0), names[1])
            else:
                agg_txt = legs[0].get("note", "")
            body = ""
            for j, m in enumerate(legs, 1):
                gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
                body += cl_row(j, m["date"] or "", m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
            html += ('<div class="ko-pair"><div class="ko-head"><div class="ko-n">%02d</div>'
                     '<div class="ko-t">%s v %s</div><div class="ko-agg">%s</div></div>%s</div>'
                     % (i, names[0], names[1], agg_txt, body))
        parts.append((label, html, len(r["matches"])))

    fin = rounds["Final"]["matches"][0]
    meta = rounds["Final"].get("meta", "")
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; {esc(meta)}</div>
      <div class="fc-line">
        <div class="fc-t"><span>{esc(fin['h'])}</span>{crest(fin['h'], root='../', cls='fc-cr')}</div>
        <div class="fc-sc">{fin['hg']}&#8211;{fin['ag']}</div>
        <div class="fc-t">{crest(fin['a'], root='../', cls='fc-cr')}<span>{esc(fin['a'])}</span></div>
      </div>
      <div class="fc-sub">After extra time</div>
      <div class="fc-goals"><span>Ala'a Ibrahim 96&#8242;</span><span>Mohamed Gouda 115&#8242; pen</span></div>
    </div>"""

    clubs = sorted({m["h"] for r in d for m in r["matches"]} | {m["a"] for r in d for m in r["matches"]})
    clubgrid = "".join(f'<div class="cg"><div class="cn2">{crest(c, root="../")}<span>{c}</span></div></div>' for c in clubs)
    rounds_html = "".join(
        f'<div class="sec-head" id="r{i}"><div class="no">{i+1:02d}</div><h2>{lab}</h2><div class="fill"></div>'
        f'<div class="meta">{n} matches</div></div>{html}'
        for i, (lab, html, n) in enumerate(parts, 1))

    facts = [("Clubs", str(len(clubs))), ("Matches", "27"), ("Winner", "Al Ahly"),
             ("Final", "Cairo &#183; 15 June 2001"), ("Attendance", "50,000")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Egypt</span></div>
  <h1>Egypt<br>Cup</h1>
  <div class="comp-sub">Knockout &#183; 27 matches &#183; March &#8212; June 2001</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Cairo &#183; 15 June 2001</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Al Ahly won the 2001 Egypt Cup with two goals in extra time against Al Mehalla, who had held them for ninety minutes. Ala'a Ibrahim scored six minutes into the extra period and Mohamed Gouda made it safe from the penalty spot in the 115th.</p>
  {rounds_html}
  <div class="sec-head" id="clubs"><div class="no">05</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs reached the last sixteen</div></div>
  <div class="clubgrid">{clubgrid}</div>
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the round of 16 to the final is on this page with both legs, the aggregate, the dates and the scorers. Not carried: the preliminary rounds before the last sixteen, lineups, and video &#8212; no verified footage of this competition exists that I could find. Three clubs from outside the top division reached the last sixteen (Anwar and Varscor from the third, Aluminium, Nabrouah and Sohag from the second); they carry their names without a crest because no badge file exists for them.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance and referee from the RSSSF archive of the Egyptian 2000/01 season.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Egypt Cup 2000/01 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "egypt-cup.html"), "w").write(doc)
    print("egypt cup built:", len(clubs), "clubs")


def build_caf():
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2001.json")))

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{t["team"]}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def grp(g, no):
        ms = ""
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            extra = f' <span class="pm-ven">({m["venue"]})</span>' if m.get("venue") else ""
            ms += cl_row(i, m["date"] + extra, m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                f'<div class="tbl-wrap">{gtbl(g)}</div>'
                f'<div class="ko-div">Matches</div>{ms}')

    def two_legged(ties, label, start=1):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, start):
            l1, l2 = m["l1"], m["l2"]
            agg = re.sub(r"[a-z]", "", m["agg"]).strip()
            note = " &#183; won on penalties" if m["agg"].endswith("p") else ""
            if m.get("h") == "Mamelodi Sundowns": note = " &#183; Sundowns won 5&#8211;3 on penalties"
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} v {esc(m["a"])}</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                    + _legrow("first leg", m["h"], m["a"], l1[0], l1[2] if len(l1) > 2 else l1[-1])
                    + _legrow("second leg", m["a"], m["h"], l2[0], l2[2] if len(l2) > 2 else l2[-1])
                    + '</div>')
        return out

    # ---- final
    f = d["final"]
    g1 = es_scorers(f["sc1"], 1, 1)
    g2 = es_scorers(f["sc2"], 0, 3)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; {esc(f["venue"])}</div>
      <div class="fc-line">
        <div class="fc-t"><span>{esc(f["h"])}</span>{crest(f["h"], root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;4</div>
        <div class="fc-t">{crest(f["a"], root="../", cls="fc-cr")}<span>{esc(f["a"])}</span></div>
      </div>
      <div class="fc-sub">Al Ahly won 4&#8211;1 on aggregate &#183; {esc(f["dates"][0])} and {esc(f["dates"][1])}</div>
      <div class="fc-goals"><span>1st leg: Kampamba 26&#8242;, Abdelhafiz 58&#8242;</span><span>2nd leg: Bebo 37&#8242; pen, 45&#8242;, 90&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "First leg &#183; Pretoria &#183; 8 Dec", f["h"], f["a"], 1, 1, "", "", *g1)}
      {cl_row(2, "Second leg &#183; Cairo &#183; 21 Dec", f["a"], f["h"], 3, 0, "", "", *g2)}
    </div>"""

    groups_html = "".join(grp(g, i) for i, g in enumerate(d["groups"], 2))
    semis_html = two_legged(d["semis"], "Semi-finals")
    qual_html = ""
    for r in d["qual"]:
        qual_html += two_legged(r["ties"], r["name"])

    clubs = set()
    for r in d["qual"]:
        for t in r["ties"]:
            clubs.add(t["h"]); clubs.add(t["a"])
    for g in d["groups"]:
        for t in g["table"]:
            clubs.add(t["team"])
    clubs = sorted(clubs)
    clubgrid = "".join(f'<div class="cg"><div class="cn2">{crest(c, root="../")}<span>{c}</span></div></div>' for c in clubs)

    facts = [("Clubs", str(len(clubs))), ("Format", "Two-legged rounds, then two groups of four"),
             ("Champion", "Al Ahly"), ("Final", "1&#8211;1 and 0&#8211;3 &#183; December 2001"),
             ("Egypt", "Al Ahly")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>CAF Champions<br>League</h1>
  <div class="comp-sub">Two-legged rounds, two groups of four, then a two-legged final &#183; 2001 calendar year</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Pretoria &#183; 8 December 2001 &#183; Cairo &#183; 21 December 2001</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Al Ahly won the 2001 Champions League with a second leg that turned on one half hour: Khaled Bebo scored a hat-trick, two of them from the penalty spot, after Sundowns had held a 1&#8211;1 draw at home. The attendance in Cairo was 80,000.</p>

  {groups_html}
  <div class="sec-head" id="semis"><div class="no">04</div><h2>Semi-finals</h2><div class="fill"></div><div class="meta">2 ties</div></div>
  {semis_html}
  <div class="sec-head" id="qual"><div class="no">05</div><h2>Qualifying rounds</h2><div class="fill"></div><div class="meta">30 ties</div></div>
  {qual_html}

  <div class="sec-head" id="clubs"><div class="no">06</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie of the competition is on this page with both legs, the aggregate and the dates. The group stage carries all 24 matches with dates and scorers, and both tables. Not carried: lineups, and video &#8212; no verified footage of the 2001 CAF Champions League final exists that I could find, so the match rows carry no watch slot. A few ties in the source carry notes for a postponed, abandoned or walkover leg (Young Africans&#8211;Highlanders was abandoned); those are shown as the source gives them rather than resolved. Attendances are known only for the two final legs.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer, table and the final's attendances and referees from the RSSSF archive of the 2001 African club competitions. Single source &#8212; not yet cross-checked against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2001 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "caf-champions-league.html"), "w").write(doc)
    print("caf built:", len(clubs), "clubs")


def build_uefa_cup():
    import json
    d = json.load(open(os.path.join(OUT, "data", "uefa2001.json")))
    rounds = {r["name"]: r for r in d}

    def legrow(dl, h, a, hs, as_, sc):
        row = (f'<div style="display:flex;justify-content:space-between;gap:14px;padding:10px 0;'
               f'border-top:1px solid rgba(255,255,255,.06);font-size:14px">'
               f'<span style="font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;'
               f'color:var(--dim);min-width:72px">{dl}</span>'
               f'<span style="flex:1">{esc(h)}</span>'
               f'<span style="font-weight:600;color:var(--brass)">{hs}&#8211;{as_}</span>'
               f'<span style="flex:1;text-align:right">{esc(a)}</span></div>')
        if sc:
            row += (f'<div style="font-size:11.5px;color:var(--dim);padding:0 0 10px;line-height:1.5">{esc(sc)}</div>')
        return row

    def round_html(name, label, no):
        r = rounds.get(name)
        if not r: return ""
        out = (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
               f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties</div></div>')
        for i, t in enumerate(r["ties"], 1):
            agg = re.sub(r"[a-z]", "", t["agg"]).strip()
            note = ""
            if t["agg"].endswith("p"): note = " &#183; on penalties"
            elif "*" in t["agg"]: note = " &#183; away goals"
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                    + _legrow("first leg", t["h"], t["a"], t["l1"][0], t["l1"][-1], t["sc1"])
                    + _legrow("second leg", t["a"], t["h"], t["l2"][0], t["l2"][-1], t["sc2"])
                    + '</div>')
        return out

    goals = [("4&#8242;","1&#8211;0","Markus Babbel"),("16&#8242;","2&#8211;0","Steven Gerrard"),
             ("27&#8242;","2&#8211;1","Iv&#225;n Alonso"),("41&#8242;","3&#8211;1","Gary McAllister (pen)"),
             ("48&#8242;","3&#8211;2","Javi Moreno"),("51&#8242;","3&#8211;3","Javi Moreno"),
             ("73&#8242;","4&#8211;3","Robbie Fowler"),("89&#8242;","4&#8211;4","Jordi Cruijff"),
             ("116&#8242;","5&#8211;4","Delfi Gel&#237; (own goal)")]
    goals_html = "".join(f'<div style="display:flex;gap:16px;padding:7px 0;border-top:1px solid rgba(255,255,255,.06);font-size:13.5px">'
                         f'<span style="font-family:var(--mono);font-size:11px;color:var(--dim);min-width:44px">{m}</span>'
                         f'<span style="font-family:var(--mono);font-size:11px;color:var(--brass);min-width:56px">{s}</span>'
                         f'<span>{p}</span></div>' for m, s, p in goals)

    ALAVES = "Deportivo Alavés"
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Westfalenstadion, Dortmund &#183; 16 May 2001</div>
      <div class="fc-line">
        <div class="fc-t"><span>Liverpool</span>{crest("Liverpool", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">5&#8211;4</div>
        <div class="fc-t">{crest(ALAVES, root="../", cls="fc-cr")}<span>Alav&#233;s</span></div>
      </div>
      <div class="fc-sub">After extra time &#183; golden goal</div>
    </div>
    <div style="margin-top:20px">{goals_html}</div>"""

    parts = ""
    for i, (key, label) in enumerate([("Qualifying round","Qualifying round"),("First round","First round"),
                                      ("Second round","Second round"),("Third round","Third round"),
                                      ("Fourth round","Fourth round"),("Quarter-finals","Quarter-finals"),
                                      ("Semi-finals","Semi-finals")], 2):
        parts += round_html(key, label, i)

    clubs = set()
    for r in d:
        for t in r["ties"]:
            clubs.add(t["h"]); clubs.add(t["a"])
    clubs.discard(""); clubs = sorted(clubs)

    facts = [("Clubs", str(len(clubs))), ("Ties", "143"), ("Format", "Two-legged knockout, one match in the final"),
             ("Winner", "Liverpool"), ("Final", "5&#8211;4 after extra time")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>UEFA<br>Cup</h1>
  <div class="comp-sub">143 ties from the qualifying round to the final &#183; August 2000 &#8212; May 2001</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Dortmund &#183; 16 May 2001</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Liverpool led 3&#8211;1 at half time and were still level at 4&#8211;4 when the match went into extra time. Delfi Gel&#237; turned Gary McAllister's cross into his own net in the 116th minute for the golden goal, and Liverpool had the cup in their first European final since Heysel.</p>
  {parts}
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie of the competition is here with both legs, the aggregate and the scorers, and the final carries its full goal list. Not carried: lineups except the final's, attendances for anything but the final, and video &#8212; no verified footage of these matches has been checked yet, so no match row carries a watch slot. Some aggregates carry the source's note that a tie was settled on away goals or penalties; those are marked where the source states them.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and scorer from the RSSSF archive of the 2000/01 European cups. Single source &#8212; not yet cross-checked against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Cup 2000/01 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "uefa-cup.html"), "w").write(doc)
    print("uefa cup built:", len(clubs), "clubs")


def build_fa_cup():
    import json
    d = json.load(open(os.path.join(OUT, "data", "facup2001.json")))
    order = ["First Round", "Second Round", "Third Round", "Fourth Round", "Fifth Round",
             "Quarter-finals", "Semi-finals", "Final"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"].replace(" (replays)", "")
        if r["name"].endswith("(replays)"):
            reps.setdefault(nm, []).extend(r["matches"])
        else:
            by.setdefault(nm, []).extend(r["matches"])
    parts = ""
    no = 2
    total = 0
    for name in order[:-1]:
        ms = by.get(name, [])
        if not ms: continue
        total += len(ms)
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            label = m["date"] or ""
            if m.get("note"): label += (" &#183; " + esc(m["note"]) if label else esc(m["note"]))
            out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        rp = reps.get(name, [])
        if rp:
            total += len(rp)
            out += '<div class="ko-div">Replays</div>'
            for i, m in enumerate(rp, 1):
                hs, as_ = m["score"].split("-")
                gh, ga = es_scorers(m["sc"], hs, as_)
                out += cl_row(i, m["date"] or "", m["h"], m["a"], hs, as_, "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{name}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms) + len(rp)} matches</div></div>{out}')
        no += 1
    fin = by["Final"][0]
    fh, fa = fin["score"].split("-")
    fgh, fga = es_scorers(fin["sc"], fh, fa)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 12 May 2001 &#183; att. 72,500</div>
      <div class="fc-line">
        <div class="fc-t"><span>Arsenal</span>{crest("Arsenal", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;2</div>
        <div class="fc-t">{crest("Liverpool", root="../", cls="fc-cr")}<span>Liverpool</span></div>
      </div>
      <div class="fc-sub">Liverpool won with two goals in the last ten minutes</div>
      <div class="fc-goals"><span>Ljungberg 72&#8242;</span><span>Owen 83&#8242;, 88&#8242;</span></div>
    </div>"""
    clubs = sorted({m["h"] for r in d for m in r["matches"]} | {m["a"] for r in d for m in r["matches"]})
    facts = [("Clubs", str(len(clubs))), ("Matches", str(total + 1)), ("Rounds", "Eight, from the first round"),
             ("Winner", "Liverpool"), ("Final", "1&#8211;2 v Arsenal")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>England</span></div>
  <h1>FA<br>Cup</h1>
  <div class="comp-sub">{total + 1} matches &#183; first round to the final &#183; November 2000 &#8212; May 2001</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Cardiff &#183; 12 May 2001</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Arsenal led through Ljungberg with eighteen minutes left. Michael Owen came on and turned it in seven minutes, scoring on 83 and again on 88, and Liverpool took the cup in the last final played at the Millennium Stadium before it returned to Wembley.</p>
  {parts}
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition, replays included, with dates, venues for the semi-finals and the final, and scorers where the source gives them. Not carried: lineups except the final's, attendances except the final's, and video &#8212; no checked footage yet, so no row carries a watch slot. Where a tie needed a replay or was settled in extra time or on penalties, the source's note is shown beside the date.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and scorer from the RSSSF archive of the 2000/01 FA Cup. Single source &#8212; not yet cross-checked against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("FA Cup 2000/01 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "fa-cup.html"), "w").write(doc)
    print("fa cup built:", len(clubs), "clubs,", total + 1, "matches")


def build_league_cup():
    import json
    d = json.load(open(os.path.join(OUT, "data", "leagcup2001.json")))
    by = {}
    for r in d:
        by.setdefault(r["name"], []).append(r)

    def legs(t):
        out = ""
        for i, tie in enumerate(t, 1):
            agg = {}
            h, a = tie["h"], tie["a"]
            l1h, l1a = tie["l1"].split("-"); l2h, l2a = tie["l2"].split("-")
            hg = int(l1h) + int(l2a); ag = int(l1a) + int(l2h)
            note = f' &#183; {esc(tie["note"])}' if tie["note"] else ""
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(h)} v {esc(a)}</div>'
                    f'<div class="ko-agg">{hg}&#8211;{ag} on aggregate{note}</div></div>'
                    + cl_row(1, "first leg", h, a, l1h, l1a, "", "", [], [])
                    + cl_row(2, "second leg", a, h, l2h, l2a, "", "", [], [])
                    + '</div>')
        return out

    def matches(ms):
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            label = m["date"] or ""
            if m["note"]:
                label = (label + " &#183; " if label else "") + esc(m["note"])
            out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        return out

    parts = ""
    no = 2
    total = 0
    for name in ["First Round", "Second Round", "Third Round", "Fourth Round", "Quarter-finals"]:
        rs = by.get(name, [])
        if not rs: continue
        ties = [t for r in rs for t in r["ties"]]
        ms = [m for r in rs for m in r["matches"]]
        total += len(ties) * 2 + len(ms)
        n = len(ties) + len(ms)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{name}</h2>'
                  f'<div class="fill"></div><div class="meta">{n} {"ties" if ties else "matches"}</div></div>'
                  + (legs(ties) if ties else matches(ms)))
        no += 1
    sf1 = by.get("Semi-finals, first legs", [{}])[0].get("matches", [])
    sf2 = by.get("Semi-finals, second legs", [{}])[0].get("matches", [])
    total += len(sf1) + len(sf2)
    parts += ('<div class="sec-head" id="rsf"><div class="no">06</div><h2>Semi-finals</h2>'
              '<div class="fill"></div><div class="meta">2 ties</div></div>'
              '<div class="ko-div">First legs</div>' + matches(sf1) +
              '<div class="ko-div">Second legs</div>' + matches(sf2))
    fin = by["Final"][0]["matches"][0]
    fgh, fga = es_scorers(fin["sc"], "1", "1")
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 25 February 2001 &#183; att. 73,500</div>
      <div class="fc-line">
        <div class="fc-t"><span>Liverpool</span>{crest("Liverpool", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;1</div>
        <div class="fc-t">{crest("Birmingham City", root="../", cls="fc-cr")}<span>Birmingham City</span></div>
      </div>
      <div class="fc-sub">Liverpool won 5&#8211;4 on penalties after extra time</div>
      <div class="fc-goals"><span>Fowler 30&#8242;</span><span>Purse 90&#8242; pen</span></div>
    </div>"""
    clubs = set()
    for r in d:
        for t in r["ties"]: clubs.add(t["h"]); clubs.add(t["a"])
        for m in r["matches"]: clubs.add(m["h"]); clubs.add(m["a"])
    clubs = sorted(clubs)
    facts = [("Clubs", str(len(clubs))), ("Matches", str(total + 1)), ("Rounds", "Seven, from the first round"),
             ("Winner", "Liverpool"), ("Final", "1&#8211;1, 5&#8211;4 on penalties")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>England</span></div>
  <h1>League<br>Cup</h1>
  <div class="comp-sub">The Worthington Cup &#183; {total + 1} matches &#183; August 2000 &#8212; February 2001</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Cardiff &#183; 25 February 2001</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Birmingham held Liverpool to 1&#8211;1 and took the final to penalties, where Liverpool won 5&#8211;4. It was the first English cup final played at the Millennium Stadium while Wembley was being rebuilt.</p>
  {parts}
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie and match from the first round to the final, with dates, aggregates and the source's notes on extra time and penalties. Scorers are carried where the source gives them: the first three rounds list scores only, and those rows say so. Not carried: lineups except the final's, attendances except the final's, and video, since nothing has been checked yet.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and scorer from the RSSSF archive of the 2000/01 League Cup. Single source &#8212; not yet cross-checked against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("League Cup 2000/01 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "league-cup.html"), "w").write(doc)
    print("league cup built:", len(clubs), "clubs,", total + 1, "matches")


def _africa_ko_page(key, comp_title, champion, final_note, facts_extra, out_name, intro, missing):
    import json
    d = json.load(open(os.path.join(OUT, "data", "africa-extra-2001.json")))[key]
    rounds = {r["name"]: r for r in d}
    order = [("Preliminary Round", "Preliminary round"), ("First Round", "First round"),
             ("Second Round", "Second round"), ("Quarterfinals", "Quarter-finals"),
             ("Semifinals", "Semi-finals")]

    def legrow(dl, h, a, hs, as_):
        return (f'<div style="display:flex;justify-content:space-between;gap:14px;padding:10px 0;'
                f'border-top:1px solid rgba(255,255,255,.06);font-size:14px">'
                f'<span style="font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;'
                f'color:var(--dim);min-width:72px">{dl}</span>'
                f'<span style="flex:1">{esc(h)}</span>'
                f'<span style="font-weight:600;color:var(--brass)">{hs}&#8211;{as_}</span>'
                f'<span style="flex:1;text-align:right">{esc(a)}</span></div>')

    parts = ""
    total = 0
    for i, (name, label) in enumerate(order, 2):
        r = rounds.get(name)
        if not r: continue
        total += len(r["ties"])
        out = ""
        for j, t in enumerate(r["ties"], 1):
            if t["l1"] in ("walkover", "abandoned"):
                agg = t["l1"]
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{j:02d}</div>'
                        f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                        f'<div class="ko-agg">{agg}</div></div></div>')
                continue
            agg = re.sub(r"[a-z*]", "", t["agg"]).strip()
            note = " &#183; away goals" if "*" in t["agg"] else ""
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{j:02d}</div>'
                    f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                    + _legrow("first leg", t["h"], t["a"], *_sc2(t["l1"]))
                    + _legrow("second leg", t["a"], t["h"], *_sc2(t["l2"]))
                    + '</div>')
        parts += (f'<div class="sec-head" id="r{i}"><div class="no">{i:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties</div></div>{out}')

    fin = rounds["Final"]["ties"][0]
    total += 1
    clubs = set()
    for r in d:
        for t in r["ties"]: clubs.add(t["h"]); clubs.add(t["a"])
    clubs = sorted(c for c in clubs if c)
    facts = [("Clubs", str(len(clubs))), ("Ties", str(total)), ("Champion", champion), ("Final", final_note)] + facts_extra
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>{comp_title}</h1>
  <div class="comp-sub">Two-legged knockout across the 2001 calendar year</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">{esc(rounds["Final"]["meta"])}</div></div>
  <div class="ko-pair"><div class="ko-head"><div class="ko-n">01</div>
    <div class="ko-t">{esc(fin["h"])} v {esc(fin["a"])}</div>
    <div class="ko-agg">{re.sub(r"[a-z*]", "", fin["agg"]).strip()} on aggregate</div></div>
    {_legrow("first leg", fin["h"], fin["a"], *_sc2(fin["l1"]))}
    {_legrow("second leg", fin["a"], fin["h"], *_sc2(fin["l2"]))}</div>
  <p class="lede" style="margin-top:26px">{intro}</p>
  {parts}
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div><p>{missing}</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and aggregate from the RSSSF archive of the 2001 African club competitions. Single source &#8212; not yet cross-checked against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page(comp_title.replace("<br>", " ") + " 2001 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", out_name + ".html"), "w").write(doc)
    print(out_name, "built:", len(clubs), "clubs,", total, "ties")


def build_africa_cups():
    _africa_ko_page(
        "cwc", "Cup Winners&#8217;<br>Cup", "Kaizer Chiefs",
        "2&#8211;1 on aggregate v Inter (Luanda)", [], "cup-winners-cup",
        "Kaizer Chiefs won the last Cup Winners' Cup, drawing 1&#8211;1 in Luanda and winning the home leg 1&#8211;0 in December 2001. Zamalek were Egypt's entrant and went out in the quarter-final to Ndiambour of Senegal.",
        "Every tie from the preliminary round to the final, both legs and the aggregate. Not carried: lineups, attendances and video. Ties the source records as walkovers or abandonments (Gazelle&#8211;Sporting, SM Sanga Balende&#8211;Deportivo Mongomo) are shown as the source gives them.")
    _africa_ko_page(
        "cafcup", "CAF<br>Cup", "JS Kabylie",
        "2&#8211;2 on away goals v Etoile du Sahel", [], "caf-cup",
        "JS Kabylie took the 2001 CAF Cup on away goals after a 2&#8211;2 aggregate against Etoile du Sahel: beaten 2&#8211;1 in Sousse, they won the return in Alger 1&#8211;0.",
        "Every tie from the first round to the final, both legs and the aggregate. Not carried: lineups, attendances and video. One first-round tie (SM Sanga Balende&#8211;Deportivo Mongomo) was abandoned and awarded, and the page says so rather than inventing a score.")











def _slug(n):
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")




def build_cl_club_pages_2002(data_file="cl2002.json", prefix="cl2001-", season_label="2001/02",
                            comp_page="champions-league-2001-02.html", src=SRC_2001):
    """A page per Champions League club, from the competition's own results."""
    import json
    d = json.load(open(os.path.join(OUT, "data", data_file)))
    os.makedirs(os.path.join(OUT, "c", "club"), exist_ok=True)

    clubs = {}
    for phase, groups in (("g1", d["g1"]), ("g2", d["g2"])):
        for g in groups:
            for t in g["table"]:
                clubs.setdefault(t["team"], {})["pos_" + phase] = (g["name"], t["pos"], t["pts"])
            for m in g["matches"]:
                clubs.setdefault(m["h"], {}).setdefault(phase, []).append(m)
                clubs.setdefault(m["a"], {}).setdefault(phase, []).append(m)

    def res_line(m, club):
        home = m["h"] == club
        opp = m["a"] if home else m["h"]
        hs, as_ = (m["hs"], m["as_"]) if home else (m["as_"], m["hs"])
        r = "W" if hs > as_ else ("D" if hs == as_ else "L")
        return (f'<tr><td class="l">{esc(m["d"])}</td><td class="l">{esc(opp)}</td>'
                f'<td class="l">{"H" if home else "A"}</td><td class="pts">{hs}&#8211;{as_}</td>'
                f'<td class="{r.lower()}">{r}</td><td class="l sc-td">{esc(m.get("sc") or "")}</td></tr>')

    MON = {m: i for i, m in enumerate(["Jul","Aug","Sep","Oct","Nov","Dec","Jan","Feb","Mar","Apr","May","Jun"], 1)}
    def dkey(m):
        d = (m.get("d") or "").split()
        try:
            return (MON.get(d[0], 99), int(re.sub(r"\D", "", d[1] or "1")))
        except Exception:
            return (99, 99)
    for club in sorted(clubs):
        info = clubs[club]
        parts, no = "", 1
        for phase, label in (("g1", "First group stage"), ("g2", "Second group stage")):
            ms = info.get(phase, [])
            if not ms: continue
            if ("pos_" + phase) not in info: continue
            gname, pos, pts = info["pos_" + phase]
            rows = "".join(res_line(m, club) for m in sorted(ms, key=dkey))
            parts += (f'<div class="sec-head" id="{phase}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                      f'<div class="fill"></div><div class="meta">Group {gname} &#183; finished {pos} with {pts} pts</div></div>'
                      f'<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th class="l">Date</th><th class="l">Opponent</th>'
                      f'<th class="l">Venue</th><th class="pts">Score</th><th></th><th class="l">Scorers</th></tr></thead>'
                      f'<tbody>{rows}</tbody></table></div>')
            no += 1
        ko = ""
        for key, label in (("qf", "Quarter-final"), ("sf", "Semi-final")):
            for t in d[key]:
                if club not in (t["h"], t["a"]): continue
                opp = t["a"] if t["h"] == club else t["h"]
                l1, l2 = t["l1"].split("-"), t["l2"].split("-")
                agg = re.sub(r"[a-z*]", "", t["agg"])
                ko += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">&#9679;</div>'
                       f'<div class="ko-t">{label} v {esc(opp)}</div><div class="ko-agg">{agg} on aggregate</div></div>'
                       + _legrow("first leg", t["h"], t["a"], l1[0], l1[1])
                       + _legrow("second leg", t["a"], t["h"], l2[1], l2[0]) + '</div>')
        if ko:
            parts += (f'<div class="sec-head" id="ko"><div class="no">{no:02d}</div><h2>The knockout rounds</h2>'
                      f'<div class="fill"></div><div class="meta">Two legs</div></div>{ko}')
        if not parts:
            continue
        facts = []
        if "pos_g1" in info: facts.append(("First group stage", f'Group {info["pos_g1"][0]} &#183; {info["pos_g1"][1]} of 4 &#183; {info["pos_g1"][2]} pts'))
        if "pos_g2" in info: facts.append(("Second group stage", f'Group {info["pos_g2"][0]} &#183; {info["pos_g2"][1]} of 4 &#183; {info["pos_g2"][2]} pts'))
        facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
        body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../../season-{season_label.replace('/', '-')}.html">Season {season_label}</a> <span>/</span> <a href="../../c/{comp_page}">Champions League</a></div>
  <div class="kicker"><div class="rule"></div><span>Champions League &#183; {season_label}</span></div>
  <h1>{esc(club)}</h1>
  <div class="comp-sub">Every match this club played in the {season_label} Champions League</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  {parts}
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every Champions League match this club played, with the group it was in and where it finished, and the knockout ties. Not carried: the domestic season, the squad and the transfers. The competition page carries the whole tournament, including the qualifying rounds this page does not repeat.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results, dates and scorers from the RSSSF archive of the European competitions, the same data behind the Champions League page.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Champions League {season_label}</h3><p>Both group stages, the knockouts and the final.</p></div>
    <div class="lock"><b>Next</b><a href="../../c/{comp_page}" style="color:var(--brass)">Back to the competition &#8594;</a></div>
  </div>
</div>
"""
        doc = page(f"{club} in the Champions League {season_label} — Anno Zero", body, root="../../", active="season",
                   nav_season="season-" + season_label.replace("/", "-") + ".html", nav_label=f"Season {season_label}",
                   foot_season="Season " + season_label, foot_src=src)
        open(os.path.join(OUT, "c", "club", prefix + _slug(clname(club)) + ".html"), "w").write(doc)
    print("cl 2001/02 club pages:", len(clubs))


def build_league_club_pages_2002(key, rounds_file, table_file, comp_page, comp_name, pers_file=None, prefix="", season_label="2001/02", src=SRC_2001, src_note=None):
    """A page per club for a 2001/02 league, from that league's own results."""
    import json
    _d = json.load(open(os.path.join(OUT, "data", rounds_file)))
    rounds = _d["rounds"] if isinstance(_d, dict) else _d
    _t = json.load(open(os.path.join(OUT, "data", table_file)))
    table = _t["table"] if isinstance(_t, dict) else _t
    pers = json.load(open(os.path.join(OUT, "data", pers_file))) if pers_file else {}
    src_note = src_note or "RSSSF archive of the season"
    os.makedirs(os.path.join(OUT, "c", "club"), exist_ok=True)
    MON = {m: i for i, m in enumerate(["Aug","Sep","Oct","Nov","Dec","Jan","Feb","Mar","Apr","May","Jun"], 1)}

    games = {}
    for r in rounds:
        for m in r["matches"]:
            hs = m.get("hs", m.get("hg")); as_ = m.get("as", m.get("ag"))
            sc = m.get("scorers", m.get("sc", ""))
            d = m.get("date", m.get("d", ""))
            games.setdefault(m["h"], []).append((d, m["h"], m["a"], hs, as_, sc, "H"))
            games.setdefault(m["a"], []).append((d, m["a"], m["h"], as_, hs, sc, "A"))

    def dkey(g):
        d = (g[0] or "").split()
        try:
            return (MON.get(d[0], 99), int(re.sub(r"\D", "", d[1] or "1")))
        except Exception:
            return (99, 99)

    for row in table:
        team = row["team"]
        gs = sorted(games.get(team, []), key=dkey)
        hw = hd = hl = aw = ad = al = 0
        hgf = hga = agf = aga = 0
        best = worst = None
        rows_html = ""
        for i, (date, h, a, hs, as_, sc, venue) in enumerate(gs, 1):
            res = "W" if hs > as_ else ("D" if hs == as_ else "L")
            if venue == "H":
                if res == "W": hw += 1
                elif res == "D": hd += 1
                else: hl += 1
                hgf += hs; hga += as_
            else:
                if res == "W": aw += 1
                elif res == "D": ad += 1
                else: al += 1
                agf += hs; aga += as_
            diff = hs - as_
            if diff > 0 and (best is None or diff > best[0]): best = (diff, h, a, hs, as_, date)
            if diff < 0 and (worst is None or diff < worst[0]): worst = (diff, h, a, hs, as_, date)
            cls = "w" if res == "W" else ("d" if res == "D" else "l")
            rows_html += (f'<tr><td class="ps">{i}</td><td class="l">{esc(date or "")}</td>'
                          f'<td class="l">{esc(a) if venue=="H" else "at " + esc(a)}</td>'
                          f'<td class="pts">{hs}&#8211;{as_}</td><td class="{cls}">{res}</td>'
                          f'<td class="l sc-td">{esc(sc or "")}</td></tr>')
        info = pers.get(team, {})
        facts = [("Final position", f'{row["pos"]} of {len(table)}'), ("Points", str(row["pts"])),
                 ("Record", f'{row["w"]}W {row["d"]}D {row["l"]}L'), ("Goals", f'{row["gf"]}&#8211;{row["ga"]}')]
        if info.get("manager"): facts.insert(0, ("Manager", esc(info["manager"])))
        if info.get("captain"): facts.append(("Captain", esc(info["captain"])))
        facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
        best_txt = (f'{esc(best[1])} {best[3]}&#8211;{best[4]} {esc(best[2])} ({best[5]})' if best else "none")
        worst_txt = (f'{esc(worst[2])} {worst[4]}&#8211;{worst[3]} {esc(worst[1])} ({worst[5]})' if worst else "none")
        mgr_note = "" if info.get("manager") else " The manager for this season is not carried yet."
        body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../../season-{season_label.replace("/", "-")}.html">Season {season_label}</a> <span>/</span> <a href="../../c/{comp_page}">{comp_name}</a></div>
  <div class="kicker"><div class="rule"></div><span>{comp_name} &#183; {season_label}</span></div>
  <h1>{esc(team)}</h1>
  <div class="comp-sub">Finished {row["pos"]} of {len(table)} with {row["pts"]} points &#183; {row["w"]}W {row["d"]}D {row["l"]}L</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="record"><div class="no">01</div><h2>The season</h2><div class="fill"></div>
    <div class="meta">{len(gs)} league matches</div></div>
  <div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Date</th><th class="l">Opponent</th>
    <th class="pts">Score</th><th></th><th class="l">Scorers</th></tr></thead><tbody>{rows_html}</tbody></table></div>
  <div class="sec-head" id="split"><div class="no">02</div><h2>Home and away</h2><div class="fill"></div>
    <div class="meta">From the same {len(gs)} results</div></div>
  <div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th class="l">Split</th><th>P</th><th>W</th><th>D</th><th>L</th><th>GF</th><th>GA</th></tr></thead><tbody>
    <tr><td class="l">Home</td><td>{hw+hd+hl}</td><td>{hw}</td><td>{hd}</td><td>{hl}</td><td>{hgf}</td><td>{hga}</td></tr>
    <tr><td class="l">Away</td><td>{aw+ad+al}</td><td>{aw}</td><td>{ad}</td><td>{al}</td><td>{agf}</td><td>{aga}</td></tr>
  </tbody></table></div>
  <div class="note" style="margin-top:26px"><div class="k">Biggest and heaviest</div>
    <p>Biggest win: {best_txt}. Heaviest defeat: {worst_txt}.</p></div>
  <div class="note"><div class="k">What is not here</div>
    <p>Every league match with its date, score and scorers, and the home and away split worked out from them. Not carried for this season yet: the squad list and the summer's transfers, which the 2000/01 club pages have.{mgr_note}</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results, dates and scorers from the {src_note}. The record and the splits are computed from the results, not copied.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>{comp_name} 2001/02</h3><p>The table, the rounds and every club.</p></div>
    <div class="lock"><b>Next</b><a href="../../c/{comp_page}" style="color:var(--brass)">Back to the league &#8594;</a></div>
  </div>
</div>
"""
        doc = page(f"{team} {season_label} — Anno Zero", body, root="../../", active="season",
                   nav_season="season-" + season_label.replace("/", "-") + ".html",
                   nav_label="Season " + season_label,
                   foot_season="Season " + season_label, foot_src=src)
        open(os.path.join(OUT, "c", "club", prefix + _slug(team) + ".html"), "w").write(doc)
    print(key, "club pages:", len(table))


def build_pl_club_pages_2002(rounds_file="pl2001.json", table_file="pl2001_table.json",
                             pers_file="pl2001_personnel.json", prefix="pl2001-",
                             season_label="2001/02", comp_page="premier-league-2001-02.html",
                             src=SRC_2001):
    """A page per Premier League club, from the season's own results."""
    import json
    rounds = json.load(open(os.path.join(OUT, "data", rounds_file)))
    table = json.load(open(os.path.join(OUT, "data", table_file)))
    pers = json.load(open(os.path.join(OUT, "data", pers_file)))
    os.makedirs(os.path.join(OUT, "c", "club"), exist_ok=True)

    games = {}
    for r in rounds:
        for m in r["matches"]:
            games.setdefault(m["h"], []).append((r["round"], m["date"], m["h"], m["a"], m["hs"], m["as"], m["scorers"], "H"))
            games.setdefault(m["a"], []).append((r["round"], m["date"], m["a"], m["h"], m["as"], m["hs"], m["scorers"], "A"))

    for row in table:
        team = row["team"]
        MON = {m: i for i, m in enumerate(["Aug","Sep","Oct","Nov","Dec","Jan","Feb","Mar","Apr","May"], 1)}
        def dkey(g):
            d = (g[1] or "").split()
            try:
                return (MON.get(d[0], 99), int(re.sub(r"\D", "", d[1] or "1")))
            except Exception:
                return (99, 99)
        gs = sorted(games.get(team, []), key=dkey)
        hw = hd = hl = aw = ad = al = 0
        hgf = hga = agf = aga = 0
        best = worst = None
        rows_html = ""
        for rnd, date, h, a, hs, as_, sc, venue in gs:
            res = "W" if hs > as_ else ("D" if hs == as_ else "L")
            if venue == "H":
                if res == "W": hw += 1
                elif res == "D": hd += 1
                else: hl += 1
                hgf += hs; hga += as_
            else:
                if res == "W": aw += 1
                elif res == "D": ad += 1
                else: al += 1
                agf += hs; aga += as_
            diff = hs - as_
            if diff > 0 and (best is None or diff > best[0]): best = (diff, h, a, hs, as_, date)
            if diff < 0 and (worst is None or diff < worst[0]): worst = (diff, h, a, hs, as_, date)
            cls = "w" if res == "W" else ("d" if res == "D" else "l")
            rows_html += (f'<tr><td class="ps">{rnd}</td><td class="l">{esc(date or "")}</td>'
                          f'<td class="l">{esc(a) if venue=="H" else "at " + esc(a)}</td>'
                          f'<td class="pts">{hs}&#8211;{as_}</td><td class="{cls}">{res}</td>'
                          f'<td class="l sc-td">{esc(sc or "")}</td></tr>')
        info = pers.get(team, {})
        facts = [("Final position", f'{row["pos"]} of 20'), ("Points", str(row["pts"])),
                 ("Record", f'{row["w"]}W {row["d"]}D {row["l"]}L'), ("Goals", f'{row["gf"]}&#8211;{row["ga"]}')]
        if info.get("manager"): facts.insert(0, ("Manager", esc(info["manager"])))
        if info.get("captain"): facts.append(("Captain", esc(info["captain"])))
        facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
        best_txt = (f'{esc(best[1])} {best[3]}&#8211;{best[4]} {esc(best[2])} ({best[5]})' if best else "none")
        worst_txt = (f'{esc(worst[2])} {worst[4]}&#8211;{worst[3]} {esc(worst[1])} ({worst[5]})' if worst else "none")
        body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../../season-{season_label.replace("/", "-")}.html">Season {season_label}</a> <span>/</span> <a href="../../c/{comp_page}">Premier League</a></div>
  <div class="kicker"><div class="rule"></div><span>Premier League &#183; {season_label}</span></div>
  <h1>{esc(team)}</h1>
  <div class="comp-sub">Finished {row["pos"]} of 20 with {row["pts"]} points &#183; {row["w"]}W {row["d"]}D {row["l"]}L</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="record"><div class="no">01</div><h2>The season</h2><div class="fill"></div>
    <div class="meta">All 38 league matches</div></div>
  <div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Date</th><th class="l">Opponent</th>
    <th class="pts">Score</th><th></th><th class="l">Scorers</th></tr></thead><tbody>{rows_html}</tbody></table></div>
  <div class="sec-head" id="split"><div class="no">02</div><h2>Home and away</h2><div class="fill"></div>
    <div class="meta">From the same 38 results</div></div>
  <div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th class="l">Split</th><th>P</th><th>W</th><th>D</th><th>L</th><th>GF</th><th>GA</th></tr></thead><tbody>
    <tr><td class="l">Home</td><td>{hw+hd+hl}</td><td>{hw}</td><td>{hd}</td><td>{hl}</td><td>{hgf}</td><td>{hga}</td></tr>
    <tr><td class="l">Away</td><td>{aw+ad+al}</td><td>{aw}</td><td>{ad}</td><td>{al}</td><td>{agf}</td><td>{aga}</td></tr>
  </tbody></table></div>
  <div class="note" style="margin-top:26px"><div class="k">Biggest and heaviest</div>
    <p>Biggest win: {best_txt}. Heaviest defeat: {worst_txt}.</p></div>
  <div class="note"><div class="k">What is not here</div>
    <p>Every one of the 38 league matches with its date, score and scorers, and the home and away split worked out from them. Not carried for this season yet: the squad list with dates of birth and previous clubs, and the summer's transfers &#8212; both of which the 2000/01 club pages have. The page says so rather than showing an empty section.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results, dates and scorers from the RSSSF archive of the 2001/02 English season, the same data behind the Premier League page. Manager, captain, kit and sponsor from the 2001&#8211;02 FA Premier League article on Wikipedia. The record and the splits are computed from the results, not copied.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Premier League 2001/02</h3><p>The table, the rounds and every club.</p></div>
    <div class="lock"><b>Next</b><a href="../../c/premier-league-2001-02.html" style="color:var(--brass)">Back to the league &#8594;</a></div>
  </div>
</div>
"""
        doc = page(f"{team} {season_label} — Anno Zero", body, root="../../", active="season",
                   nav_season=f"season-{season_label.replace('/', '-')}.html", nav_label="Season " + season_label,
                   foot_season="Season " + season_label, foot_src=src)
        open(os.path.join(OUT, "c", "club", prefix + _slug(team) + ".html"), "w").write(doc)
    print("pl 2001/02 club pages:", len(table))


def build_afcon_2002():
    """African Nations Cup 2002, Mali."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afcon2002.json")))
    R, T = d["rounds"], d["tables"]

    def row(m):
        lab = f'{m["date"]} &#183; {esc(m["city"])}'
        note = (" &#183; " + esc(m["note"])) if m.get("note") else ""
        return _legrow(lab + note, m["h"], m["a"], m["hs"], m["as_"], esc(m["sc"]))

    def table(t):
        rows = ""
        for x in t:
            gd = x["gf"] - x["ga"]
            rows += (f'<tr><td class="ps">{x["pos"]}</td><td class="l"><span class="cnm">{crest(x["team"], root="../")}'
                     f'<span>{esc(x["team"].title())}</span></span></td><td>{x["p"]}</td><td>{x["w"]}</td><td>{x["d"]}</td>'
                     f'<td>{x["l"]}</td><td>{x["gf"]}</td><td>{x["ga"]}</td><td>{gd:+d}</td><td class="pts">{x["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>' + rows + '</tbody></table>')

    parts, no = "", 2
    for g in "ABCD":
        key = "Group " + g
        parts += (f'<div class="sec-head" id="g{g.lower()}"><div class="no">{no:02d}</div><h2>Group {g}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(R[key])} matches</div></div>'
                  + table(T[key]) + '<div class="ko-div">Matches</div>' + "".join(row(m) for m in R[key]))
        no += 1
    for key, label in (("Quarterfinals", "Quarter-finals"), ("Semifinals", "Semi-finals"),
                       ("Third Place Match", "Third place"), ("Final", "The final")):
        ms = R.get(key, [])
        if not ms: continue
        parts += (f'<div class="sec-head" id="k{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} matches</div></div>'
                  + '<div class="ko-div">Results</div>' + "".join(row(m) for m in ms))
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Stade du 26 Mars, Bamako &#183; 10 February 2002 &#183; 50,000</div>
      <div class="fc-line">
        <div class="fc-t"><span>Cameroon</span>{crest("Cameroon", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;0</div>
        <div class="fc-t">{crest("Senegal", root="../", cls="fc-cr")}<span>Senegal</span></div>
      </div>
      <div class="fc-sub">Cameroon won 3&#8211;2 on penalties after extra time</div>
      <div class="fc-goals"><span>No goals in 120 minutes</span><span>Shoot-out: Cameroon 3, Senegal 2</span></div>
    </div>"""

    facts = [("Teams", "16"), ("Matches", "32"), ("Dates", "19 January — 10 February 2002"),
             ("Host", "Mali"), ("Champions", "Cameroon")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2001-02.html">Season 2001/02</a> <span>/</span> <a href="../season-2001-02.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>International &#183; Africa</span></div>
  <h1>African Nations<br>Cup</h1>
  <div class="comp-sub">Mali &#183; 16 teams &#183; 32 matches &#183; 19 January — 10 February 2002</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Bamako &#183; 10 February 2002</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Cameroon won their fourth African title without scoring in the final: 0&#8211;0 after extra time, then 3&#8211;2 on penalties against Senegal in Bamako. It was the second successive tournament decided that way between the two, and it sent Cameroon to the World Cup that summer as African champions. Egypt had gone out in the quarter-finals, beaten 1&#8211;0 by Cameroon in Sikasso, after finishing second in their group behind Senegal.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All 32 matches with date, city, score and scorers, and the four final group tables as the source prints them. The tables have not been recomputed from the matches here. Not carried: line-ups, attendances except the final's, cards, and video &#8212; no watch link is published until one is opened and checked against the fixture and score.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, venue and scorer from the RSSSF archive of the 2002 African Nations Cup finals in Mali, prepared by Karel Stokkermans. The final's attendance and the shoot-out come from the same archive's detailed match file. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2001/02</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2001-02.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("African Nations Cup 2002 — Anno Zero", body, root="../", active="season",
               nav_season="season-2001-02.html", nav_label="Season 2001/02",
               foot_season=FOOT_2001, foot_src=SRC_2001)
    open(os.path.join(OUT, "c", "afcon-2002.html"), "w").write(doc)
    print("afcon 2002 built:", sum(len(v) for v in R.values()), "matches")


def build_wc_2002():
    """FIFA World Cup 2002, Korea and Japan."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "wc2002.json")))
    ms, tables = d["matches"], d["tables"]

    def row(m):
        sc = ""
        if m["hsc"]: sc += f'{esc(m["h"])}: {esc(m["hsc"])}'
        if m["asc"]: sc += ("; " if sc else "") + f'{esc(m["a"])}: {esc(m["asc"])}'
        lab = f'{m["date"]} &#183; {esc(m["city"])}'
        if m["att"]: lab += " &#183; " + m["att"]
        return _legrow(lab, m["h"].title(), m["a"].title(), m["hs"], m["as_"], sc)

    def table(t):
        rows = ""
        for x in t:
            gd = x["gf"] - x["ga"]
            rows += (f'<tr><td class="ps">{x["pos"]}</td><td class="l"><span class="cnm">{crest(x["team"].title(), root="../")}'
                     f'<span>{esc(x["team"].title())}</span></span></td><td>{x["p"]}</td><td>{x["w"]}</td><td>{x["d"]}</td>'
                     f'<td>{x["l"]}</td><td>{x["gf"]}</td><td>{x["ga"]}</td><td>{gd:+d}</td><td class="pts">{x["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>' + rows + '</tbody></table>')

    parts, no = "", 3
    for g in "ABCDEFGH":
        key = "Group " + g
        gm = [m for m in ms if m["sect"] == key]
        parts += (f'<div class="sec-head" id="g{g.lower()}"><div class="no">{no:02d}</div><h2>Group {g}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(gm)} matches</div></div>'
                  + table(tables[key]) + '<div class="ko-div">Matches</div>' + "".join(row(m) for m in gm))
        no += 1
    for key, label in (("1/8 Finals", "Round of 16"), ("Quarterfinals", "Quarter-finals"),
                       ("Semifinals", "Semi-finals"), ("Third Place Match", "Third place"), ("Final", "The final")):
        gm = [m for m in ms if m["sect"] == key]
        if not gm: continue
        parts += (f'<div class="sec-head" id="ko{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(gm)} matches</div></div>'
                  + '<div class="ko-div">Results</div>' + "".join(row(m) for m in gm))
        no += 1

    fin = [m for m in ms if m["sect"] == "Final"][0]
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; International Stadium Yokohama &#183; 30 June 2002 &#183; 69,029</div>
      <div class="fc-line">
        <div class="fc-t"><span>Germany</span>{crest("Germany", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;2</div>
        <div class="fc-t">{crest("Brazil", root="../", cls="fc-cr")}<span>Brazil</span></div>
      </div>
      <div class="fc-sub">Brazil's fifth World Cup, and Ronaldo's tournament</div>
      <div class="fc-goals"><span></span><span>Ronaldo 67&#8242;, 79&#8242;</span></div>
    </div>"""

    facts = [("Teams", "32"), ("Matches", str(len(ms))), ("Dates", "31 May — 30 June 2002"),
             ("Hosts", "Korea and Japan"), ("Champions", "Brazil")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2001-02.html">Season 2001/02</a> <span>/</span> <a href="../season-2001-02.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>International</span></div>
  <h1>World<br>Cup</h1>
  <div class="comp-sub">Korea and Japan &#183; 32 teams &#183; 64 matches &#183; 31 May — 30 June 2002</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Yokohama &#183; 30 June 2002</div></div>
  {final_html}
  {watch_section("02", "Watch the final", "Opened and checked, 24 December 2026", [
     {"fix":"Germany 0&#8211;2 Brazil","ctx":"The final &#183; International Stadium Yokohama &#183; 30 June 2002",
      "links":[("Full match &#183; FIFA's channel","","NUhOBQejuPE","full")]},
   ], "FIFA's own upload of the full final, on the right match and the right scoreline.")}

  <p class="lede" style="margin-top:26px">Brazil won their fifth World Cup with two second-half goals from Ronaldo, the first after Oliver Kahn spilled Rivaldo's shot, and he finished the tournament with eight goals. Germany had reached the final with three 1&#8211;0 wins in the knockout rounds and lost Michael Ballack to suspension for the final itself. It was the first World Cup in Asia, and the first with two host countries.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All 64 matches with date, city, attendance, score and scorers, and all eight final group tables. The tables come from the source as printed and have not been recomputed from the matches here. Not carried: line-ups (the source prints both teams and the cards for every match, and they are the next thing to go on this page), and video &#8212; no watch link is published until one is opened and checked against the fixture and score.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, venue, attendance and scorer from the RSSSF archive of the 2002 World Cup match details. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2001/02</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2001-02.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("World Cup 2002 — Anno Zero", body, root="../", active="season",
               nav_season="season-2001-02.html", nav_label="Season 2001/02",
               foot_season=FOOT_2001, foot_src=SRC_2001)
    open(os.path.join(OUT, "c", "world-cup-2002.html"), "w").write(doc)
    print("world cup 2002 built:", len(ms), "matches")


def build_uefa_2002():
    """UEFA Cup 2001/02 - Feyenoord at De Kuip."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "uefa2002.json")))

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    titles = {"Qualifying Phase": "Qualifying round", "First Round": "First round", "Second Round": "Second round",
              "Third Round": "Third round", "Quarter-Finals": "Quarter-finals", "Semi-Finals": "Semi-finals"}
    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles: continue
        ties = r["ties"]
        total += len(ties)
        out = f'<div class="ko-div">{len(ties)} ties</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
            note = ""
            if not m["agg"]: note = " &#183; the source gives no aggregate column for this tie, so it is the two legs added"
            elif m["agg"].endswith("x"): note = " &#183; second leg a day earlier than scheduled"
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                    + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2) + '</div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc(r["meta"].split("(")[-1].rstrip(")"))}</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Stadion Feyenoord, Rotterdam &#183; 8 May 2002 &#183; 48,500</div>
      <div class="fc-line">
        <div class="fc-t"><span>Feyenoord</span>{crest("Feyenoord", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;2</div>
        <div class="fc-t">{crest("Borussia Dortmund", root="../", cls="fc-cr")}<span>Borussia Dortmund</span></div>
      </div>
      <div class="fc-sub">Feyenoord won the UEFA Cup in their own stadium</div>
      <div class="fc-goals"><span>Van Hooijdonk 33&#8242; pen, 40&#8242;, Tomasson 50&#8242;</span><span>Amoroso 47&#8242; pen, Koller 58&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "De Kuip, Rotterdam &#183; 8 May &#183; att. 48,500", "Feyenoord", "Borussia Dortmund", 3, 2, "", "", *es_scorers("Van Hooijdonk 33pen, 40, Tomasson 50", 3, 2))}
    </div>"""

    lineups = """<div class="note" style="margin-top:26px"><div class="k">The two teams</div>
      <p><b>Feyenoord</b> &#183; Zoetebier; Gyan, Van Wonderen, Paauwe, Rzasa; Kalou (Elmander 76), Bosvelt, Ono (De Haan 85), Van Persie (Leonardo 63); Tomasson, Van Hooijdonk.<br>
      <b>Borussia Dortmund</b> &#183; Lehmann; Evanilson, Worns, Kohler, Dede; Ricken (Heinrich 70), Reuter, Rosicky, Ewerthon (Addo 61); Koller, Amoroso.<br>
      Kohler was sent off after 31 minutes. Referee: Vitor Melo Pereira (Portugal).</p></div>"""

    facts = [("Winner", "Feyenoord"), ("Final", "3&#8211;2 v Borussia Dortmund"),
             ("Venue", "Stadion Feyenoord, Rotterdam"), ("Date", "8 May 2002"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2001-02.html">Season 2001/02</a> <span>/</span> <a href="../season-2001-02.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>UEFA<br>Cup</h1>
  <div class="comp-sub">{total} ties &#183; qualifying round to the final &#183; August 2001 — 8 May 2002</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">De Kuip, Rotterdam &#183; 8 May 2002</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Feyenoord won the 2002 UEFA Cup in their own ground, in front of 48,500, with two goals from Pierre van Hooijdonk either side of half-time and a third from Jon Dahl Tomasson five minutes after the restart. Dortmund, who had Jurgen Kohler sent off after half an hour, came back twice through Amoroso's penalty and Jan Koller, but never levelled. It remains the last European trophy a Dutch club has won.</p>
  {lineups}
  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie of the competition, from the qualifying round in August to the final, with both legs, the aggregate and the scorers where the source gives them. Not carried: lineups except the final's, attendances except the final's, and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess. Ties the source marks with a note (a leg played at a neutral ground or on a different date) keep that note.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance and referee from the RSSSF archive of the UEFA Champions League and UEFA Cup 2001/02, prepared by Jiri Slavik and Karel Stokkermans. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2001/02</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2001-02.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Cup 2001/02 — Anno Zero", body, root="../", active="season",
               nav_season="season-2001-02.html", nav_label="Season 2001/02",
               foot_season=FOOT_2001, foot_src=SRC_2001)
    open(os.path.join(OUT, "c", "uefa-cup-2001-02.html"), "w").write(doc)
    print("uefa 2002 built:", total, "ties")


def build_uefa_2003():
    """UEFA Cup 2002/03 - Porto beat Celtic in Seville."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "uefa2003.json")))

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    titles = {"Qualifying Phase": "Qualifying round", "First Round": "First round", "Second Round": "Second round",
              "Third Round": "Third round", "Fourth Round": "Fourth round",
              "Quarter-Finals": "Quarter-finals", "Semi-Finals": "Semi-finals"}
    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles: continue
        ties = r["ties"]
        total += len(ties)
        out = f'<div class="ko-div">{len(ties)} ties</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
            note = ""
            if not m["agg"]: note = " &#183; the source gives no aggregate column for this tie, so it is the two legs added"
            elif m["agg"].endswith("x"): note = " &#183; second leg a day earlier than scheduled"
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                    + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2) + '</div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc(r["meta"].split("(")[-1].rstrip(")"))}</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Olimpico, Sevilla &#183; 21 May 2003</div>
      <div class="fc-line">
        <div class="fc-t"><span>Celtic</span>{crest("Celtic", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;3</div>
        <div class="fc-t">{crest("FC Porto", root="../", cls="fc-cr")}<span>Porto</span></div>
      </div>
      <div class="fc-sub">After extra time &#183; Jose Mourinho's first European trophy</div>
      <div class="fc-goals"><span>Larsson 47&#8242;, 57&#8242;</span><span>Derlei 45+1&#8242;, 115&#8242;, Alenichev 54&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Olimpico, Sevilla &#183; 21 May &#183; after extra time", "Celtic", "FC Porto", 2, 3, "", "", *es_scorers("Larsson 47, 57", 2, 3))}
    </div>"""

    lineups = ""


    facts = [("Winner", "Porto"), ("Final", "3&#8211;2 v Celtic, after extra time"),
             ("Venue", "Olimpico, Sevilla"), ("Date", "21 May 2003"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2002-03.html">Season 2002/03</a> <span>/</span> <a href="../season-2002-03.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>UEFA<br>Cup</h1>
  <div class="comp-sub">{total} ties &#183; qualifying round to the final &#183; August 2002 — 21 May 2003</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Olimpico, Sevilla &#183; 21 May 2003</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Porto won the 2003 UEFA Cup in extra time in Seville, Derlei scoring the fifth goal of the night in the 115th minute after Henrik Larsson had twice brought Celtic level. It was Jose Mourinho's first European trophy in his first full season at the club, and the side that would win the Champions League twelve months later. Porto had beaten Lazio in the semi-final; Celtic had come through against Boavista.</p>
  {lineups}
  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie of the competition, from the qualifying round in August to the final, with both legs, the aggregate and the scorers where the source gives them. Not carried: lineups, attendances and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess. Ties the source marks with a note (a leg played at a neutral ground or on a different date) keep that note.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance and referee from the RSSSF archive of the UEFA Champions League and UEFA Cup 2002/03. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2002/03</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2002-03.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Cup 2002/03 — Anno Zero", body, root="../", active="season",
               nav_season="season-2002-03.html", nav_label="Season 2002/03",
               foot_season="Season 2002/03", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "uefa-cup-2002-03.html"), "w").write(doc)
    print("uefa 2003 built:", total, "ties")


def build_uefa_2004():
    """UEFA Cup 2003/04 - Valencia beat Marseille in Gothenburg."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "uefa2004.json")))

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    titles = {"Qualifying Phase": "Qualifying round", "First Round": "First round", "Second Round": "Second round",
              "Third Round": "Third round", "Fourth Round": "Fourth round",
              "Quarter-Finals": "Quarter-finals", "Semi-Finals": "Semi-finals"}
    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles: continue
        ties = r["ties"]
        total += len(ties)
        out = f'<div class="ko-div">{len(ties)} ties</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
            note = ""
            if not m["agg"]: note = " &#183; the source gives no aggregate column for this tie, so it is the two legs added"
            elif m["agg"].endswith("x"): note = " &#183; second leg a day earlier than scheduled"
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                    + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2) + '</div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc(r["meta"].split("(")[-1].rstrip(")"))}</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Nea Ullevi, Gothenburg &#183; 19 May 2004</div>
      <div class="fc-line">
        <div class="fc-t"><span>Valencia</span>{crest("Valencia", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;0</div>
        <div class="fc-t">{crest("Olympique Marseille", root="../", cls="fc-cr")}<span>Marseille</span></div>
      </div>
      <div class="fc-sub">Rafael Benitez's Valencia, the Spanish champions, won it in Gothenburg</div>
      <div class="fc-goals"><span>Vicente 45&#8242; pen, Mista 58&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Nea Ullevi, Gothenburg &#183; 19 May", "Valencia", "Olympique Marseille", 2, 0, "", "", *es_scorers("Vicente 45pen, Mista 58", 2, 0))}
    </div>"""

    lineups = ""


    facts = [("Winner", "Valencia"), ("Final", "2&#8211;0 v Marseille"),
             ("Venue", "Nea Ullevi, Gothenburg"), ("Date", "19 May 2004"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2003-04.html">Season 2003/04</a> <span>/</span> <a href="../season-2003-04.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>UEFA<br>Cup</h1>
  <div class="comp-sub">{total} ties &#183; qualifying round to the final &#183; August 2003 — 19 May 2004</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Nea Ullevi, Gothenburg &#183; 19 May 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Valencia won the 2003/04 UEFA Cup with a goal in each half in Gothenburg: Vicente from the penalty spot on the stroke of half-time, after Fabien Barthez had been sent off, and Mista just before the hour. It was Rafael Benitez's first European trophy, won in the same month his side took the Spanish league. Valencia had beaten Villarreal in an all-Spanish semi-final; Marseille had come through against Newcastle United.</p>
  {lineups}
  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie of the competition, from the qualifying round in August to the final, with both legs, the aggregate and the scorers where the source gives them. Not carried: lineups, attendances and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess. Ties the source marks with a note (a leg played at a neutral ground or on a different date) keep that note.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance and referee from the RSSSF archive of the UEFA Champions League and UEFA Cup 2003/04. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2003/04</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2003-04.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Cup 2003/04 — Anno Zero", body, root="../", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "uefa-cup-2003-04.html"), "w").write(doc)
    print("uefa 2004 built:", total, "ties")


def build_league_cup_2002():
    """League Cup 2001/02 - Blackburn's first trophy since 1995."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "leagcup2002.json")))
    by = {r["name"]: r["matches"] for r in d}
    titles = [("First Round", "First round"), ("Second Round", "Second round"), ("Third Round", "Third round"),
              ("Fourth Round", "Fourth round"), ("Quarterfinals", "Quarter-finals")]
    total = sum(len(v) for v in by.values())
    parts, no = "", 2
    for key, label in titles:
        ms = by.get(key, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            lab = (m["date"] or "") + ((" &#183; " + esc(m["note"])) if m["note"] else "")
            out += cl_row(i, lab, m["h"], m["a"], m["hs"], m["as_"], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} matches</div></div>{out}')
        no += 1

    # semi-finals as ties
    semis = by.get("Semifinals", [])
    first = [m for m in semis if m["leg"] == "First Legs"]
    second = [m for m in semis if m["leg"] == "Second Legs"]
    ties = []
    for f in first:
        s2 = next((x for x in second if {x["h"], x["a"]} == {f["h"], f["a"]}), None)
        if s2:
            ties.append((f, s2))
    semi_html = '<div class="ko-div">Two legs</div>'
    for i, (f, s2) in enumerate(ties, 1):
        agg = f"{f['hs']+s2['as_']}-{f['as_']+s2['hs']}"
        gh1, ga1 = es_scorers(f["sc"], f["hs"], f["as_"])
        gh2, ga2 = es_scorers(s2["sc"], s2["hs"], s2["as_"])
        semi_html += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                      f'<div class="ko-t">{esc(f["h"])} v {esc(f["a"])}</div>'
                      f'<div class="ko-agg">{agg} on aggregate</div></div>'
                      + cl_row(1, "first leg &#183; " + (f["date"] or ""), f["h"], f["a"], f["hs"], f["as_"], "", "", gh1, ga1)
                      + cl_row(2, "second leg &#183; " + (s2["date"] or ""), s2["h"], s2["a"], s2["hs"], s2["as_"], "", "", gh2, ga2)
                      + '</div>')

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 24 February 2002 &#183; 72,500</div>
      <div class="fc-line">
        <div class="fc-t"><span>Blackburn Rovers</span>{crest("Blackburn", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Tottenham", root="../", cls="fc-cr")}<span>Tottenham Hotspur</span></div>
      </div>
      <div class="fc-sub">Blackburn's first trophy since the 1995 league title</div>
      <div class="fc-goals"><span>Jansen 25&#8242;, Cole 69&#8242;</span><span>Ziege 33&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Millennium Stadium, Cardiff &#183; 24 Feb &#183; att. 72,500", "Blackburn", "Tottenham", 2, 1, "", "", *es_scorers("Jansen 25, Cole 69", 2, 1))}
    </div>"""

    facts = [("Winner", "Blackburn Rovers"), ("Final", "2&#8211;1 v Tottenham Hotspur"),
             ("Final venue", "Millennium Stadium, Cardiff"), ("Final date", "24 February 2002"),
             ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2001-02.html">Season 2001/02</a> <span>/</span> <a href="../season-2001-02.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>League<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; August 2001 — 24 February 2002</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Millennium Stadium, Cardiff &#183; 24 February 2002</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Graeme Souness's Blackburn won the 2002 League Cup with a goal in each half from Matt Jansen and Andy Cole, either side of Christian Ziege's equaliser, and it was the club's first trophy since they won the Premier League in 1995. They had come through a semi-final against Sheffield Wednesday that turned on the second leg at Ewood Park, where Blackburn scored four.</p>

  {parts}
  <div class="sec-head" id="semis"><div class="no">07</div><h2>Semi-finals</h2><div class="fill"></div>
    <div class="meta">2 ties &#183; two legs</div></div>
  {semi_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, with the scorers where the source gives them and the extra-time and penalty notes as printed. The first four rounds are single matches; the semi-finals were two legs and are shown as ties with the aggregate computed from them. Not carried: attendances except the final's, lineups, and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance from the RSSSF archive of the 2001/02 English season, prepared by Ian King and Daniel Dalence Garcia. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2001/02</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2001-02.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("League Cup 2001/02 — Anno Zero", body, root="../", active="season",
               nav_season="season-2001-02.html", nav_label="Season 2001/02",
               foot_season=FOOT_2001, foot_src=SRC_2001)
    open(os.path.join(OUT, "c", "league-cup-2001-02.html"), "w").write(doc)
    print("league cup 2002 built:", total, "matches")


def build_league_cup_2003():
    """League Cup 2002/03 - Liverpool beat Manchester United in Cardiff."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "leagcup2003.json")))
    by = {r["name"]: r["matches"] for r in d}
    titles = [("First Round", "First round"), ("Second Round", "Second round"), ("Third Round", "Third round"),
              ("Fourth Round", "Fourth round"), ("Quarterfinals", "Quarter-finals")]
    total = sum(len(v) for v in by.values())
    parts, no = "", 2
    for key, label in titles:
        ms = by.get(key, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            lab = (m["date"] or "") + ((" &#183; " + esc(m["note"])) if m["note"] else "")
            out += cl_row(i, lab, m["h"], m["a"], m["hs"], m["as_"], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} matches</div></div>{out}')
        no += 1

    # semi-finals as ties
    semis = by.get("Semifinals", [])
    first = [m for m in semis if m["leg"] == "First Legs"]
    second = [m for m in semis if m["leg"] == "Second Legs"]
    ties = []
    for f in first:
        s2 = next((x for x in second if {x["h"], x["a"]} == {f["h"], f["a"]}), None)
        if s2:
            ties.append((f, s2))
    semi_html = '<div class="ko-div">Two legs</div>'
    for i, (f, s2) in enumerate(ties, 1):
        agg = f"{f['hs']+s2['as_']}-{f['as_']+s2['hs']}"
        gh1, ga1 = es_scorers(f["sc"], f["hs"], f["as_"])
        gh2, ga2 = es_scorers(s2["sc"], s2["hs"], s2["as_"])
        semi_html += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                      f'<div class="ko-t">{esc(f["h"])} v {esc(f["a"])}</div>'
                      f'<div class="ko-agg">{agg} on aggregate</div></div>'
                      + cl_row(1, "first leg &#183; " + (f["date"] or ""), f["h"], f["a"], f["hs"], f["as_"], "", "", gh1, ga1)
                      + cl_row(2, "second leg &#183; " + (s2["date"] or ""), s2["h"], s2["a"], s2["hs"], s2["as_"], "", "", gh2, ga2)
                      + '</div>')

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 2 March 2003</div>
      <div class="fc-line">
        <div class="fc-t"><span>Liverpool</span>{crest("Liverpool", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;0</div>
        <div class="fc-t">{crest("Manchester United", root="../", cls="fc-cr")}<span>Manchester United</span></div>
      </div>
      <div class="fc-sub">Liverpool's second trophy in three seasons under Gerard Houllier</div>
      <div class="fc-goals"><span>Gerrard 39&#8242;, Owen 86&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Millennium Stadium, Cardiff &#183; 2 Mar", "Liverpool", "Manchester United", 2, 0, "", "", *es_scorers("Gerrard 39, Owen 86", 2, 0))}
    </div>"""

    facts = [("Winner", "Liverpool"), ("Final", "2&#8211;0 v Manchester United"),
             ("Final venue", "Millennium Stadium, Cardiff"), ("Final date", "2 March 2003"),
             ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2002-03.html">Season 2002/03</a> <span>/</span> <a href="../season-2002-03.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>League<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; August 2002 — 2 March 2003</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Millennium Stadium, Cardiff &#183; 2 March 2003</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Steven Gerrard's low drive after 39 minutes and Michael Owen's finish six minutes from time won Liverpool the 2003 League Cup at Cardiff's Millennium Stadium, against a Manchester United side that had knocked out Blackburn in the semi-final. Liverpool had needed extra time to get past Sheffield United in theirs, Owen scoring the second leg's second goal in the 107th minute to win the tie 3&#8211;2 on aggregate.</p>

  {parts}
  <div class="sec-head" id="semis"><div class="no">07</div><h2>Semi-finals</h2><div class="fill"></div>
    <div class="meta">2 ties &#183; two legs</div></div>
  {semi_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, with the scorers where the source gives them and the extra-time and penalty notes as printed. The first four rounds are single matches; the semi-finals were two legs and are shown as ties with the aggregate computed from them. Not carried: attendances (the source does not print one for this final), lineups, and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance from the RSSSF archive of the 2002/03 English season. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2002/03</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2002-03.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("League Cup 2002/03 — Anno Zero", body, root="../", active="season",
               nav_season="season-2002-03.html", nav_label="Season 2002/03",
               foot_season="Season 2002/03", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "league-cup-2002-03.html"), "w").write(doc)
    print("league cup 2003 built:", total, "matches")


def build_league_cup_2004():
    """League Cup 2003/04 - Middlesbrough's first major trophy."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "leagcup2004.json")))
    by = {r["name"]: r["matches"] for r in d}
    titles = [("First Round", "First round"), ("Second Round", "Second round"), ("Third Round", "Third round"),
              ("Fourth Round", "Fourth round"), ("Quarterfinals", "Quarter-finals")]
    total = sum(len(v) for v in by.values())
    parts, no = "", 2
    for key, label in titles:
        ms = by.get(key, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            lab = (m["date"] or "") + ((" &#183; " + esc(m["note"])) if m["note"] else "")
            out += cl_row(i, lab, m["h"], m["a"], m["hs"], m["as_"], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} matches</div></div>{out}')
        no += 1

    # semi-finals as ties
    semis = by.get("Semifinals", [])
    first = [m for m in semis if m["leg"] == "First Legs"]
    second = [m for m in semis if m["leg"] == "Second Legs"]
    ties = []
    for f in first:
        s2 = next((x for x in second if {x["h"], x["a"]} == {f["h"], f["a"]}), None)
        if s2:
            ties.append((f, s2))
    semi_html = '<div class="ko-div">Two legs</div>'
    for i, (f, s2) in enumerate(ties, 1):
        agg = f"{f['hs']+s2['as_']}-{f['as_']+s2['hs']}"
        gh1, ga1 = es_scorers(f["sc"], f["hs"], f["as_"])
        gh2, ga2 = es_scorers(s2["sc"], s2["hs"], s2["as_"])
        semi_html += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                      f'<div class="ko-t">{esc(f["h"])} v {esc(f["a"])}</div>'
                      f'<div class="ko-agg">{agg} on aggregate</div></div>'
                      + cl_row(1, "first leg &#183; " + (f["date"] or ""), f["h"], f["a"], f["hs"], f["as_"], "", "", gh1, ga1)
                      + cl_row(2, "second leg &#183; " + (s2["date"] or ""), s2["h"], s2["a"], s2["hs"], s2["as_"], "", "", gh2, ga2)
                      + '</div>')

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 29 February 2004</div>
      <div class="fc-line">
        <div class="fc-t"><span>Bolton Wanderers</span>{crest("Bolton Wanderers", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;2</div>
        <div class="fc-t">{crest("Middlesbrough", root="../", cls="fc-cr")}<span>Middlesbrough</span></div>
      </div>
      <div class="fc-sub">Middlesbrough's first major trophy, in Steve McClaren's third season</div>
      <div class="fc-goals"><span>Davies 21&#8242;</span><span>Job 2&#8242;, Zenden 7&#8242; pen</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Millennium Stadium, Cardiff &#183; 29 Feb", "Bolton Wanderers", "Middlesbrough", 1, 2, "", "", *es_scorers("Davies 21", 1, 2))}
    </div>"""

    facts = [("Winner", "Middlesbrough"), ("Final", "2&#8211;1 v Bolton Wanderers"),
             ("Final venue", "Millennium Stadium, Cardiff"), ("Final date", "29 February 2004"),
             ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2003-04.html">Season 2003/04</a> <span>/</span> <a href="../season-2003-04.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>League<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; August 2003 — 29 February 2004</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Millennium Stadium, Cardiff &#183; 29 February 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Middlesbrough won their first major trophy with two goals in the opening seven minutes at Cardiff: Boudewijn Zenden from the penalty spot, then Joseph-Desire Job, either side of nothing much, and Kevin Davies pulled one back for Bolton on 21 minutes. They had beaten Arsenal over two legs in the semi-final, 1&#8211;0 at Highbury and 2&#8211;1 at the Riverside.</p>

  {parts}
  <div class="sec-head" id="semis"><div class="no">07</div><h2>Semi-finals</h2><div class="fill"></div>
    <div class="meta">2 ties &#183; two legs</div></div>
  {semi_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, with the scorers where the source gives them and the extra-time and penalty notes as printed. The first four rounds are single matches; the semi-finals were two legs and are shown as ties with the aggregate computed from them. Not carried: attendances (the source does not print one for this final), lineups, and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance from the RSSSF archive of the 2003/04 English season. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2003/04</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2003-04.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("League Cup 2003/04 — Anno Zero", body, root="../", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "league-cup-2003-04.html"), "w").write(doc)
    print("league cup 2004 built:", total, "matches")


def build_league_cup_2005():
    """League Cup 2004/05 - Chelsea beat Liverpool after extra time in Cardiff."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "leagcup2005.json")))
    by = {r["name"]: r["matches"] for r in d}
    titles = [("First Round", "First round"), ("Second Round", "Second round"), ("Third Round", "Third round"),
              ("Fourth Round", "Fourth round"), ("Quarterfinals", "Quarter-finals")]
    total = sum(len(v) for v in by.values())
    parts, no = "", 2
    for key, label in titles:
        ms = by.get(key, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            lab = (m["date"] or "") + ((" &#183; " + esc(m["note"])) if m["note"] else "")
            out += cl_row(i, lab, m["h"], m["a"], m["hs"], m["as_"], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} matches</div></div>{out}')
        no += 1

    # semi-finals as ties
    semis = by.get("Semifinals", [])
    first = [m for m in semis if m["leg"] == "First Legs"]
    second = [m for m in semis if m["leg"] == "Second Legs"]
    ties = []
    for f in first:
        s2 = next((x for x in second if {x["h"], x["a"]} == {f["h"], f["a"]}), None)
        if s2:
            ties.append((f, s2))
    semi_html = '<div class="ko-div">Two legs</div>'
    for i, (f, s2) in enumerate(ties, 1):
        agg = f"{f['hs']+s2['as_']}-{f['as_']+s2['hs']}"
        gh1, ga1 = es_scorers(f["sc"], f["hs"], f["as_"])
        gh2, ga2 = es_scorers(s2["sc"], s2["hs"], s2["as_"])
        semi_html += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                      f'<div class="ko-t">{esc(f["h"])} v {esc(f["a"])}</div>'
                      f'<div class="ko-agg">{agg} on aggregate</div></div>'
                      + cl_row(1, "first leg &#183; " + (f["date"] or ""), f["h"], f["a"], f["hs"], f["as_"], "", "", gh1, ga1)
                      + cl_row(2, "second leg &#183; " + (s2["date"] or ""), s2["h"], s2["a"], s2["hs"], s2["as_"], "", "", gh2, ga2)
                      + '</div>')

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 27 February 2005 &#183; 78,000</div>
      <div class="fc-line">
        <div class="fc-t"><span>Chelsea</span>{crest("Chelsea", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;2</div>
        <div class="fc-t">{crest("Liverpool", root="../", cls="fc-cr")}<span>Liverpool</span></div>
      </div>
      <div class="fc-sub">After extra time &#183; Jose Mourinho's first trophy in England</div>
      <div class="fc-goals"><span>Gerrard 79&#8242; og, Drogba 107&#8242;, Kezman 112&#8242;</span><span>Riise 1&#8242;, Nunez 113&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Millennium Stadium, Cardiff &#183; 27 Feb &#183; att. 78,000", "Chelsea", "Liverpool", 3, 2, "", "", *es_scorers("Gerrard 79og, Drogba 107, Kezman 112; Riise 1, Nunez 113", 3, 2))}
    </div>"""

    facts = [("Winner", "Chelsea"), ("Final", "3&#8211;2 v Liverpool, after extra time"),
             ("Final venue", "Millennium Stadium, Cardiff"), ("Final date", "27 February 2005"),
             ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>League<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; August 2004 &#8212; 27 February 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Millennium Stadium, Cardiff &#183; 27 February 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Chelsea won the 2005 League Cup with three goals in extra time against Liverpool, after John Arne Riise had given Liverpool the lead inside the first minute and Steven Gerrard had turned a cross into his own net on 79. Didier Drogba and Mateja Kezman scored in the added period before Antonio Nunez pulled one back. It was Jose Mourinho&#8217;s first trophy in England and Chelsea&#8217;s first League Cup since 1998.</p>

  {parts}
  <div class="sec-head" id="semis"><div class="no">07</div><h2>Semi-finals</h2><div class="fill"></div>
    <div class="meta">2 ties &#183; two legs</div></div>
  {semi_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, with the scorers where the source gives them and the extra-time and penalty notes as printed. The first four rounds are single matches; the semi-finals were two legs and are shown as ties with the aggregate computed from them. Not carried: lineups, the card count, and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance from the RSSSF archive of the 2004/05 English season. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("League Cup 2004/05 — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "c", "league-cup-2004-05.html"), "w").write(doc)
    print("league cup 2005 built:", total, "matches")


def build_league_cup_2006():
    """League Cup 2005/06 - Manchester United beat Wigan 4-0."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "leagcup2006.json")))
    by = {r["name"]: r["matches"] for r in d}
    titles = [("First Round", "First round"), ("Second Round", "Second round"), ("Third Round", "Third round"),
              ("Fourth Round", "Fourth round"), ("Quarterfinals", "Quarter-finals")]
    total = sum(len(v) for v in by.values())
    parts, no = "", 2
    for key, label in titles:
        ms = by.get(key, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            lab = (m["date"] or "") + ((" &#183; " + esc(m["note"])) if m["note"] else "")
            out += cl_row(i, lab, m["h"], m["a"], m["hs"], m["as_"], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} matches</div></div>{out}')
        no += 1

    # semi-finals as ties
    semis = by.get("Semifinals", [])
    first = [m for m in semis if m["leg"] == "First Legs"]
    second = [m for m in semis if m["leg"] == "Second Legs"]
    ties = []
    for f in first:
        s2 = next((x for x in second if {x["h"], x["a"]} == {f["h"], f["a"]}), None)
        if s2:
            ties.append((f, s2))
    semi_html = '<div class="ko-div">Two legs</div>'
    for i, (f, s2) in enumerate(ties, 1):
        agg = f"{f['hs']+s2['as_']}-{f['as_']+s2['hs']}"
        gh1, ga1 = es_scorers(f["sc"], f["hs"], f["as_"])
        gh2, ga2 = es_scorers(s2["sc"], s2["hs"], s2["as_"])
        semi_html += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                      f'<div class="ko-t">{esc(f["h"])} v {esc(f["a"])}</div>'
                      f'<div class="ko-agg">{agg} on aggregate</div></div>'
                      + cl_row(1, "first leg &#183; " + (f["date"] or ""), f["h"], f["a"], f["hs"], f["as_"], "", "", gh1, ga1)
                      + cl_row(2, "second leg &#183; " + (s2["date"] or ""), s2["h"], s2["a"], s2["hs"], s2["as_"], "", "", gh2, ga2)
                      + '</div>')

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; 26 February 2006 &#183; att. 66,866</div>
      <div class="fc-line">
        <div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">4&#8211;0</div>
        <div class="fc-t">{crest("Wigan Athletic", root="../", cls="fc-cr")}<span>Wigan Athletic</span></div>
      </div>
      <div class="fc-sub">Wayne Rooney scored twice &#183; United&#8217;s second League Cup in three seasons</div>
      <div class="fc-goals"><span>Rooney 33&#8242;, 61&#8242;, Saha 55&#8242;, Ronaldo 59&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "26 Feb &#183; att. 66,866", "Manchester United", "Wigan Athletic", 4, 0, "", "", *es_scorers("Rooney 33, 61, Saha 55, Ronaldo 59", 4, 0))}
    </div>"""

    facts = [("Winner", "Manchester United"), ("Final", "4&#8211;0 v Wigan Athletic"),
             ("Attendance", "66,866"), ("Final date", "26 February 2006"),
             ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2005-06.html">Season 2005/06</a> <span>/</span> <a href="../season-2005-06.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>League<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; August 2005 &#8212; 26 February 2006</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">26 February 2006</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Manchester United won the 2006 League Cup 4&#8211;0 against Wigan Athletic, Wayne Rooney scoring either side of a Louis Saha goal and Cristiano Ronaldo adding the fourth. Wigan, in their first top-flight season, had beaten Arsenal over two legs in the semi-final. The source for this page gives the date, the attendance and the scorers but not the venue, so none is stated here.</p>

  {parts}
  <div class="sec-head" id="semis"><div class="no">07</div><h2>Semi-finals</h2><div class="fill"></div>
    <div class="meta">2 ties &#183; two legs</div></div>
  {semi_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, with the scorers where the source gives them and the extra-time and penalty notes as printed. The first four rounds are single matches; the semi-finals were two legs and are shown as ties with the aggregate computed from them. Not carried: lineups, the card count, and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance from the RSSSF archive of the 2005/06 English season. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2005/06</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2005-06.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("League Cup 2005/06 — Anno Zero", body, root="../", active="season",
               nav_season="season-2005-06.html", nav_label="Season 2005/06",
               foot_season="Season 2005/06", foot_src=SRC_2005)
    open(os.path.join(OUT, "c", "league-cup-2005-06.html"), "w").write(doc)
    print("league cup 2006 built:", total, "matches")

def build_league_cup_2010():
    """League Cup 2009/10 - Manchester United beat Aston Villa at Wembley."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "leagcup2010.json")))
    by = {r["name"]: r["matches"] for r in d}
    titles = [("Round 1", "First round"), ("Round 2", "Second round"), ("Round 3", "Third round"),
              ("1/8 Finals", "Fourth round"), ("Quarterfinals", "Quarter-finals")]
    total = sum(len(v) for v in by.values())
    parts, no = "", 2
    for key, label in titles:
        ms = by.get(key, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            lab = (m["date"] or "") + ((" &#183; " + esc(m["note"])) if m["note"] else "")
            out += cl_row(i, lab, m["h"], m["a"], m["hs"], m["as_"], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} matches</div></div>{out}')
        no += 1

    # semi-finals as ties
    semis = by.get("Semifinals", [])
    first = [m for m in semis if m["leg"] == "First Legs"]
    second = [m for m in semis if m["leg"] == "Second Legs"]
    ties = []
    for f in first:
        s2 = next((x for x in second if {x["h"], x["a"]} == {f["h"], f["a"]}), None)
        if s2:
            ties.append((f, s2))
    semi_html = '<div class="ko-div">Two legs</div>'
    for i, (f, s2) in enumerate(ties, 1):
        agg = f"{f['hs']+s2['as_']}-{f['as_']+s2['hs']}"
        gh1, ga1 = es_scorers(f["sc"], f["hs"], f["as_"])
        gh2, ga2 = es_scorers(s2["sc"], s2["hs"], s2["as_"])
        semi_html += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                      f'<div class="ko-t">{esc(f["h"])} v {esc(f["a"])}</div>'
                      f'<div class="ko-agg">{agg} on aggregate</div></div>'
                      + cl_row(1, "first leg &#183; " + (f["date"] or ""), f["h"], f["a"], f["hs"], f["as_"], "", "", gh1, ga1)
                      + cl_row(2, "second leg &#183; " + (s2["date"] or ""), s2["h"], s2["a"], s2["hs"], s2["as_"], "", "", gh2, ga2)
                      + '</div>')

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Wembley Stadium, London &#183; 28 February 2010</div>
      <div class="fc-line">
        <div class="fc-t"><span>Aston Villa</span>{crest("Aston Villa", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;2</div>
        <div class="fc-t">{crest("Manchester United", root="../", cls="fc-cr")}<span>Manchester United</span></div>
      </div>
      <div class="fc-sub">Milner from the spot, then Owen and Rooney</div>
      <div class="fc-goals"><span>Milner 5&#8242; pen</span><span>Owen 12&#8242;, Rooney 74&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Wembley Stadium, London &#183; 28 Feb", "Aston Villa", "Manchester United", 1, 2, "", "", *es_scorers("Milner 5pen; Owen 12, Rooney 74", 1, 2))}
    </div>"""

    facts = [("Winner", "Manchester United"), ("Final", "2&#8211;1 v Aston Villa"),
             ("Venue", "Wembley Stadium, London"), ("Final date", "28 February 2010"),
             ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>League<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; 11 August 2009 &#8212; 28 February 2010</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Wembley Stadium, London &#183; 28 February 2010</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Manchester United won the 2010 League Cup 2&#8211;1 against Aston Villa at Wembley, James Milner scoring a fifth-minute penalty and Michael Owen and Wayne Rooney replying. It was United&#8217;s third League Cup in four seasons. United had beaten Manchester City 4&#8211;3 on aggregate in a semi-final that went to the last minute of the second leg; Villa had beaten Blackburn 7&#8211;4.</p>

  {parts}
  <div class="sec-head" id="semis"><div class="no">07</div><h2>Semi-finals</h2><div class="fill"></div>
    <div class="meta">2 ties &#183; two legs</div></div>
  {semi_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, with the scorers where the source gives them and the extra-time and penalty notes as printed. The first four rounds are single matches; the semi-finals were two legs and are shown as ties with the aggregate computed from them. Not carried: lineups, the card count, and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance from the RSSSF archive of the 2009/10 English season. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2009/10</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("League Cup 2009/10 — Anno Zero", body, root="../", active="season",
               nav_season="season-2009-10.html", nav_label="Season 2009/10",
               foot_season="Season 2009/10", foot_src=SRC_2009)
    open(os.path.join(OUT, "c", "league-cup-2009-10.html"), "w").write(doc)
    print("league cup 2010 built:", total, "matches")

def build_league_cup_2009():
    """League Cup 2008/09 - Manchester United beat Tottenham on penalties at Wembley."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "leagcup2009.json")))
    by = {r["name"]: r["matches"] for r in d}
    titles = [("First Round", "First round"), ("Second Round", "Second round"), ("Third Round", "Third round"),
              ("Fourth Round", "Fourth round"), ("Quarterfinals", "Quarter-finals")]
    total = sum(len(v) for v in by.values())
    parts, no = "", 2
    for key, label in titles:
        ms = by.get(key, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            lab = (m["date"] or "") + ((" &#183; " + esc(m["note"])) if m["note"] else "")
            out += cl_row(i, lab, m["h"], m["a"], m["hs"], m["as_"], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} matches</div></div>{out}')
        no += 1

    # semi-finals as ties
    semis = by.get("Semifinals", [])
    first = [m for m in semis if m["leg"] == "First Legs"]
    second = [m for m in semis if m["leg"] == "Second Legs"]
    ties = []
    for f in first:
        s2 = next((x for x in second if {x["h"], x["a"]} == {f["h"], f["a"]}), None)
        if s2:
            ties.append((f, s2))
    semi_html = '<div class="ko-div">Two legs</div>'
    for i, (f, s2) in enumerate(ties, 1):
        agg = f"{f['hs']+s2['as_']}-{f['as_']+s2['hs']}"
        gh1, ga1 = es_scorers(f["sc"], f["hs"], f["as_"])
        gh2, ga2 = es_scorers(s2["sc"], s2["hs"], s2["as_"])
        semi_html += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                      f'<div class="ko-t">{esc(f["h"])} v {esc(f["a"])}</div>'
                      f'<div class="ko-agg">{agg} on aggregate</div></div>'
                      + cl_row(1, "first leg &#183; " + (f["date"] or ""), f["h"], f["a"], f["hs"], f["as_"], "", "", gh1, ga1)
                      + cl_row(2, "second leg &#183; " + (s2["date"] or ""), s2["h"], s2["a"], s2["hs"], s2["as_"], "", "", gh2, ga2)
                      + '</div>')

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Wembley Stadium, London &#183; 1 March 2009</div>
      <div class="fc-line">
        <div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;2</div>
        <div class="fc-t">{crest("Tottenham Hotspur", root="../", cls="fc-cr")}<span>Tottenham Hotspur</span></div>
      </div>
      <div class="fc-sub">Goalless after extra time &#183; Manchester United won 4&#8211;1 on penalties</div>
      <div class="fc-goals"><span></span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Wembley Stadium, London &#183; 1 Mar", "Manchester United", "Tottenham Hotspur", 0, 0, "", "", "", "")}
    </div>"""

    facts = [("Winner", "Manchester United"), ("Final", "0&#8211;0, 4&#8211;1 on pens v Tottenham Hotspur"),
             ("Venue", "Wembley Stadium, London"), ("Final date", "1 March 2009"),
             ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>League<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; 12 August 2008 &#8212; 1 March 2009</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Wembley Stadium, London &#183; 1 March 2009</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Manchester United won the 2009 League Cup by beating Tottenham Hotspur 4&#8211;1 on penalties after a goalless draw and extra time at Wembley. Ben Foster saved Jamie O&#8217;Hara&#8217;s kick and David Bentley missed; Ryan Giggs, Carlos Tevez, Cristiano Ronaldo and Anderson scored. The source gives the shoot-out separately and it is shown here as the final&#8217;s result rather than as a match.</p>

  {parts}
  <div class="sec-head" id="semis"><div class="no">07</div><h2>Semi-finals</h2><div class="fill"></div>
    <div class="meta">2 ties &#183; two legs</div></div>
  {semi_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, with the scorers where the source gives them and the extra-time and penalty notes as printed. The first four rounds are single matches; the semi-finals were two legs and are shown as ties with the aggregate computed from them. Not carried: lineups, the card count, and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance from the RSSSF archive of the 2008/09 English season. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2008/09</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("League Cup 2008/09 — Anno Zero", body, root="../", active="season",
               nav_season="season-2008-09.html", nav_label="Season 2008/09",
               foot_season="Season 2008/09", foot_src=SRC_2008)
    open(os.path.join(OUT, "c", "league-cup-2008-09.html"), "w").write(doc)
    print("league cup 2009 built:", total, "matches")

def build_league_cup_2008():
    """League Cup 2007/08 - Tottenham beat Chelsea after extra time at Wembley."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "leagcup2008.json")))
    by = {r["name"]: r["matches"] for r in d}
    titles = [("First Round", "First round"), ("Second Round", "Second round"), ("Third Round", "Third round"),
              ("Fourth Round", "Fourth round"), ("Quarterfinals", "Quarter-finals")]
    total = sum(len(v) for v in by.values())
    parts, no = "", 2
    for key, label in titles:
        ms = by.get(key, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            lab = (m["date"] or "") + ((" &#183; " + esc(m["note"])) if m["note"] else "")
            out += cl_row(i, lab, m["h"], m["a"], m["hs"], m["as_"], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} matches</div></div>{out}')
        no += 1

    # semi-finals as ties
    semis = by.get("Semifinals", [])
    first = [m for m in semis if m["leg"] == "First Legs"]
    second = [m for m in semis if m["leg"] == "Second Legs"]
    ties = []
    for f in first:
        s2 = next((x for x in second if {x["h"], x["a"]} == {f["h"], f["a"]}), None)
        if s2:
            ties.append((f, s2))
    semi_html = '<div class="ko-div">Two legs</div>'
    for i, (f, s2) in enumerate(ties, 1):
        agg = f"{f['hs']+s2['as_']}-{f['as_']+s2['hs']}"
        gh1, ga1 = es_scorers(f["sc"], f["hs"], f["as_"])
        gh2, ga2 = es_scorers(s2["sc"], s2["hs"], s2["as_"])
        semi_html += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                      f'<div class="ko-t">{esc(f["h"])} v {esc(f["a"])}</div>'
                      f'<div class="ko-agg">{agg} on aggregate</div></div>'
                      + cl_row(1, "first leg &#183; " + (f["date"] or ""), f["h"], f["a"], f["hs"], f["as_"], "", "", gh1, ga1)
                      + cl_row(2, "second leg &#183; " + (s2["date"] or ""), s2["h"], s2["a"], s2["hs"], s2["as_"], "", "", gh2, ga2)
                      + '</div>')

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Wembley Stadium, London &#183; 24 February 2008</div>
      <div class="fc-line">
        <div class="fc-t"><span>Chelsea</span>{crest("Chelsea", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;2</div>
        <div class="fc-t">{crest("Tottenham Hotspur", root="../", cls="fc-cr")}<span>Tottenham Hotspur</span></div>
      </div>
      <div class="fc-sub">After extra time &#183; Berbatov from the spot, Woodgate in the 94th</div>
      <div class="fc-goals"><span>Drogba 39&#8242;</span><span>Berbatov 70&#8242; pen, Woodgate 94&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Wembley Stadium, London &#183; 24 Feb", "Chelsea", "Tottenham Hotspur", 1, 2, "", "", *es_scorers("Drogba 39; Berbatov 70pen, Woodgate 94", 1, 2))}
    </div>"""

    facts = [("Winner", "Tottenham Hotspur"), ("Final", "2&#8211;1 v Chelsea, after extra time"),
             ("Venue", "Wembley Stadium, London"), ("Final date", "24 February 2008"),
             ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>League<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; 13 August 2007 &#8212; 24 February 2008</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Wembley Stadium, London &#183; 24 February 2008</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Tottenham Hotspur won the 2008 League Cup 2&#8211;1 against Chelsea after extra time at Wembley. Didier Drogba put Chelsea ahead on 39 minutes, Dimitar Berbatov equalised from the penalty spot on 70, and Jonathan Woodgate scored the winner in the 94th minute.</p>

  {parts}
  <div class="sec-head" id="semis"><div class="no">07</div><h2>Semi-finals</h2><div class="fill"></div>
    <div class="meta">2 ties &#183; two legs</div></div>
  {semi_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, with the scorers where the source gives them and the extra-time and penalty notes as printed. The first four rounds are single matches; the semi-finals were two legs and are shown as ties with the aggregate computed from them. Not carried: lineups, the card count, and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance from the RSSSF archive of the 2007/08 English season. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2007/08</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("League Cup 2007/08 — Anno Zero", body, root="../", active="season",
               nav_season="season-2007-08.html", nav_label="Season 2007/08",
               foot_season="Season 2007/08", foot_src=SRC_2007)
    open(os.path.join(OUT, "c", "league-cup-2007-08.html"), "w").write(doc)
    print("league cup 2008 built:", total, "matches")

def build_league_cup_2007():
    """League Cup 2006/07 - Chelsea beat Arsenal in Cardiff."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "leagcup2007.json")))
    by = {r["name"]: r["matches"] for r in d}
    titles = [("First Round", "First round"), ("Second Round", "Second round"), ("Third Round", "Third round"),
              ("Fourth Round", "Fourth round"), ("Quarterfinals", "Quarter-finals")]
    total = sum(len(v) for v in by.values())
    parts, no = "", 2
    for key, label in titles:
        ms = by.get(key, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            lab = (m["date"] or "") + ((" &#183; " + esc(m["note"])) if m["note"] else "")
            out += cl_row(i, lab, m["h"], m["a"], m["hs"], m["as_"], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} matches</div></div>{out}')
        no += 1

    # semi-finals as ties
    semis = by.get("Semifinals", [])
    first = [m for m in semis if m["leg"] == "First Legs"]
    second = [m for m in semis if m["leg"] == "Second Legs"]
    ties = []
    for f in first:
        s2 = next((x for x in second if {x["h"], x["a"]} == {f["h"], f["a"]}), None)
        if s2:
            ties.append((f, s2))
    semi_html = '<div class="ko-div">Two legs</div>'
    for i, (f, s2) in enumerate(ties, 1):
        agg = f"{f['hs']+s2['as_']}-{f['as_']+s2['hs']}"
        gh1, ga1 = es_scorers(f["sc"], f["hs"], f["as_"])
        gh2, ga2 = es_scorers(s2["sc"], s2["hs"], s2["as_"])
        semi_html += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                      f'<div class="ko-t">{esc(f["h"])} v {esc(f["a"])}</div>'
                      f'<div class="ko-agg">{agg} on aggregate</div></div>'
                      + cl_row(1, "first leg &#183; " + (f["date"] or ""), f["h"], f["a"], f["hs"], f["as_"], "", "", gh1, ga1)
                      + cl_row(2, "second leg &#183; " + (s2["date"] or ""), s2["h"], s2["a"], s2["hs"], s2["as_"], "", "", gh2, ga2)
                      + '</div>')

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 25 February 2007</div>
      <div class="fc-line">
        <div class="fc-t"><span>Arsenal</span>{crest("Arsenal", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;2</div>
        <div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>
      </div>
      <div class="fc-sub">Didier Drogba twice after Theo Walcott had given Arsenal the lead</div>
      <div class="fc-goals"><span>Walcott 12&#8242;</span><span>Drogba 20&#8242;, 84&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Millennium Stadium, Cardiff &#183; 25 Feb", "Arsenal", "Chelsea", 1, 2, "", "", *es_scorers("Walcott 12; Drogba 20, 84", 1, 2))}
    </div>"""

    facts = [("Winner", "Chelsea"), ("Final", "2&#8211;1 v Arsenal"),
             ("Venue", "Millennium Stadium, Cardiff"), ("Final date", "25 February 2007"),
             ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>League<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; August 2006 &#8212; 25 February 2007</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">25 February 2007</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Chelsea won the 2007 League Cup 2&#8211;1 against Arsenal in Cardiff, Theo Walcott scoring early for Arsenal and Didier Drogba equalising and then winning it six minutes from time. Arsenal finished with ten men after Kolo Toure was sent off late on.</p>

  {parts}
  <div class="sec-head" id="semis"><div class="no">07</div><h2>Semi-finals</h2><div class="fill"></div>
    <div class="meta">2 ties &#183; two legs</div></div>
  {semi_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, with the scorers where the source gives them and the extra-time and penalty notes as printed. The first four rounds are single matches; the semi-finals were two legs and are shown as ties with the aggregate computed from them. Not carried: lineups, the card count, and video &#8212; no verified footage has been checked for this competition yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final's attendance from the RSSSF archive of the 2006/07 English season. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2006/07</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("League Cup 2006/07 — Anno Zero", body, root="../", active="season",
               nav_season="season-2006-07.html", nav_label="Season 2006/07",
               foot_season="Season 2006/07", foot_src=SRC_2006)
    open(os.path.join(OUT, "c", "league-cup-2006-07.html"), "w").write(doc)
    print("league cup 2007 built:", total, "matches")
def build_copa_2002():
    """Copa del Rey 2001/02 - Deportivo at the Bernabeu."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2002.json")))
    titles = {"Preliminary Round": "Preliminary round", "First Round": "First round",
              "Second Round": "Second round", "1/8 Finals": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals"}

    def nm(x):
        return esc(x["h"]) + (f" ({x['hd']})" if x["hd"] else "")

    def nm2(x):
        return esc(x["a"]) + (f" ({x['ad']})" if x["ad"] else "")

    def legs(m):
        a, b = m["l1"], m["l2"]
        def sc(v):
            mm = re.fullmatch(r"(\d+)-(\d+)", v)
            return (int(mm.group(1)), int(mm.group(2))) if mm else None
        x1 = sc(a); x2 = sc(b) if b else None
        if x1 and x2:
            agg = f"{x1[0]+x2[0]}-{x1[1]+x2[1]}"
        elif x1:
            agg = a
        else:
            agg = a
        return x1, x2, agg

    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles: continue
        ms = r["matches"]
        if not ms: continue
        total += len(ms)
        out = ""
        for i, m in enumerate(ms, 1):
            x1, x2, agg = legs(m)
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            if x2:
                gh1, ga1 = es_scorers("", x1[0], x1[1])
                gh2, ga2 = es_scorers("", x2[1], x2[0])
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{nm(m)} v {nm2(m)}</div><div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg" + (" &#183; " + m["date"] if m["date"] else ""), m["h"], m["a"], x1[0], x1[1], "", "", gh1, ga1)
                        + cl_row(2, "second leg", m["a"], m["h"], x2[1], x2[0], "", "", gh2, ga2) + '</div>')
            elif x1:
                gh, ga = es_scorers("", x1[0], x1[1])
                out += cl_row(i, (m["date"] or "") + note, nm(m), nm2(m), x1[0], x1[1], "", "", gh, ga)
            else:
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{nm(m)} v {nm2(m)}</div><div class="ko-agg">{esc(m["l1"])}{note}</div></div></div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} ties</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Santiago Bernabeu, Madrid &#183; 6 March 2002</div>
      <div class="fc-line">
        <div class="fc-t"><span>Deportivo La Coruna</span>{crest("Deportivo", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Real Madrid", root="../", cls="fc-cr")}<span>Real Madrid</span></div>
      </div>
      <div class="fc-sub">Deportivo won the cup in Real Madrid's own stadium, on the club's centenary</div>
      <div class="fc-goals"><span>Sergio 6&#8242;, Diego Tristan 37&#8242;</span><span>Raul 58&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Santiago Bernabeu, Madrid &#183; 6 March 2002", "Deportivo La Coruna", "Real Madrid", 2, 1, "", "", *es_scorers("Sergio 6, Diego Tristan 37", 2, 1))}
    </div>"""

    lineups = """<div class="note" style="margin-top:26px"><div class="k">The two teams</div>
      <p><b>Deportivo</b> &#183; Molina; Scaloni, Cesar, Naybet, Romero; Mauro Silva, Sergio, Victor (Djalminha 88), Valeron (Duscher 62); Fran (Capdevila 84), Diego Tristan.<br>
      <b>Real Madrid</b> &#183; Cesar; Michel Salgado, Fernando Hierro, Pavon (Solari 46), Roberto Carlos; Makelele, Ivan Helguera, Figo (McManaman 83), Zidane; Raul, Morientes (Guti 67).<br>
      Referee: Mejuto Gonzalez.</p></div>"""

    facts = [("Winner", "Deportivo La Coruna"), ("Final", "2&#8211;1 v Real Madrid"),
             ("Final venue", "Santiago Bernabeu, Madrid"), ("Final date", "6 March 2002"),
             ("Clubs", "81 in the draw")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2001-02.html">Season 2001/02</a> <span>/</span> <a href="../season-2001-02.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">81 clubs &#183; preliminary round to the final &#183; September 2001 — 6 March 2002</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Santiago Bernabeu, Madrid &#183; 6 March 2002</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Real Madrid's centenary fell on 6 March 2002, and the Spanish federation gave them the Copa del Rey final at the Bernabeu to mark it. Deportivo spoiled it: Sergio scored after six minutes, Diego Tristan made it two after thirty-seven, and though Raul pulled one back just before the hour the cup went to Galicia. It was the second Copa del Rey Deportivo had won, and the second in seven years against the same opponent in the same stadium.</p>
  {lineups}

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final: both legs where there were two, the aggregate computed from them, and the single matches of the first and second rounds with their extra time and penalty notes as the source gives them. The last-sixteen tie between Hospitalet and Deportivo was never played: Deportivo protested the first leg being scheduled on Hospitalet's artificial pitch, and when ordered to play at the Mini Estadi, Hospitalet forfeited. The page shows it as a walkover rather than inventing a score. Not carried: attendances, lineups except the final's, and video. The Copa RFEF, a separate federation cup in the same document, is not part of this page.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and penalty note from the RSSSF archive of the Spanish cups 2001/02, prepared by Alberto Lopez Moral, Jose Luis Molinera Mesa and Carles Lozano Ferrer. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2001/02</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2001-02.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2001/02 — Anno Zero", body, root="../", active="season",
               nav_season="season-2001-02.html", nav_label="Season 2001/02",
               foot_season=FOOT_2001, foot_src=SRC_2001)
    open(os.path.join(OUT, "c", "copa-del-rey-2001-02.html"), "w").write(doc)
    print("copa 2002 built:", total, "ties")


def build_copa_2003():
    """Copa del Rey 2002/03 - Mallorca beat Recreativo in Elche."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2003.json")))
    titles = {"Preliminary Round": "Preliminary round", "First Round": "First round",
              "Second Round": "Second round", "1/8 Finals": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals"}

    def nm(x):
        return esc(x["h"]) + (f" ({x['hd']})" if x["hd"] else "")

    def nm2(x):
        return esc(x["a"]) + (f" ({x['ad']})" if x["ad"] else "")

    def legs(m):
        a, b = m["l1"], m["l2"]
        def sc(v):
            mm = re.fullmatch(r"(\d+)-(\d+)", v)
            return (int(mm.group(1)), int(mm.group(2))) if mm else None
        x1 = sc(a); x2 = sc(b) if b else None
        if x1 and x2:
            agg = f"{x1[0]+x2[0]}-{x1[1]+x2[1]}"
        elif x1:
            agg = a
        else:
            agg = a
        return x1, x2, agg

    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles: continue
        ms = r["matches"]
        if not ms: continue
        total += len(ms)
        out = ""
        for i, m in enumerate(ms, 1):
            x1, x2, agg = legs(m)
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            if x2:
                gh1, ga1 = es_scorers("", x1[0], x1[1])
                gh2, ga2 = es_scorers("", x2[1], x2[0])
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{nm(m)} v {nm2(m)}</div><div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg" + (" &#183; " + m["date"] if m["date"] else ""), m["h"], m["a"], x1[0], x1[1], "", "", gh1, ga1)
                        + cl_row(2, "second leg", m["a"], m["h"], x2[1], x2[0], "", "", gh2, ga2) + '</div>')
            elif x1:
                gh, ga = es_scorers("", x1[0], x1[1])
                out += cl_row(i, (m["date"] or "") + note, nm(m), nm2(m), x1[0], x1[1], "", "", gh, ga)
            else:
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{nm(m)} v {nm2(m)}</div><div class="ko-agg">{esc(m["l1"])}{note}</div></div></div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} ties</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Martinez Valero, Elche &#183; 28 June 2003 &#183; 35,000</div>
      <div class="fc-line">
        <div class="fc-t"><span>Mallorca</span>{crest("Mallorca", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;0</div>
        <div class="fc-t">{crest("Recreativo Huelva", root="../", cls="fc-cr")}<span>Recreativo Huelva</span></div>
      </div>
      <div class="fc-sub">Mallorca's first Copa del Rey, in their third final</div>
      <div class="fc-goals"><span>Pandiani 20&#8242; pen, Etoo 73&#8242;, 84&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Martinez Valero, Elche &#183; 28 Jun &#183; att. 35,000", "Mallorca", "Recreativo Huelva", 3, 0, "", "", *es_scorers("Pandiani 20, Etoo 73, 84", 3, 0))}
    </div>"""

    lineups = """<div class="note" style="margin-top:26px"><div class="k">The two teams</div>
      <p><b>Mallorca</b> &#183; Leo Franco; Cortes, Nadal, Fernando Nino, Poli; Harold Lozano, Alvaro Novo, Riera, Ibagaza (Marcos 85); Etoo (Campano 87), Pandiani (Carlos 80).<br>
      <b>Recreativo Huelva</b> &#183; Luque; Merino (Arpon 70), Alex, Loren, Pernia; Camacho, Javi Garcia, Bermejo (Xisco 41), Viqueira; Benitez (Jaozinho 77), Raul Molina.<br>
      Referee: Iturralde Gonzalez.</p></div>"""

    facts = [("Winner", "Mallorca"), ("Final", "3&#8211;0 v Recreativo Huelva"),
             ("Final venue", "Martinez Valero, Elche"), ("Final date", "28 June 2003"),
             ("Clubs", "81 in the draw")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2002-03.html">Season 2002/03</a> <span>/</span> <a href="../season-2002-03.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">81 clubs &#183; preliminary round to the final &#183; August 2002 — 28 June 2003</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Martinez Valero, Elche &#183; 28 June 2003</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Mallorca won the 2003 Copa del Rey with three goals in the second half at Elche's Martinez Valero: Walter Pandiani from the penalty spot after twenty minutes, then two from Samuel Etoo in the last twenty. Recreativo Huelva, in the first division for the first time, had reached the final by beating Osasuna in the semi-final. The match was played on 28 June, weeks after the league had finished, because the competition had been squeezed by the clubs' European and league fixtures.</p>
  {lineups}

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final: both legs where there were two, the aggregate computed from them, and the single matches with their extra time and penalty notes as the source gives them. Not carried: lineups except the final's, and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess. The Copa RFEF, a separate federation cup printed in the same document, is not part of this page.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and penalty note from the RSSSF archive of the Spanish cups 2002/03, prepared by Alberto Lopez Moral, Jose Luis Molinera Mesa and Carles Lozano Ferrer. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2002/03</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2002-03.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2002/03 — Anno Zero", body, root="../", active="season",
               nav_season="season-2002-03.html", nav_label="Season 2002/03",
               foot_season="Season 2002/03", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "copa-del-rey-2002-03.html"), "w").write(doc)
    print("copa 2003 built:", total, "ties")


def build_copa_2004():
    """Copa del Rey 2003/04 - Zaragoza beat Real Madrid in extra time in Barcelona."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2004.json")))
    titles = {"Preliminary Round": "Preliminary round", "First Round": "First round",
              "Second Round": "Second round", "Third Round": "Third round", "1/8 Finals": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals"}

    def nm(x):
        return esc(x["h"]) + (f" ({x['hd']})" if x["hd"] else "")

    def nm2(x):
        return esc(x["a"]) + (f" ({x['ad']})" if x["ad"] else "")

    def legs(m):
        a, b = m["l1"], m["l2"]
        def sc(v):
            mm = re.fullmatch(r"(\d+)-(\d+)", v)
            return (int(mm.group(1)), int(mm.group(2))) if mm else None
        x1 = sc(a); x2 = sc(b) if b else None
        if x1 and x2:
            agg = f"{x1[0]+x2[0]}-{x1[1]+x2[1]}"
        elif x1:
            agg = a
        else:
            agg = a
        return x1, x2, agg

    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles: continue
        ms = r["matches"]
        if not ms: continue
        total += len(ms)
        out = ""
        for i, m in enumerate(ms, 1):
            x1, x2, agg = legs(m)
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            if x2:
                gh1, ga1 = es_scorers("", x1[0], x1[1])
                gh2, ga2 = es_scorers("", x2[1], x2[0])
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{nm(m)} v {nm2(m)}</div><div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg" + (" &#183; " + m["date"] if m["date"] else ""), m["h"], m["a"], x1[0], x1[1], "", "", gh1, ga1)
                        + cl_row(2, "second leg", m["a"], m["h"], x2[1], x2[0], "", "", gh2, ga2) + '</div>')
            elif x1:
                gh, ga = es_scorers("", x1[0], x1[1])
                out += cl_row(i, (m["date"] or "") + note, nm(m), nm2(m), x1[0], x1[1], "", "", gh, ga)
            else:
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{nm(m)} v {nm2(m)}</div><div class="ko-agg">{esc(m["l1"])}{note}</div></div></div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms)} ties</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Lluis Companys, Barcelona &#183; 17 March 2004</div>
      <div class="fc-line">
        <div class="fc-t"><span>Real Madrid</span>{crest("Real Madrid", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;3</div>
        <div class="fc-t">{crest("Real Zaragoza", root="../", cls="fc-cr")}<span>Real Zaragoza</span></div>
      </div>
      <div class="fc-sub">After extra time &#183; Zaragoza's sixth Copa del Rey</div>
      <div class="fc-goals"><span>Beckham 23&#8242;, Roberto Carlos 47&#8242;</span><span>Dani 28&#8242;, Villa 44&#8242; pen, Galletti 111&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Lluis Companys, Barcelona &#183; 17 Mar &#183; after extra time", "Real Madrid", "Real Zaragoza", 2, 3, "", "", *es_scorers("Beckham 23, Roberto Carlos 47", 2, 3))}
    </div>"""

    lineups = ""


    facts = [("Winner", "Real Zaragoza"), ("Final", "3&#8211;2 v Real Madrid, after extra time"),
             ("Final venue", "Lluis Companys, Barcelona"), ("Final date", "17 March 2004"),
             ("Clubs", "81 in the draw")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2003-04.html">Season 2003/04</a> <span>/</span> <a href="../season-2003-04.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">81 clubs &#183; first round to the final &#183; August 2003 — 17 March 2004</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Lluis Companys, Barcelona &#183; 17 March 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Real Zaragoza won the 2004 Copa del Rey in extra time in Barcelona, Luciano Galletti scoring the winner in the 111th minute after David Villa had put them ahead from the penalty spot and Dani had equalised twice over. Real Madrid, who had beaten Sevilla in the semi-final, led twice themselves through David Beckham and Roberto Carlos. It was Zaragoza's sixth Copa del Rey, and the last final played before the trophy went to the Vicente Calderon the following season.</p>
  {lineups}

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final: both legs where there were two, the aggregate computed from them, and the single matches with their extra time and penalty notes as the source gives them. Not carried: lineups except the final's, and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess. The Copa RFEF, a separate federation cup printed in the same document, is not part of this page.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and penalty note from the RSSSF archive of the Spanish cups 2003/04, prepared by Alberto Lopez Moral, Jose Luis Molinera Mesa and Carles Lozano Ferrer. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2003/04</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2003-04.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2003/04 — Anno Zero", body, root="../", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "copa-del-rey-2003-04.html"), "w").write(doc)
    print("copa 2004 built:", total, "ties")


def build_fa_cup_2002():
    """FA Cup 2001/02 - Arsenal's second double."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "facup2002.json")))
    order = ["1st Round", "2nd Round", "3rd Round", "4th Round", "5th Round", "Quarter-finals", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        base = nm.replace(" Replays", "").replace(" Replay", "")
        if "Replay" in nm:
            reps.setdefault(base, []).extend(r["matches"])
        else:
            by.setdefault(base, []).extend(r["matches"])
    titles = {"1st Round": "First Round", "2nd Round": "Second Round", "3rd Round": "Third Round",
              "4th Round": "Fourth Round", "5th Round": "Fifth Round", "Quarter-finals": "Quarter-finals",
              "Semi-finals": "Semi-finals"}
    total = sum(len(v) for v in by.values()) + sum(len(v) for v in reps.values())
    parts, no = "", 3
    for nm in order:
        ms = by.get(nm, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            h = m["h"] + (f" ({m['hd']})" if m["hd"] else "")
            a = m["a"] + (f" ({m['ad']})" if m["ad"] else "")
            label = m["date"] or ""
            if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
            if m["note"]: label += (" &#183; " + esc(m["note"]))
            out += cl_row(i, label, h, a, hs, as_, "", "", gh, ga)
        rp = reps.get(nm, [])
        if rp:
            out += '<div class="ko-div">Replays</div>'
            for i, m in enumerate(rp, 1):
                hs, as_ = m["score"].split("-")
                gh, ga = es_scorers(m["sc"], hs, as_)
                label = m["date"] or ""
                if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
                out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[nm]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms) + len(rp)} matches</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 4 May 2002 &#183; 73,965</div>
      <div class="fc-line">
        <div class="fc-t"><span>Arsenal</span>{crest("Arsenal", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;0</div>
        <div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>
      </div>
      <div class="fc-sub">Arsenal won the cup and, three days later, the league</div>
      <div class="fc-goals"><span>Parlour 70&#8242;, Ljungberg 80&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Millennium Stadium, Cardiff &#183; 4 May &#183; att. 73,965", "Arsenal", "Chelsea", 2, 0, "", "", *es_scorers("Parlour 70, Ljungberg 80", 2, 0))}
    </div>"""

    lineups = """<div class="note" style="margin-top:26px"><div class="k">The two teams</div>
      <p><b>Arsenal</b> &#183; Seaman; Lauren, Campbell, Adams, Cole; Wiltord (Keown 90), Parlour, Vieira, Ljungberg; Bergkamp (Edu 72), Henry (Kanu 81).<br>
      <b>Chelsea</b> &#183; Cudicini; Melchiot (Zenden 77), Gallas, Desailly, Babayaro (Terry 46); Gronkjaer, Lampard, Petit, Le Saux; Gudjohnsen, Hasselbaink (Zola 68).</p></div>"""

    facts = [("Winner", "Arsenal"), ("Final", "2&#8211;0 v Chelsea"), ("Final date", "4 May 2002"),
             ("Venue", "Wembley Stadium, London"), ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2001-02.html">Season 2001/02</a> <span>/</span> <a href="../season-2001-02.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>FA<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; November 2001 — 4 May 2002</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Millennium Stadium, Cardiff &#183; 4 May 2002</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Arsenal won the 2002 FA Cup with two goals in the last twenty minutes, Ray Parlour's from twenty-five yards and Freddie Ljungberg's finished from a narrow angle, and completed the second double of Arsene Wenger's time at the club four days later at Old Trafford. The final was played in Cardiff for the second year running while Wembley was rebuilt.</p>
  {lineups}
  {watch_section("02", "Watch the final", "Opened and checked, 24 December 2026", [
     {"fix":"Arsenal 2&#8211;0 Chelsea","ctx":"The final &#183; Millennium Stadium &#183; 4 May 2002",
      "links":[("Full match","","TZ2weAkGOx8","full"),("Highlights &#183; Arsenal's channel","","UHSOm0LCEqo","hi")]},
   ], "Both links open on the right match and the right scoreline. The full match is a DVD transfer; the highlights are from Arsenal's own channel.")}


  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, replays included, with the scorers and the attendance the source gives for each. The club names keep the division the source prints beside them: P for the Premier League, 1 to 3 for the Football League divisions, FC for the Conference, and the non-league level codes the source uses. Not carried: the qualifying rounds before the first round, lineups except the final's, and video &#8212; no verified footage of the 2002 final has been checked yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and attendance from the RSSSF archive of the 2001/02 FA Cup, prepared by Matthew Perry. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2001/02</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2001-02.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("FA Cup 2001/02 — Anno Zero", body, root="../", active="season",
               nav_season="season-2001-02.html", nav_label="Season 2001/02",
               foot_season=FOOT_2001, foot_src=SRC_2001)
    open(os.path.join(OUT, "c", "fa-cup-2001-02.html"), "w").write(doc)
    print("fa cup 2002 built:", total, "matches")


def build_fa_cup_2003():
    """FA Cup 2002/03 - Arsenal retain it, Southampton take the UEFA Cup place."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "facup2003.json")))
    order = ["1st Round", "2nd Round", "3rd Round", "4th Round", "5th Round", "Quarter-finals", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        base = nm.replace(" Replays", "").replace(" Replay", "")
        if "Replay" in nm:
            reps.setdefault(base, []).extend(r["matches"])
        else:
            by.setdefault(base, []).extend(r["matches"])
    titles = {"1st Round": "First Round", "2nd Round": "Second Round", "3rd Round": "Third Round",
              "4th Round": "Fourth Round", "5th Round": "Fifth Round", "Quarter-finals": "Quarter-finals",
              "Semi-finals": "Semi-finals"}
    total = sum(len(v) for v in by.values()) + sum(len(v) for v in reps.values())
    parts, no = "", 3
    for nm in order:
        ms = by.get(nm, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            h = m["h"] + (f" ({m['hd']})" if m["hd"] else "")
            a = m["a"] + (f" ({m['ad']})" if m["ad"] else "")
            label = m["date"] or ""
            if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
            if m["note"]: label += (" &#183; " + esc(m["note"]))
            out += cl_row(i, label, h, a, hs, as_, "", "", gh, ga)
        rp = reps.get(nm, [])
        if rp:
            out += '<div class="ko-div">Replays</div>'
            for i, m in enumerate(rp, 1):
                hs, as_ = m["score"].split("-")
                gh, ga = es_scorers(m["sc"], hs, as_)
                label = m["date"] or ""
                if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
                out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[nm]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms) + len(rp)} matches</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 17 May 2003 &#183; 73,726</div>
      <div class="fc-line">
        <div class="fc-t"><span>Arsenal</span>{crest("Arsenal", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;0</div>
        <div class="fc-t">{crest("Southampton", root="../", cls="fc-cr")}<span>Southampton</span></div>
      </div>
      <div class="fc-sub">Arsenal retained the cup; Southampton took the UEFA Cup place</div>
      <div class="fc-goals"><span>Pires 38&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Millennium Stadium, Cardiff &#183; 17 May &#183; att. 73,726", "Arsenal", "Southampton", 1, 0, "", "", *es_scorers("Pires 38", 1, 0))}
    </div>"""

    lineups = """<div class="note" style="margin-top:26px"><div class="k">The two teams</div>
      <p><b>Arsenal</b> &#183; Seaman; Keown, Luzhny, Cole, Lauren; Pires, Ljungberg, Parlour, Gilberto; Bergkamp (Wiltord 77), Henry. Manager: Arsene Wenger.<br>
      <b>Southampton</b> &#183; Niemi (Jones 66); M Svensson, Bridge, Lundekvam, Baird (Fernandes 86); A Svensson (Tessem 75), Telfer, Marsden, Oakley; Ormerod, Beattie. Manager: Gordon Strachan.</p></div>"""

    facts = [("Winner", "Arsenal"), ("Final", "1&#8211;0 v Southampton"), ("Final date", "17 May 2003"),
             ("Venue", "Millennium Stadium, Cardiff"), ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2002-03.html">Season 2002/03</a> <span>/</span> <a href="../season-2002-03.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>FA<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; November 2002 — 17 May 2003</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Millennium Stadium, Cardiff &#183; 17 May 2003</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Arsenal kept the cup with a single goal: Robert Pires, played through after 38 minutes, past Antti Niemi. Southampton had beaten Watford in the semi-final and left with nothing, though the source records that they took the UEFA Cup place because Arsenal had already qualified for the Champions League. The final was played in Cardiff for the third year running while Wembley was rebuilt.</p>
  {lineups}


  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, replays included, with the scorers and the attendance the source gives for each. The club names keep the division the source prints beside them: P for the Premier League, 1 to 3 for the Football League divisions, FC for the Conference, and the non-league level codes the source uses. Not carried: the qualifying rounds before the first round, lineups except the final's, and video &#8212; no verified footage of the 2003 final has been checked yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and attendance from the RSSSF archive of the 2002/03 FA Cup, prepared by Matthew Perry. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2002/03</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2002-03.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("FA Cup 2002/03 — Anno Zero", body, root="../", active="season",
               nav_season="season-2002-03.html", nav_label="Season 2002/03",
               foot_season="Season 2002/03", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "fa-cup-2002-03.html"), "w").write(doc)
    print("fa cup 2003 built:", total, "matches")


def build_fa_cup_2004():
    """FA Cup 2003/04 - Manchester United beat Millwall in Cardiff."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "facup2004.json")))
    order = ["1st Round", "2nd Round", "3rd Round", "4th Round", "5th Round", "Quarter-finals", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        base = nm.replace(" Replays", "").replace(" Replay", "")
        if "Replay" in nm:
            reps.setdefault(base, []).extend(r["matches"])
        else:
            by.setdefault(base, []).extend(r["matches"])
    titles = {"1st Round": "First Round", "2nd Round": "Second Round", "3rd Round": "Third Round",
              "4th Round": "Fourth Round", "5th Round": "Fifth Round", "Quarter-finals": "Quarter-finals",
              "Semi-finals": "Semi-finals"}
    total = sum(len(v) for v in by.values()) + sum(len(v) for v in reps.values())
    parts, no = "", 3
    for nm in order:
        ms = by.get(nm, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            h = m["h"] + (f" ({m['hd']})" if m["hd"] else "")
            a = m["a"] + (f" ({m['ad']})" if m["ad"] else "")
            label = m["date"] or ""
            if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
            if m["note"]: label += (" &#183; " + esc(m["note"]))
            out += cl_row(i, label, h, a, hs, as_, "", "", gh, ga)
        rp = reps.get(nm, [])
        if rp:
            out += '<div class="ko-div">Replays</div>'
            for i, m in enumerate(rp, 1):
                hs, as_ = m["score"].split("-")
                gh, ga = es_scorers(m["sc"], hs, as_)
                label = m["date"] or ""
                if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
                out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[nm]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms) + len(rp)} matches</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 22 May 2004 &#183; 71,350</div>
      <div class="fc-line">
        <div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;0</div>
        <div class="fc-t">{crest("Millwall", root="../", cls="fc-cr")}<span>Millwall</span></div>
      </div>
      <div class="fc-sub">United's eleventh FA Cup &#183; Millwall the first side from outside the Premier League to reach a final since 1992</div>
      <div class="fc-goals"><span>Ronaldo 44&#8242;, Van Nistelrooy 65&#8242; pen, 81&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Millennium Stadium, Cardiff &#183; 22 May &#183; att. 71,350", "Manchester United", "Millwall", 3, 0, "", "", *es_scorers("Ronaldo 44, Van Nistelrooy 65pen, 81", 3, 0))}
    </div>"""

    lineups = ""


    facts = [("Winner", "Manchester United"), ("Final", "3&#8211;0 v Millwall"), ("Final date", "22 May 2004"),
             ("Venue", "Millennium Stadium, Cardiff"), ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2003-04.html">Season 2003/04</a> <span>/</span> <a href="../season-2003-04.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>FA<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; November 2003 — 22 May 2004</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Wembley Stadium, London &#183; 19 May 2007</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Manchester United won the 2004 FA Cup with two goals from Ruud van Nistelrooy and one from Cristiano Ronaldo against Millwall, the First Division side who had beaten Sunderland in the semi-final at Old Trafford. It was United's eleventh FA Cup, and the last final played in Cardiff before Wembley reopened.</p>
  {lineups}


  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, replays included, with the scorers and the attendance the source gives for each. The club names keep the division the source prints beside them: P for the Premier League, 1 to 3 for the Football League divisions, FC for the Conference, and the non-league level codes the source uses. Not carried: the qualifying rounds before the first round, lineups except the final's, and video &#8212; no verified footage of the 2004 final has been checked yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and attendance from the RSSSF archive of the 2003/04 FA Cup, prepared by Matthew Perry. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2003/04</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2003-04.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("FA Cup 2003/04 — Anno Zero", body, root="../", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "fa-cup-2003-04.html"), "w").write(doc)
    print("fa cup 2004 built:", total, "matches")


def build_fa_cup_2005():
    """FA Cup 2004/05 - Arsenal beat Manchester United on penalties in Cardiff."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "facup2005.json")))
    order = ["1st Round", "2nd Round", "3rd Round", "4th Round", "5th Round", "Quarter-finals", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        base = nm.replace(" Replays", "").replace(" Replay", "")
        if "Replay" in nm:
            reps.setdefault(base, []).extend(r["matches"])
        else:
            by.setdefault(base, []).extend(r["matches"])
    titles = {"1st Round": "First Round", "2nd Round": "Second Round", "3rd Round": "Third Round",
              "4th Round": "Fourth Round", "5th Round": "Fifth Round", "Quarter-finals": "Quarter-finals",
              "Semi-finals": "Semi-finals"}
    total = sum(len(v) for v in by.values()) + sum(len(v) for v in reps.values())
    parts, no = "", 3
    for nm in order:
        ms = by.get(nm, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            h = m["h"] + (f" ({m['hd']})" if m["hd"] else "")
            a = m["a"] + (f" ({m['ad']})" if m["ad"] else "")
            label = m["date"] or ""
            if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
            if m["note"]: label += (" &#183; " + esc(m["note"]))
            out += cl_row(i, label, h, a, hs, as_, "", "", gh, ga)
        rp = reps.get(nm, [])
        if rp:
            out += '<div class="ko-div">Replays</div>'
            for i, m in enumerate(rp, 1):
                hs, as_ = m["score"].split("-")
                gh, ga = es_scorers(m["sc"], hs, as_)
                label = m["date"] or ""
                if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
                out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[nm]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms) + len(rp)} matches</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 21 May 2005 &#183; 71,876</div>
      <div class="fc-line">
        <div class="fc-t"><span>Arsenal</span>{crest("Arsenal", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;0</div>
        <div class="fc-t">{crest("Manchester United", root="../", cls="fc-cr")}<span>Manchester United</span></div>
      </div>
      <div class="fc-sub">Goalless after extra time &#183; Arsenal won 5&#8211;4 on penalties &#183; their tenth FA Cup</div>
      <div class="fc-goals"><span>No goals in 120 minutes; Patrick Vieira scored the winning penalty</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Millennium Stadium, Cardiff &#183; 21 May &#183; att. 71,876", "Arsenal", "Manchester United", 0, 0, "", "", "", "")}
    </div>"""

    lineups = ""


    facts = [("Winner", "Arsenal"), ("Final", "0&#8211;0, 5&#8211;4 on pens v Manchester United"), ("Final date", "21 May 2005"),
             ("Venue", "Millennium Stadium, Cardiff"), ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>FA<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; 10 November 2006 &#8212; 19 May 2007</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Millennium Stadium, Cardiff &#183; 22 May 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Arsenal won the 2005 FA Cup on penalties after a goalless 120 minutes against Manchester United in Cardiff, Patrick Vieira converting the decisive kick in the shoot-out. It was Arsenal&#8217;s tenth FA Cup and the last final played at the Millennium Stadium before the new Wembley opened. United, who had beaten Newcastle 4&#8211;1 in the semi-final, finished with ten men after Jose Antonio Reyes was sent off in extra time.</p>
  {lineups}


  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, replays included, with the scorers and the attendance the source gives for each. The club names keep the division the source prints beside them: P for the Premier League, 1 to 3 for the Football League divisions, FC for the Conference, and the non-league level codes the source uses. Not carried: the qualifying rounds before the first round, lineups except the final's, and video &#8212; no verified footage of the 2005 final has been checked yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and attendance from the RSSSF archive of the 2004/05 FA Cup, prepared by Matthew Perry. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("FA Cup 2004/05 — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "c", "fa-cup-2004-05.html"), "w").write(doc)
    print("fa cup 2005 built:", total, "matches")


def build_fa_cup_2006():
    """FA Cup 2005/06 - Liverpool beat West Ham on penalties in Cardiff."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "facup2006.json")))
    order = ["1st Round", "2nd Round", "3rd Round", "4th Round", "5th Round", "Quarter-finals", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        base = nm.replace(" Replays", "").replace(" Replay", "")
        if "Replay" in nm:
            reps.setdefault(base, []).extend(r["matches"])
        else:
            by.setdefault(base, []).extend(r["matches"])
    titles = {"1st Round": "First Round", "2nd Round": "Second Round", "3rd Round": "Third Round",
              "4th Round": "Fourth Round", "5th Round": "Fifth Round", "Quarter-finals": "Quarter-finals",
              "Semi-finals": "Semi-finals"}
    total = sum(len(v) for v in by.values()) + sum(len(v) for v in reps.values())
    parts, no = "", 3
    for nm in order:
        ms = by.get(nm, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            h = m["h"] + (f" ({m['hd']})" if m["hd"] else "")
            a = m["a"] + (f" ({m['ad']})" if m["ad"] else "")
            label = m["date"] or ""
            if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
            if m["note"]: label += (" &#183; " + esc(m["note"]))
            out += cl_row(i, label, h, a, hs, as_, "", "", gh, ga)
        rp = reps.get(nm, [])
        if rp:
            out += '<div class="ko-div">Replays</div>'
            for i, m in enumerate(rp, 1):
                hs, as_ = m["score"].split("-")
                gh, ga = es_scorers(m["sc"], hs, as_)
                label = m["date"] or ""
                if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
                out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[nm]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms) + len(rp)} matches</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 13 May 2006</div>
      <div class="fc-line">
        <div class="fc-t"><span>Liverpool</span>{crest("Liverpool", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;3</div>
        <div class="fc-t">{crest("West Ham United", root="../", cls="fc-cr")}<span>West Ham United</span></div>
      </div>
      <div class="fc-sub">3&#8211;3 after extra time &#183; Liverpool won 3&#8211;1 on penalties</div>
      <div class="fc-goals"><span>The source prints no scorer list for this final</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Millennium Stadium, Cardiff &#183; 13 May", "Liverpool", "West Ham United", 3, 3, "", "", "", "")}
    </div>"""

    lineups = ""


    facts = [("Winner", "Liverpool"), ("Final", "3&#8211;3, 3&#8211;1 on pens v West Ham United"), ("Final date", "13 May 2006"),
             ("Venue", "Millennium Stadium, Cardiff"), ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2005-06.html">Season 2005/06</a> <span>/</span> <a href="../season-2005-06.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>FA<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; November 2004 &#8212; 21 May 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Millennium Stadium, Cardiff &#183; 22 May 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Liverpool won the 2006 FA Cup in Cardiff on penalties after a 3&#8211;3 draw with West Ham United that went to extra time, taking the shoot-out 3&#8211;1. It was the last final played at the Millennium Stadium. The source for this page prints the score, the extra time and the shoot-out but no scorer list, so none is shown here rather than a guessed one.</p>
  {lineups}


  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, replays included, with the scorers and the attendance the source gives for each. The club names keep the division the source prints beside them: P for the Premier League, 1 to 3 for the Football League divisions, FC for the Conference, and the non-league level codes the source uses. The source lists 19 ties in the second round rather than 20, and prints no scorer list for the final; both are shown as the source gives them rather than filled in. Not carried: the qualifying rounds before the first round, lineups except the final's, and video &#8212; no verified footage of the 2006 final has been checked yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and attendance from the RSSSF archive of the 2005/06 FA Cup, prepared by Matthew Perry. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2005/06</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2005-06.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("FA Cup 2005/06 — Anno Zero", body, root="../", active="season",
               nav_season="season-2005-06.html", nav_label="Season 2005/06",
               foot_season="Season 2005/06", foot_src=SRC_2005)
    open(os.path.join(OUT, "c", "fa-cup-2005-06.html"), "w").write(doc)
    print("fa cup 2006 built:", total, "matches")

def build_fa_cup_2010():
    """FA Cup 2009/10 - Chelsea beat Portsmouth at Wembley."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "facup2010w.json")))
    order = ["First round", "Second round", "Third round", "Fourth round", "Fifth round",
             "Sixth round", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        for m in r["matches"]:
            if m.get("note") == "replay":
                reps.setdefault(nm, []).append(m)
            else:
                by.setdefault(nm, []).append(m)
    titles = {"First round": "First round", "Second round": "Second round", "Third round": "Third round",
              "Fourth round": "Fourth round", "Fifth round": "Fifth round", "Sixth round": "Sixth round",
              "Semi-finals": "Semi-finals"}
    total = sum(len(v) for v in by.values()) + sum(len(v) for v in reps.values())
    parts, no = "", 3
    for nm in order:
        ms = by.get(nm, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            h = m["h"] + (f" ({m['hd']})" if m["hd"] else "")
            a = m["a"] + (f" ({m['ad']})" if m["ad"] else "")
            label = m["date"] or ""
            if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
            if m["note"]: label += (" &#183; " + esc(m["note"]))
            out += cl_row(i, label, h, a, hs, as_, "", "", gh, ga)
        rp = reps.get(nm, [])
        if rp:
            out += '<div class="ko-div">Replays</div>'
            for i, m in enumerate(rp, 1):
                hs, as_ = m["score"].split("-")
                gh, ga = es_scorers(m["sc"], hs, as_)
                label = m["date"] or ""
                if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
                out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[nm]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms) + len(rp)} matches</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Wembley Stadium, London &#183; 15 May 2010</div>
      <div class="fc-line">
        <div class="fc-t"><span>Chelsea</span>{crest("Chelsea", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;0</div>
        <div class="fc-t">{crest("Portsmouth", root="../", cls="fc-cr")}<span>Portsmouth</span></div>
      </div>
      <div class="fc-sub">1&#8211;0 at Wembley &#183; Portsmouth, the last relegated club to reach the final</div>
      <div class="fc-goals"><span></span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Wembley Stadium, London &#183; 15 May", "Chelsea", "Portsmouth", 1, 0, "", "", "", "")}
    </div>"""

    lineups = ""


    facts = [("Winner", "Chelsea"), ("Final", "1&#8211;0 v Portsmouth"), ("Final date", "15 May 2010"),
             ("Venue", "Wembley Stadium, London"), ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>FA<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; 7 November 2009 &#8212; 15 May 2010</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Wembley Stadium, London &#183; 15 May 2010</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Chelsea won the 2010 FA Cup 1&#8211;0 against Portsmouth at Wembley on 15 May 2010, completing the league and cup double. Chelsea had beaten Aston Villa 3&#8211;0 in the semi-final; Portsmouth, relegated from the Premier League that season, had beaten Tottenham 2&#8211;0 after extra time in the other.</p>
  {lineups}


  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, replays included, with the attendance where the source gives one. Neither source prints goalscorers for this season, so the rows carry scores only. The club names keep the division the source prints beside them: P for the Premier League, 1 to 3 for the Football League divisions, FC for the Conference, and the non-league level codes the source uses. Rounds one to three come from the Wikipedia article for this season, which gives every tie with its attendance but no per-match dates or scorers; from the fourth round on the same article agrees with the RSSSF file for this season on all 39 matches, scores included, and the page uses the RSSSF dates where they exist. The sixth round is the quarter-final round. Not carried: the qualifying rounds before the first round, lineups except the final's, and video &#8212; no verified footage of the 2010 final has been checked yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and attendance from the Wikipedia’s 2009–10 FA Cup article, cross-checked against the RSSSF archive of the 2009/10 English season for every tie from the fourth round on. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2009/10</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("FA Cup 2009/10 — Anno Zero", body, root="../", active="season",
               nav_season="season-2009-10.html", nav_label="Season 2009/10",
               foot_season="Season 2009/10", foot_src=SRC_2009)
    open(os.path.join(OUT, "c", "fa-cup-2009-10.html"), "w").write(doc)
    print("fa cup 2010 built:", total, "matches")

def build_fa_cup_2009():
    """FA Cup 2008/09 - Chelsea beat Everton at Wembley."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "facup2009.json")))
    order = ["1st Round", "2nd Round", "3rd Round", "4th Round", "5th Round", "Quarter-finals", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        base = nm.replace(" Replays", "").replace(" Replay", "")
        if "Replay" in nm:
            reps.setdefault(base, []).extend(r["matches"])
        else:
            by.setdefault(base, []).extend(r["matches"])
    titles = {"1st Round": "First Round", "2nd Round": "Second Round", "3rd Round": "Third Round",
              "4th Round": "Fourth Round", "5th Round": "Fifth Round", "Quarter-finals": "Quarter-finals",
              "Semi-finals": "Semi-finals"}
    total = sum(len(v) for v in by.values()) + sum(len(v) for v in reps.values())
    parts, no = "", 3
    for nm in order:
        ms = by.get(nm, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            h = m["h"] + (f" ({m['hd']})" if m["hd"] else "")
            a = m["a"] + (f" ({m['ad']})" if m["ad"] else "")
            label = m["date"] or ""
            if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
            if m["note"]: label += (" &#183; " + esc(m["note"]))
            out += cl_row(i, label, h, a, hs, as_, "", "", gh, ga)
        rp = reps.get(nm, [])
        if rp:
            out += '<div class="ko-div">Replays</div>'
            for i, m in enumerate(rp, 1):
                hs, as_ = m["score"].split("-")
                gh, ga = es_scorers(m["sc"], hs, as_)
                label = m["date"] or ""
                if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
                out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[nm]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms) + len(rp)} matches</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Wembley Stadium, London &#183; 30 May 2009</div>
      <div class="fc-line">
        <div class="fc-t"><span>Everton</span>{crest("Everton", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;2</div>
        <div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>
      </div>
      <div class="fc-sub">Saha after 25 seconds, then Drogba and Lampard</div>
      <div class="fc-goals"><span>Saha 1&#8242;</span><span>Drogba 21&#8242;, Lampard 72&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Wembley Stadium, London &#183; 30 May", "Everton", "Chelsea", 1, 2, "", "", *es_scorers("Saha 1; Drogba 21, Lampard 72", 1, 2))}
    </div>"""

    lineups = ""


    facts = [("Winner", "Chelsea"), ("Final", "2&#8211;1 v Everton"), ("Final date", "30 May 2009"),
             ("Venue", "Wembley Stadium, London"), ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>FA<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; 8 November 2008 &#8212; 30 May 2009</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Wembley Stadium, London &#183; 30 May 2009</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Chelsea won the 2009 FA Cup 2&#8211;1 against Everton at Wembley. Louis Saha scored inside the first minute and Didier Drogba equalised on 21 minutes before Frank Lampard won it on 72. Chelsea had beaten Arsenal 2&#8211;1 in the semi-final; Everton had knocked out Manchester United on penalties after a goalless draw.</p>
  {lineups}


  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, replays included, with the scorers the source gives for each; it prints no attendances for this season, so the rows carry none. The club names keep the division the source prints beside them: P for the Premier League, 1 to 3 for the Football League divisions, FC for the Conference, and the non-league level codes the source uses. The source calls the fifth round the 1/8 finals; it is labelled Fifth Round here, as in the rest of this archive, and its ties are unchanged. It prints the second-round tie between Droylsden and Chesterfield as abandoned at 0-2 without a result, so that tie is not shown as a match here. Not carried: the qualifying rounds before the first round, lineups except the final's, and video &#8212; no verified footage of the 2009 final has been checked yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and attendance from the RSSSF archive of the 2008/09 FA Cup. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2008/09</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("FA Cup 2008/09 — Anno Zero", body, root="../", active="season",
               nav_season="season-2008-09.html", nav_label="Season 2008/09",
               foot_season="Season 2008/09", foot_src=SRC_2008)
    open(os.path.join(OUT, "c", "fa-cup-2008-09.html"), "w").write(doc)
    print("fa cup 2009 built:", total, "matches")

def build_fa_cup_2008():
    """FA Cup 2007/08 - Portsmouth beat Cardiff City at Wembley."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "facup2008.json")))
    order = ["1st Round", "2nd Round", "3rd Round", "4th Round", "5th Round", "Quarter-finals", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        base = nm.replace(" Replays", "").replace(" Replay", "")
        if "Replay" in nm:
            reps.setdefault(base, []).extend(r["matches"])
        else:
            by.setdefault(base, []).extend(r["matches"])
    titles = {"1st Round": "First Round", "2nd Round": "Second Round", "3rd Round": "Third Round",
              "4th Round": "Fourth Round", "5th Round": "Fifth Round", "Quarter-finals": "Quarter-finals",
              "Semi-finals": "Semi-finals"}
    total = sum(len(v) for v in by.values()) + sum(len(v) for v in reps.values())
    parts, no = "", 3
    for nm in order:
        ms = by.get(nm, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            h = m["h"] + (f" ({m['hd']})" if m["hd"] else "")
            a = m["a"] + (f" ({m['ad']})" if m["ad"] else "")
            label = m["date"] or ""
            if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
            if m["note"]: label += (" &#183; " + esc(m["note"]))
            out += cl_row(i, label, h, a, hs, as_, "", "", gh, ga)
        rp = reps.get(nm, [])
        if rp:
            out += '<div class="ko-div">Replays</div>'
            for i, m in enumerate(rp, 1):
                hs, as_ = m["score"].split("-")
                gh, ga = es_scorers(m["sc"], hs, as_)
                label = m["date"] or ""
                if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
                out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[nm]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms) + len(rp)} matches</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Wembley Stadium, London &#183; 17 May 2008</div>
      <div class="fc-line">
        <div class="fc-t"><span>Portsmouth</span>{crest("Portsmouth", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;0</div>
        <div class="fc-t">{crest("Cardiff City", root="../", cls="fc-cr")}<span>Cardiff City</span></div>
      </div>
      <div class="fc-sub">Kanu on 37 minutes &#183; 1&#8211;0 at Wembley</div>
      <div class="fc-goals"><span>Nwankwo Kanu 37&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Wembley Stadium, London &#183; 17 May", "Portsmouth", "Cardiff City", 1, 0, "", "", *es_scorers("Kanu 37", 1, 0))}
    </div>"""

    lineups = ""


    facts = [("Winner", "Portsmouth"), ("Final", "1&#8211;0 v Cardiff City"), ("Final date", "17 May 2008"),
             ("Venue", "Wembley Stadium, London"), ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>FA<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; 9 November 2007 &#8212; 17 May 2008</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Wembley Stadium, London &#183; 17 May 2008</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Portsmouth won the 2008 FA Cup 1&#8211;0 against Cardiff City at Wembley, Nwankwo Kanu scoring on 37 minutes. Portsmouth had knocked Manchester United out at Old Trafford in the quarter-finals; Cardiff, from the Championship, had won at Middlesbrough in the last eight.</p>
  {lineups}


  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, replays included, with the scorers the source gives for each; it prints no attendances for this season, so the rows carry none. The club names keep the division the source prints beside them: P for the Premier League, 1 to 3 for the Football League divisions, FC for the Conference, and the non-league level codes the source uses. The source calls the fifth round the 1/8 finals; it is labelled Fifth Round here, as in the rest of this archive, and its ties are unchanged. It gives the scorer list for every match including the final. Not carried: the qualifying rounds before the first round, lineups except the final's, and video &#8212; no verified footage of the 2008 final has been checked yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and attendance from the RSSSF archive of the 2007/08 FA Cup, prepared by Ian King. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2007/08</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("FA Cup 2007/08 — Anno Zero", body, root="../", active="season",
               nav_season="season-2007-08.html", nav_label="Season 2007/08",
               foot_season="Season 2007/08", foot_src=SRC_2007)
    open(os.path.join(OUT, "c", "fa-cup-2007-08.html"), "w").write(doc)
    print("fa cup 2008 built:", total, "matches")

def build_fa_cup_2007():
    """FA Cup 2006/07 - Chelsea beat Manchester United at Wembley."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "facup2007.json")))
    order = ["1st Round", "2nd Round", "3rd Round", "4th Round", "5th Round", "Quarter-finals", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        base = nm.replace(" Replays", "").replace(" Replay", "")
        if "Replay" in nm:
            reps.setdefault(base, []).extend(r["matches"])
        else:
            by.setdefault(base, []).extend(r["matches"])
    titles = {"1st Round": "First Round", "2nd Round": "Second Round", "3rd Round": "Third Round",
              "4th Round": "Fourth Round", "5th Round": "Fifth Round", "Quarter-finals": "Quarter-finals",
              "Semi-finals": "Semi-finals"}
    total = sum(len(v) for v in by.values()) + sum(len(v) for v in reps.values())
    parts, no = "", 3
    for nm in order:
        ms = by.get(nm, [])
        if not ms: continue
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            h = m["h"] + (f" ({m['hd']})" if m["hd"] else "")
            a = m["a"] + (f" ({m['ad']})" if m["ad"] else "")
            label = m["date"] or ""
            if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
            if m["note"]: label += (" &#183; " + esc(m["note"]))
            out += cl_row(i, label, h, a, hs, as_, "", "", gh, ga)
        rp = reps.get(nm, [])
        if rp:
            out += '<div class="ko-div">Replays</div>'
            for i, m in enumerate(rp, 1):
                hs, as_ = m["score"].split("-")
                gh, ga = es_scorers(m["sc"], hs, as_)
                label = m["date"] or ""
                if m["att"]: label += (" &#183; att. " + m["att"] if label else "att. " + m["att"])
                out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[nm]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ms) + len(rp)} matches</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Wembley &#183; 19 May 2007</div>
      <div class="fc-line">
        <div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;1</div>
        <div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>
      </div>
      <div class="fc-sub">After extra time &#183; the first final at the rebuilt Wembley</div>
      <div class="fc-goals"><span></span><span>Didier Drogba 116&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Wembley &#183; 19 May", "Manchester United", "Chelsea", 0, 1, "", "", "", "")}
    </div>"""

    lineups = ""


    facts = [("Winner", "Chelsea"), ("Final", "1&#8211;0 v Manchester United, after extra time"), ("Final date", "19 May 2007"),
             ("Venue", "Millennium Stadium, Cardiff"), ("Matches", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>FA<br>Cup</h1>
  <div class="comp-sub">{total} matches &#183; first round to the final &#183; November 2004 &#8212; 21 May 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Millennium Stadium, Cardiff &#183; 22 May 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Chelsea won the 2007 FA Cup 1&#8211;0 against Manchester United at Wembley, Didier Drogba scoring in the 116th minute of extra time. It was the first final at the rebuilt Wembley and Chelsea&#8217;s fourth FA Cup.</p>
  {lineups}


  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the competition from the first round to the final, replays included, with the scorers and the attendance the source gives for each. The club names keep the division the source prints beside them: P for the Premier League, 1 to 3 for the Football League divisions, FC for the Conference, and the non-league level codes the source uses. The source lists 19 ties in the second round rather than 20, and prints no scorer list for the final; both are shown as the source gives them rather than filled in. Not carried: the qualifying rounds before the first round, lineups except the final's, and video &#8212; no verified footage of the 2007 final has been checked yet, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and attendance from the RSSSF archive of the 2006/07 FA Cup, prepared by Matthew Perry. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2006/07</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("FA Cup 2006/07 — Anno Zero", body, root="../", active="season",
               nav_season="season-2006-07.html", nav_label="Season 2006/07",
               foot_season="Season 2006/07", foot_src=SRC_2006)
    open(os.path.join(OUT, "c", "fa-cup-2006-07.html"), "w").write(doc)
    print("fa cup 2007 built:", total, "matches")
def build_cl_2002():
    """UEFA Champions League 2001/02 - Real Madrid's ninth."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2002.json")))
    g1, g2, qf, sf, final = d["g1"], d["g2"], d["qf"], d["sf"], d["final"]

    def grp(g):
        rows, last_d = "", None
        for i, m in enumerate(g["matches"], 1):
            if m["d"] != last_d:
                rows += f'<div class="md-div"><span>{m["d"]}</span></div>'
                last_d = m["d"]
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as_"], m["hht"], m["aht"], gh, ga)
        trows, h2h = "", []
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            note = (t.get("note") or "").strip()
            tag = ""
            if note and note[0].isdigit():
                h2h.append(f'{esc(t["team"])} {esc(note)}')
                tag = '<span class="pm-ven">level on points</span>'
            elif note:
                tag = f'<span class="pm-ven">{esc(note)}</span>'
            trows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cnm">{crest(t["team"], root="../")}'
                      f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                      f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td>'
                      f'<td class="l">{tag}</td></tr>')
        tbl = ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
               '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th><th class="l"></th></tr></thead><tbody>'
               + trows + '</tbody></table>')
        if h2h:
            tbl += ('<div class="tbl-note">Level on points, separated by the head-to-head record the source gives '
                    '(played, won, drawn, lost, goals, points): ' + " &#183; ".join(h2h) + '</div>')
        return (f'<div class="grp"><div class="grp-head"><h3>Group {g["name"]}</h3><div class="fill"></div>'
                f'<div class="meta">{len(g["matches"])} matches</div></div>{tbl}'
                f'<details class="rnd"><summary><span class="rn">The six matchdays</span><span class="rd">every result</span>'
                f'<span class="rc">{len(g["matches"])} matches</span></summary><div class="gw-body">{rows}</div></details></div>')

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x)
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    def two_legged(rows, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(rows, 1):
            h, a = clname(m["h"]), clname(m["a"])
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            agg = re.sub(r"[a-z*]", "", m["agg"])
            extra = ""
            if m["agg"].endswith("y"): extra = " &#183; second leg a day later than scheduled"
            if m["agg"].endswith("x"): extra = " &#183; second leg a day earlier than scheduled"
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(h)} v {esc(a)}</div><div class="ko-agg">{agg} on aggregate{extra}</div></div>'
                    + cl_row(1, "first leg", h, a, x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", a, h, y2, x2, "", "", gh2, ga2) + '</div>')
        return out

    def qual_round(r):
        out = f'<div class="ko-div">{esc(r["name"])} &#183; {len(r["ties"])} ties</div>'
        for i, m in enumerate(r["ties"], 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            agg = re.sub(r"[a-z*]", "", m["agg"]) if m["agg"] else ""
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2) if m["l2"] else ([], [])
            body = cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
            if m["l2"]:
                body += cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2)
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} v {esc(m["a"])}</div><div class="ko-agg">{agg} on aggregate</div></div>'
                    + body + '</div>')
        return out

    clubs = set()
    for g in g1:
        for t in g["table"]:
            clubs.add(clname(t["team"]))
    clubs = sorted(clubs)
    clubgrid = "".join(f'<a class="cglink" href="club/cl2001-{_slug(c)}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div></a>' for c in clubs)

    gh1, ga1 = es_scorers("Raul 8, Zidane 45", final["hs"], final["as_"])
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Hampden Park, Glasgow &#183; 15 May 2002 &#183; 51,456</div>
      <div class="fc-line">
        <div class="fc-t"><span>{esc(final["h"])}</span>{crest(final["h"], root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest(final["a"], root="../", cls="fc-cr")}<span>{esc(final["a"])}</span></div>
      </div>
      <div class="fc-sub">Real Madrid won their ninth European Cup &#183; referee Urs Meier (Switzerland)</div>
      <div class="fc-goals"><span>Raul 8&#8242;, Zidane 45&#8242;</span><span>Lucio 14&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Hampden Park, Glasgow &#183; 15 May", final["h"], final["a"], final["hs"], final["as_"], "", "", gh1, ga1)}
    </div>"""

    g1html = "".join(grp(g) for g in g1)
    g2html = "".join(grp(g) for g in g2)
    qualhtml = "".join(qual_round(r) for r in d["qual"])

    facts = [("Clubs", "32 in the group stage"), ("Format", "Two group stages, then knockout"),
             ("Opened", "11 September 2001"), ("Final", "15 May 2002 &#183; Hampden Park"),
             ("Champions", "Real Madrid")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2001-02.html">Season 2001/02</a> <span>/</span> <a href="../season-2001-02.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs &#183; two group stages &#183; 13 knockout matches &#183; 11 September 2001 — 15 May 2002</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Hampden Park, Glasgow &#183; 15 May 2002</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Real Madrid's ninth European Cup came from the most famous goal of the season: Roberto Carlos's long ball out of the air and Zinedine Zidane's left-footed volley from the edge of the area, three minutes before half-time, to win it 2&#8211;1 against Bayer Leverkusen. Raul had scored after eight minutes, Lucio equalised six minutes later, and that was that.</p>

  {watch_section("02", "Watch the final", "Opened and checked, 24 December 2026", [
     {"fix":"Bayer Leverkusen 1&#8211;2 Real Madrid","ctx":"The final &#183; Hampden Park &#183; 15 May 2002",
      "links":[("Highlights &#183; Real Madrid's channel","","7bXAZfRTZQk","hi")]},
   ], "Real Madrid's own channel, on the right match and the right scoreline. No full match of this final was found on an official channel, so none is published.")}

  <div class="sec-head" id="clubs"><div class="no">03</div><h2>The 32 clubs</h2><div class="fill"></div>
    <div class="meta">Group stage entrants</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="sec-head" id="group1"><div class="no">04</div><h2>The first group stage</h2><div class="fill"></div>
    <div class="meta">8 groups &#183; 96 matches</div></div>
  <p class="lede">Eight groups of four, home and away. The top two went through to the second group stage and the third-placed teams dropped into the UEFA Cup. The first matchday in groups E to H was put back from 12 September to 10 October after the attacks in the United States.</p>
  {g1html}

  <div class="sec-head" id="group2"><div class="no">05</div><h2>The second group stage</h2><div class="fill"></div>
    <div class="meta">4 groups &#183; 48 matches</div></div>
  <p class="lede">The sixteen survivors were drawn into four new groups of four. The top two in each went to the quarter-finals: Manchester United, Bayern Munich, Barcelona, Real Madrid, Deportivo, Arsenal, Liverpool and Bayer Leverkusen.</p>
  {g2html}

  <div class="sec-head" id="knockout"><div class="no">06</div><h2>The knockout rounds</h2><div class="fill"></div>
    <div class="meta">Quarter-finals &#183; semi-finals</div></div>
  {two_legged(qf, 'Quarter-finals')}
  {two_legged(sf, 'Semi-finals')}

  <div class="sec-head" id="qualifying"><div class="no">07</div><h2>Qualifying</h2><div class="fill"></div>
    <div class="meta">3 phases &#183; 40 ties &#183; July and August 2001</div></div>
  {qualhtml}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All 96 first-stage matches, all 48 second-stage matches, both legs of every quarter-final and semi-final, the final, and all 40 qualifying ties &#8212; each with its half-time score where the source gives one, its scorers, and the group table as the source prints it. Every group table on this page was recomputed from that group's twelve matches and agrees with the source's own table exactly. Not carried: lineups (except the final, which the source prints in full), attendances except the final, and minutes played. Manchester United&#8211;Bayer Leverkusen in the semi-final finished 3&#8211;3 on aggregate, Leverkusen through on away goals; the page says so rather than calling it a draw.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, half-time score, goalscorer and group table from the RSSSF archive of the UEFA Champions League and UEFA Cup 2001/02. Single source for the results; the group tables are checked against the matches themselves as described above. Club crests are current badges from each club's Wikipedia entry, not the 2001/02 versions.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2001/02</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2001-02.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2001/02 — Anno Zero", body, root="../", active="season",
               nav_season="season-2001-02.html", nav_label="Season 2001/02",
               foot_season=FOOT_2001, foot_src=SRC_2001)
    open(os.path.join(OUT, "c", "champions-league-2001-02.html"), "w").write(doc)
    print("cl 2002 built:", len(clubs), "clubs,", len(g1), "+", len(g2), "groups")


def build_afcon_2010():
    """AFCON 2010 finals in Angola - Egypt beat Ghana in Luanda."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afcon2010.json")))

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    parts, no = "", 2
    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"] + (f' &#183; {esc(m["venue"])}' if m.get("venue") else ""),
                            m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].split()[1].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>{g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    for key, label in (("Quarterfinals", "Quarter-finals"), ("Semifinals", "Semi-finals"),
                       ("Third Place Match", "Third place"), ("Final", "Final")):
        r = d["ko"].get(key)
        if not r or not r["matches"]:
            continue
        ms = "".join(cl_row(i, m["date"] + (f' &#183; {esc(m["venue"])}' if m.get("venue") else "")
                            + (f' &#183; {esc(m["note"])}' if m.get("note") else ""),
                            m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                     for i, m in enumerate(r["matches"], 1))
        parts += (f'<div class="sec-head" id="ko{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["matches"])} matches</div></div>{ms}')
        no += 1

    facts = [("Winner", "Egypt"), ("Final", "1&#8211;0 v Ghana"), ("Venue", "Luanda"),
             ("Date", "31 January 2010"), ("Teams", "15 &#183; Togo withdrew")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; Africa Cup of Nations</span></div>
  <h1>Africa Cup of Nations<br>2010</h1>
  <div class="comp-sub">15 teams &#183; four groups and a knockout &#183; 10 &#8212; 31 January 2010 &#183; Angola</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Luanda &#183; 31 January 2010</div></div>
  <div class="final-card">
      <div class="fc-k">Final &#183; Luanda &#183; 31 January 2010</div>
      <div class="fc-line">
        <div class="fc-t"><span>Egypt</span>{crest("Egypt", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;0</div>
        <div class="fc-t">{crest("Ghana", root="../", cls="fc-cr")}<span>Ghana</span></div>
      </div>
      <div class="fc-sub">Gedo on 85 minutes &#183; Egypt&#8217;s third title in a row</div>
      <div class="fc-goals"><span>Gedo 85&#8242;</span><span></span></div>
  </div>
  <p class="lede" style="margin-top:26px">Egypt won the 2010 Africa Cup of Nations 1&#8211;0 against Ghana in Luanda, Gedo scoring on 85 minutes. Egypt had beaten Nigeria 3&#8211;1 in the quarter-final and Algeria 4&#8211;0 in the semi-final. Togo withdrew before the tournament after an attack on their team bus in Cabinda, so Group B was played with three teams and three matches.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the finals: the four groups with tables recomputed from their results and checked against the source (all four agree), then the quarter-finals, semi-finals, third-place match and final. Group B has three matches rather than six because Togo withdrew before the tournament, and its table is shown as the source prints it, with Togo listed as withdrawn and no record. Not carried: lineups, attendances, and video.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and venue from the RSSSF archive of the 2010 African Nations Cup, final tournament. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2008/09</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2010 — Anno Zero", body, root="../", active="season",
               nav_season="season-2008-09.html", nav_label="Season 2008/09",
               foot_season="Season 2008/09", foot_src=SRC_2008)
    open(os.path.join(OUT, "c", "afcon-2010.html"), "w").write(doc)
    print("afcon 2010 built")

def build_afcon_2008():
    """AFCON 2008 finals in Ghana - Egypt beat Cameroon in Accra."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afcon2008.json")))

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    parts, no = "", 2
    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"] + (f' &#183; {esc(m["venue"])}' if m.get("venue") else ""),
                            m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].split()[1].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>{g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    for key, label in (("Quarterfinals", "Quarter-finals"), ("Semifinals", "Semi-finals"),
                       ("Third Place Match", "Third place"), ("Final", "Final")):
        r = d["ko"].get(key)
        if not r or not r["matches"]:
            continue
        ms = "".join(cl_row(i, m["date"] + (f' &#183; {esc(m["venue"])}' if m.get("venue") else "")
                            + (f' &#183; {esc(m["note"])}' if m.get("note") else ""),
                            m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                     for i, m in enumerate(r["matches"], 1))
        parts += (f'<div class="sec-head" id="ko{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["matches"])} matches</div></div>{ms}')
        no += 1

    facts = [("Winner", "Egypt"), ("Final", "1&#8211;0 v Cameroon"), ("Venue", "Ohene Djan Stadium, Accra"),
             ("Date", "10 February 2008"), ("Teams", "16")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; Africa Cup of Nations</span></div>
  <h1>Africa Cup of Nations<br>2008</h1>
  <div class="comp-sub">16 teams &#183; four groups and a knockout &#183; 20 January &#8212; 10 February 2008 &#183; Ghana</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Accra &#183; 10 February 2008</div></div>
  <div class="final-card">
      <div class="fc-k">Final &#183; Accra &#183; 10 February 2008</div>
      <div class="fc-line">
        <div class="fc-t"><span>Cameroon</span>{crest("Cameroon", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;1</div>
        <div class="fc-t">{crest("Egypt", root="../", cls="fc-cr")}<span>Egypt</span></div>
      </div>
      <div class="fc-sub">Egypt&#8217;s sixth African title, and their second in a row</div>
      <div class="fc-goals"><span></span><span>Mohamed Aboutreika 77&#8242;</span></div>
  </div>
  <p class="lede" style="margin-top:26px">Egypt won the 2008 Africa Cup of Nations 1&#8211;0 against Cameroon in Accra, Mohamed Aboutreika scoring on 77 minutes. It was Egypt&#8217;s sixth title and their second in a row, after winning in Cairo in 2006, and they did it without conceding a goal in the knockout rounds.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the finals: the four groups with tables recomputed from the six results in each and checked against the source (all four agree), then the quarter-finals, semi-finals, third-place match and final. Not carried: lineups, attendances, and video.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and venue from the RSSSF archive of the 2008 African Nations Cup, final tournament. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2006/07</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2008 — Anno Zero", body, root="../", active="season",
               nav_season="season-2006-07.html", nav_label="Season 2006/07",
               foot_season="Season 2006/07", foot_src=SRC_2006)
    open(os.path.join(OUT, "c", "afcon-2008.html"), "w").write(doc)
    print("afcon 2008 built")


def build_afcon_qual_2008():
    """AFCON 2008 qualifying - twelve groups, Ghana the hosts."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afconq2008.json")))

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    parts, no = "", 2
    for g in d:
        ms = "".join(cl_row(i, "", m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        wd = ""
        if g["withdrawn"]:
            wd = '<div class="ko-div">Withdrawn</div>' + "".join(
                f'<p class="lede">{esc(w["team"])} &#8212; {esc(w["note"])}</p>' for w in g["withdrawn"])
        parts += (f'<div class="sec-head" id="g{g["name"].split()[1]}"><div class="no">{no:02d}</div>'
                  f'<h2>{g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}{wd}')
        no += 1

    total = sum(len(g["matches"]) for g in d)
    facts = [("Groups", "12"), ("Matches", str(total)),
             ("Qualified", "Ghana (hosts) plus the 12 group winners and the three best runners-up from groups 2&#8211;11"),
             ("Played", "September 2006 &#8212; October 2007")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2005-06.html">Season 2005/06</a> <span>/</span> <a href="../season-2005-06.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; Africa Cup of Nations</span></div>
  <h1>Africa Cup of Nations<br>2008 qualifying</h1>
  <div class="comp-sub">12 groups &#183; {total} matches &#183; September 2006 &#8212; October 2007</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="how"><div class="no">01</div><h2>How it worked</h2><div class="fill"></div>
    <div class="meta">Twelve groups, then the best runners-up</div></div>
  <p class="lede">Twelve groups, each played home and away, decided Africa&#8217;s places at the 2008 finals in Ghana. Every group winner qualified, along with the three best runners-up from groups 2 to 11, and Ghana qualified as hosts. The tables here are recomputed from the {total} group results and checked against the source&#8217;s own tables; all twelve agree.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of all twelve groups with the final tables, recomputed from the results. Teams that withdrew before playing are listed under their group as the source gives them rather than being counted in the table. Not carried: the finals in Ghana (a page of their own), lineups, attendances, and video.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result and table from the RSSSF archive of the 2008 African Nations Cup, qualifying tournament. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2005/06</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2005-06.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2008 qualifying — Anno Zero", body, root="../", active="season",
               nav_season="season-2005-06.html", nav_label="Season 2005/06",
               foot_season="Season 2005/06", foot_src=SRC_2005)
    open(os.path.join(OUT, "c", "afcon-2008-qualifying.html"), "w").write(doc)
    print("afcon qual 2008 built:", total, "matches")


def build_afcon_qual_2006():
    """AFCON 2006 qualifying - five groups, doubling as CAF's World Cup qualifying."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afconq2006.json")))

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def sc(x):
        mm = re.match(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    parts, no = "", 2
    out = ""
    for i, t in enumerate(d["ties"], 1):
        x1, y1 = sc(t["l1"]); x2, y2 = sc(t["l2"])
        if t["l2"]:
            agg = t["agg"]
            body = (cl_row(1, "first leg" + (" &#183; " + esc(t["venue1"]) if t["venue1"] else ""), t["h"], t["a"], x1, y1, "", "", "", "")
                    + cl_row(2, "second leg" + (" &#183; " + esc(t["venue2"]) if t["venue2"] else ""), t["a"], t["h"], x2, y2, "", "", "", ""))
        else:
            agg = t["l1"]
            body = cl_row(1, "only leg" + (" &#183; " + esc(t["venue1"]) if t["venue1"] else ""), t["h"], t["a"], x1, y1, "", "", "", "")
        out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                f'<div class="ko-agg">{agg} on aggregate</div></div>' + body + '</div>')
    parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Preliminary round</h2>'
              f'<div class="fill"></div><div class="meta">{len(d["ties"])} ties &#183; October and November 2003</div></div>{out}')
    no += 1

    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"] + (f' &#183; {esc(m["venue"])}' if m["venue"] else ""), m["h"], m["a"],
                            m["hs"], m["as_"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].split()[1]}"><div class="no">{no:02d}</div>'
                  f'<h2>{g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    facts = [("Groups", "5 &#183; six teams each"), ("Group matches", "150"),
             ("Preliminary ties", str(len(d["ties"]))),
             ("Qualified", "Egypt (hosts) plus the top three of each group"),
             ("Also", "CAF&#8217;s qualifying for the 2006 World Cup")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; Africa Cup of Nations</span></div>
  <h1>Africa Cup of Nations<br>2006 qualifying</h1>
  <div class="comp-sub">20 preliminary ties and five groups of six &#183; October 2003 &#8212; October 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="how"><div class="no">01</div><h2>How it worked</h2><div class="fill"></div>
    <div class="meta">The same matches decided Africa&#8217;s World Cup places</div></div>
  <p class="lede">Thirty teams came through a two-legged preliminary round in October and November 2003 into five groups of six. Each group played a full double round of ten matches between June 2004 and October 2005. The top three in every group qualified for the finals in Egypt, with the hosts taking a place in Group 3, where the top four went through; the group winners also qualified for the 2006 World Cup in Germany. The source states both rules on its own page, and the tables here are recomputed from the 150 group results and checked against it.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie of the preliminary round and every match of the five groups, with dates, venues, scores and the final tables recomputed from the results &#8212; all five tables agree with the source&#8217;s own. The source prints Burkina Faso v Central Africa in the preliminary round as a walkover after Central Africa withdrew, and prints the Congo-Brazzaville v Sierra Leone tie with a single leg only; the page carries those as the source gives them rather than inventing scores. Not carried: the final tournament in Egypt (a page of its own), lineups, and video.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, venue and table from the RSSSF archive of the 2006 African Nations Cup, qualifying tournament. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2006 qualifying — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "c", "afcon-2006-qualifying.html"), "w").write(doc)
    print("afcon qual 2006 built")


def build_afcon_qual_2004():
    """Africa Cup of Nations 2004 qualifying - thirteen groups, Tunis 2004 at the end."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afconq2004.json")))
    total = sum(len(g["matches"]) for g in d)

    def tbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table></div>')

    def grp(g, no):
        ms = ""
        for i, m in enumerate(g["matches"], 1):
            if m["hg"] is None:
                ms += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                       f'<div class="ko-t">{esc(m["h"])} v {esc(m["a"])}</div>'
                       f'<div class="ko-agg">{esc(m["note"] or "no result")}</div></div></div>')
                continue
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            lab = m["date"] + (f' &#183; {esc(m["venue"])}' if m["venue"] else "")
            ms += cl_row(i, lab, m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        note = f'<div class="note" style="margin-top:18px"><div class="k">Note</div><p>{esc(g["note"])}</p></div>' if g["note"] else ""
        return (f'<div class="sec-head" id="g{g["name"]}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                + tbl(g) + '<div class="ko-div">Matches</div>' + ms + note)

    winners = [(g["name"], g["table"][0]["team"]) for g in d if g["table"]]
    seconds = [(g["name"], g["table"][1]) for g in d if len(g["table"]) > 1 and int(g["name"]) in range(2, 10)]
    best = max(seconds, key=lambda x: (x[1]["pts"], x[1]["gf"] - x[1]["ga"], x[1]["gf"]))
    qualified = sorted([w[1] for w in winners] + [best[1]["team"]])
    qrows = "".join(f'<div class="scorer-row"><div class="n">{i}</div><div><div class="p">{esc(t)}</div>'
                    f'<div class="c">{esc(dict(winners).get(next((k for k, v in dict(winners).items() if v == t), ""), ""))}</div></div>'
                    f'<div class="g"></div></div>' for i, t in enumerate(qualified, 1))

    groups_html = "".join(grp(g, i) for i, g in enumerate(d, 2))

    facts = [("Groups", "13"), ("Teams", "46 in the draw"), ("Matches", str(total)),
             ("Played", "6 September 2002 &#8212; 6 July 2003"),
             ("Qualified", "13 winners + the best runner-up")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2002-03.html">Season 2002/03</a> <span>/</span> <a href="../season-2002-03.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>Nations Cup<br>2004 qualifying</h1>
  <div class="comp-sub">Thirteen groups &#183; the winners and the best runner-up go to Tunisia</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="qualified"><div class="no">01</div><h2>Who qualified</h2><div class="fill"></div>
    <div class="meta">13 group winners and the best runner-up</div></div>
  <p class="lede" style="margin-top:22px">Cameroon went through as holders and Tunisia as hosts, so neither played a qualifier. The other 46 teams were drawn into seven groups of four and six of three; the thirteen winners qualified, and the best runner-up from the seven four-team groups took the last place. Egypt won their group with fourteen goals and one conceded, beating Madagascar and Mauritius home and away apart from a 2&#8211;1 defeat in Antananarivo. The fourteen names below were worked out from the group tables; with Cameroon and Tunisia added they are the sixteen who played at the finals.</p>
  <div class="scorers">{qrows}</div>

  {groups_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every group, every match the source prints with its venue, date, score and scorers, and every group table &#8212; each table recomputed from its own matches and matching the source's table exactly. Where a side withdrew mid-group the source prints no score and the page shows the fixture as it stands rather than inventing one. Not carried: lineups, attendances and video. The finals themselves are on the 2003/04 season page, not here.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and table from the RSSSF archive of the African Nations Cup 2004, prepared by Karel Stokkermans and colleagues. Single source for the results &#8212; not cross-checked match by match against a second archive. The best runner-up is worked out here from the source's own tables among groups 2 to 9, as the source says the rule works; the fourteen names that produces match the sixteen who played at the finals once Cameroon and Tunisia are added, which is an independent check on the tables.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2002/03</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2002-03.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2004 qualifying — Anno Zero", body, root="../", active="season",
               nav_season="season-2002-03.html", nav_label="Season 2002/03",
               foot_season="Season 2002/03", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "afcon-2004-qualifying.html"), "w").write(doc)
    print("afcon 2004 qualifying built:", total, "matches; qualified:", ", ".join(qualified))


def build_caf_2005():
    """CAF Champions League 2005 - Al Ahly beat Etoile du Sahel over two legs."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2005.json")))

    def sc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def two_legged(ties, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = sc(m["l1"]); x2, y2 = sc(m["l2"])
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            body = (cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2))
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>' + body + '</div>')
        return out

    titles = {"Preliminary Round": "Preliminary round", "1/16 Finals": "Last 32", "1/8 Finals": "Last 16"}
    parts, no = "", 2
    for r in d["qual"]:
        if not r["ties"]:
            continue
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties</div></div>'
                  + two_legged(r["ties"], f'{len(r["ties"])} ties'))
        no += 1

    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"], m["h"], m["a"], m["hg"], m["ag"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    parts += (f'<div class="sec-head" id="semis"><div class="no">{no:02d}</div><h2>Semi-finals</h2>'
              f'<div class="fill"></div><div class="meta">2 ties &#183; two legs</div></div>'
              + two_legged(d["semis"], "2 ties"))

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; Sousse and Cairo &#183; 29 October and 12 November 2005</div>
      <div class="fc-line">
        <div class="fc-t"><span>Etoile du Sahel</span>{crest("Etoile du Sahel", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;3</div>
        <div class="fc-t">{crest("Al Ahly", root="../", cls="fc-cr")}<span>Al Ahly</span></div>
      </div>
      <div class="fc-sub">Al Ahly won 3&#8211;0 on aggregate &#183; their fourth African title, and the first of three in a row</div>
      <div class="fc-goals"><span></span><span>Aboutraika 20&#8242;, Osama Hosni 51&#8242;, Barakat 90&#8242; (second leg)</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "first leg &#183; Stade olympique de Sousse &#183; 29 Oct", "Etoile du Sahel", "Al Ahly", 0, 0, "", "", "", "")}
      {cl_row(2, "second leg &#183; Cairo &#183; 12 Nov", "Al Ahly", "Etoile du Sahel", 3, 0, "", "", *es_scorers("Aboutraika 20, Osama Hosni 51, Barakat 90", 3, 0))}
    </div>"""

    facts = [("Winner", "Al Ahly"), ("Final", "3&#8211;0 on aggregate v Etoile du Sahel"),
             ("First leg", "0&#8211;0 in Sousse, 29 October"), ("Second leg", "3&#8211;0 in Cairo, 12 November"),
             ("Ties", str(sum(len(r["ties"]) for r in d["qual"]) + len(d["semis"]) + 1))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; CAF Champions League</span></div>
  <h1>CAF Champions<br>League 2007</h1>
  <div class="comp-sub">46 ties and two groups &#183; preliminary round to the final &#183; January &#8212; 9 November 2007</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Sousse and Cairo &#183; 27 October and 9 November 2007</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Al Ahly won the 2005 CAF Champions League with a 3&#8211;0 win in Cairo after a goalless first leg in Sousse. Mohammed Aboutraika, Osama Hosni and Mohamed Barakat scored in the second leg. It was Al Ahly&#8217;s fourth African title and the first of three in a row under Manuel Jose, and it came after they had knocked out their own city rivals Zamalek in the semi-final, 4&#8211;1 on aggregate.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, both legs with the aggregate, plus the two group tables recomputed here from the twelve matches in each group and checked against the source&#8217;s own tables (both agree). The country code the source prints beside each club is kept in the name. The source prints the preliminary-round tie between Asante Kotoko and Wallidan as a walkover with no scores, after Wallidan were withdrawn by the Gambian federation; the page carries the competition without that tie rather than inventing a score. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2005 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and group table from the RSSSF archive of the 2005 African club competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2007 — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "c", "caf-champions-league-2005.html"), "w").write(doc)
    print("caf 2005 built")


def build_caf_2006():
    """CAF Champions League 2006 - Al Ahly beat CS Sfaxien over two legs."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2006.json")))

    def sc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def two_legged(ties, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = sc(m["l1"]); x2, y2 = sc(m["l2"])
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            body = (cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2))
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>' + body + '</div>')
        return out

    titles = {"Preliminary Round": "Preliminary round", "1/16 Finals": "Last 32", "1/8 Finals": "Last 16"}
    parts, no = "", 2
    for r in d["qual"]:
        if not r["ties"]:
            continue
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties</div></div>'
                  + two_legged(r["ties"], f'{len(r["ties"])} ties'))
        no += 1

    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"], m["h"], m["a"], m["hg"], m["ag"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    parts += (f'<div class="sec-head" id="semis"><div class="no">{no:02d}</div><h2>Semi-finals</h2>'
              f'<div class="fill"></div><div class="meta">2 ties &#183; two legs</div></div>'
              + two_legged(d["semis"], "2 ties"))

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; Sfax and Cairo &#183; 3 and 11 November 2006</div>
      <div class="fc-line">
        <div class="fc-t"><span>CS Sfaxien</span>{crest("CS Sfaxien", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;2</div>
        <div class="fc-t">{crest("Al Ahly", root="../", cls="fc-cr")}<span>Al Ahly</span></div>
      </div>
      <div class="fc-sub">Al Ahly won 2&#8211;1 on aggregate &#183; their fifth African title and second in a row</div>
      <div class="fc-goals"><span>Aboutreika 27&#8242; (first leg)</span><span>Aboutreika 90+2&#8242; (second leg)</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "first leg &#183; Sfax &#183; 3 Nov", "CS Sfaxien", "Al Ahly", 1, 1, "", "", *es_scorers("Aboutreika 27; Frimpong 53", 1, 1))}
      {cl_row(2, "second leg &#183; Cairo &#183; 11 Nov", "Al Ahly", "CS Sfaxien", 1, 0, "", "", *es_scorers("Aboutreika 90", 1, 0))}
    </div>"""

    facts = [("Winner", "Al Ahly"), ("Final", "2&#8211;1 on aggregate v CS Sfaxien"),
             ("First leg", "1&#8211;1 in Sfax, 3 November"), ("Second leg", "1&#8211;0 in Cairo, 11 November"),
             ("Ties", str(sum(len(r["ties"]) for r in d["qual"]) + len(d["semis"]) + 1))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2005-06.html">Season 2005/06</a> <span>/</span> <a href="../season-2005-06.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; CAF Champions League</span></div>
  <h1>CAF Champions<br>League 2005</h1>
  <div class="comp-sub">46 ties and two groups &#183; preliminary round to the final &#183; January &#8212; 12 November 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Sousse and Cairo &#183; 29 October and 12 November 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Al Ahly won the 2006 CAF Champions League 2&#8211;1 on aggregate against CS Sfaxien, drawing 1&#8211;1 in Sfax and winning 1&#8211;0 in Cairo with a goal from Mohamed Aboutreika in stoppage time. It was Al Ahly&#8217;s fifth African title and their second in a row.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, both legs with the aggregate, plus the two group tables recomputed here from the twelve matches in each group and checked against the source&#8217;s own tables (both agree). The country code the source prints beside each club is kept in the name. The source prints the preliminary-round tie between Asante Kotoko and Wallidan as a walkover with no scores, after Wallidan were withdrawn by the Gambian federation; the page carries the competition without that tie rather than inventing a score. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2005 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and group table from the RSSSF archive of the 2005 African club competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2005/06</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2005-06.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2005 — Anno Zero", body, root="../", active="season",
               nav_season="season-2005-06.html", nav_label="Season 2005/06",
               foot_season="Season 2005/06", foot_src=SRC_2005)
    open(os.path.join(OUT, "c", "caf-champions-league-2006.html"), "w").write(doc)
    print("caf 2006 built")

def build_caf_2010():
    """CAF Champions League 2010 - TP Mazembe beat Esperance over two legs."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2010.json")))

    def sc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def two_legged(ties, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, 1):
            if not (m.get("l1") or "").strip():
                wn = f' &#183; {esc(m["note"])}' if m.get("note") else ""
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">walkover, no match played{wn}</div></div></div>')
                continue
            x1, y1 = sc(m["l1"]); x2, y2 = sc(m["l2"])
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            body = (cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2))
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>' + body + '</div>')
        return out

    titles = {"Preliminary Round": "Preliminary round", "1/16 Finals": "Last 32", "1/8 Finals": "Last 16"}
    parts, no = "", 2
    for r in d["qual"]:
        if not r["ties"]:
            continue
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties</div></div>'
                  + two_legged(r["ties"], f'{len(r["ties"])} ties'))
        no += 1

    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"], m["h"], m["a"], m["hg"], m["ag"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    parts += (f'<div class="sec-head" id="semis"><div class="no">{no:02d}</div><h2>Semi-finals</h2>'
              f'<div class="fill"></div><div class="meta">2 ties &#183; two legs</div></div>'
              + two_legged(d["semis"], "2 ties"))

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; 31 October and 13 November 2010</div>
      <div class="fc-line">
        <div class="fc-t"><span>TP Mazembe (Lubumbashi)</span>{crest("TP Mazembe (Lubumbashi)", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">6&#8211;1</div>
        <div class="fc-t">{crest("Esp&#233;rance (Tunis)", root="../", cls="fc-cr")}<span>Esp&#233;rance (Tunis)</span></div>
      </div>
      <div class="fc-sub">6&#8211;1 on aggregate &#183; 5&#8211;0 in Lubumbashi, 1&#8211;1 in Tunis</div>
      <div class="fc-goals"><span>5&#8211;0 in Lubumbashi</span><span>1&#8211;1 in Tunis</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "first leg &#183; 31 Oct", "TP Mazembe (Lubumbashi)", "Esp&#233;rance (Tunis)", 5, 0, "", "", "", "")}
      {cl_row(2, "second leg &#183; 13 Nov", "Esp&#233;rance (Tunis)", "TP Mazembe (Lubumbashi)", 1, 1, "", "", "", "")}
    </div>"""

    facts = [("Winner", "TP Mazembe (Lubumbashi)"), ("Final", "6&#8211;1 on aggregate v Esp&#233;rance"),
             ("First leg", "TP Mazembe 5&#8211;0, 31 October"), ("Second leg", "1&#8211;1, 13 November"),
             ("Ties", str(sum(len(r["ties"]) for r in d["qual"]) + len(d["semis"]) + 1))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; CAF Champions League</span></div>
  <h1>CAF Champions<br>League 2010</h1>
  <div class="comp-sub">50 ties and two groups &#183; preliminary round to the final &#183; February &#8212; 13 November 2010</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Lubumbashi and Tunis &#183; 31 October and 13 November 2010</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">TP Mazembe won the 2010 CAF Champions League 6&#8211;1 on aggregate against Esp&#233;rance, winning the first leg 5&#8211;0 in Lubumbashi and drawing the second 1&#8211;1 in Tunis. It was the second African title in a row for a club that would go on to reach the Club World Cup final that December.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, both legs with the aggregate, plus the two group tables recomputed here from the twelve matches in each group and checked against the source&#8217;s own tables (both agree). The country code the source prints beside each club is kept in the name. The source prints no goalscorers for this season&#8217;s final, so the two legs carry scores only. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2010 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and group table from the RSSSF archive of the 2010 African club competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2009/10</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2010 — Anno Zero", body, root="../", active="season",
               nav_season="season-2009-10.html", nav_label="Season 2009/10",
               foot_season="Season 2009/10", foot_src=SRC_2009)
    open(os.path.join(OUT, "c", "caf-champions-league-2010.html"), "w").write(doc)
    print("caf 2010 built")

def build_caf_2009():
    """CAF Champions League 2009 - TP Mazembe beat Heartland on away goals."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2009.json")))

    def sc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def two_legged(ties, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, 1):
            if not (m.get("l1") or "").strip():
                wn = f' &#183; {esc(m["note"])}' if m.get("note") else ""
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">walkover, no match played{wn}</div></div></div>')
                continue
            x1, y1 = sc(m["l1"]); x2, y2 = sc(m["l2"])
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            body = (cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2))
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>' + body + '</div>')
        return out

    titles = {"Preliminary Round": "Preliminary round", "1/16 Finals": "Last 32", "1/8 Finals": "Last 16"}
    parts, no = "", 2
    for r in d["qual"]:
        if not r["ties"]:
            continue
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties</div></div>'
                  + two_legged(r["ties"], f'{len(r["ties"])} ties'))
        no += 1

    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"], m["h"], m["a"], m["hg"], m["ag"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    parts += (f'<div class="sec-head" id="semis"><div class="no">{no:02d}</div><h2>Semi-finals</h2>'
              f'<div class="fill"></div><div class="meta">2 ties &#183; two legs</div></div>'
              + two_legged(d["semis"], "2 ties"))

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; 1 and 7 November 2009</div>
      <div class="fc-line">
        <div class="fc-t"><span>Heartland (Owerri)</span>{crest("Heartland (Owerri)", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;2</div>
        <div class="fc-t">{crest("TP Mazembe (Lubumbashi)", root="../", cls="fc-cr")}<span>TP Mazembe (Lubumbashi)</span></div>
      </div>
      <div class="fc-sub">2&#8211;2 on aggregate &#183; TP Mazembe won on the away goals rule</div>
      <div class="fc-goals"><span>2&#8211;1 in Owerri</span><span>0&#8211;1 in Lubumbashi</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "first leg &#183; 1 Nov", "Heartland (Owerri)", "TP Mazembe (Lubumbashi)", 2, 1, "", "", "", "")}
      {cl_row(2, "second leg &#183; 7 Nov", "TP Mazembe (Lubumbashi)", "Heartland (Owerri)", 1, 0, "", "", "", "")}
    </div>"""

    facts = [("Winner", "TP Mazembe (Lubumbashi)"), ("Final", "2&#8211;2 on aggregate, away goals, v Heartland"),
             ("First leg", "Heartland 2&#8211;1, 1 November"), ("Second leg", "TP Mazembe 1&#8211;0, 7 November"),
             ("Ties", str(sum(len(r["ties"]) for r in d["qual"]) + len(d["semis"]) + 1))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; CAF Champions League</span></div>
  <h1>CAF Champions<br>League 2009</h1>
  <div class="comp-sub">50 ties and two groups &#183; preliminary round to the final &#183; February &#8212; 7 November 2009</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Owerri and Lubumbashi &#183; 1 and 7 November 2009</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">TP Mazembe won the 2009 CAF Champions League on the away goals rule after a 2&#8211;2 aggregate against Heartland: Heartland won the first leg 2&#8211;1 in Owerri and TP Mazembe won the second 1&#8211;0 in Lubumbashi. The source prints the aggregate with a footnote rather than saying which rule decided it, and marks no other tie that way.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, both legs with the aggregate, plus the two group tables recomputed here from the twelve matches in each group and checked against the source&#8217;s own tables (both agree). The country code the source prints beside each club is kept in the name. The source prints the final&#8217;s aggregate as 2&#8211;2 with an asterisk and no further note; the away goals reading is the only one that sends TP Mazembe through, and the page says so rather than presenting the tie as level. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2009 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and group table from the RSSSF archive of the 2009 African club competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2008/09</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2009 — Anno Zero", body, root="../", active="season",
               nav_season="season-2008-09.html", nav_label="Season 2008/09",
               foot_season="Season 2008/09", foot_src=SRC_2008)
    open(os.path.join(OUT, "c", "caf-champions-league-2009.html"), "w").write(doc)
    print("caf 2009 built")

def build_caf_2008():
    """CAF Champions League 2008 - Al Ahly beat Cotonsport over two legs."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2008.json")))

    def sc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def two_legged(ties, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, 1):
            if not (m.get("l1") or "").strip():
                wn = f' &#183; {esc(m["note"])}' if m.get("note") else ""
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">walkover, no match played{wn}</div></div></div>')
                continue
            x1, y1 = sc(m["l1"]); x2, y2 = sc(m["l2"])
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            body = (cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2))
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>' + body + '</div>')
        return out

    titles = {"Preliminary Round": "Preliminary round", "1/16 Finals": "Last 32", "1/8 Finals": "Last 16"}
    parts, no = "", 2
    for r in d["qual"]:
        if not r["ties"]:
            continue
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties</div></div>'
                  + two_legged(r["ties"], f'{len(r["ties"])} ties'))
        no += 1

    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"], m["h"], m["a"], m["hg"], m["ag"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    parts += (f'<div class="sec-head" id="semis"><div class="no">{no:02d}</div><h2>Semi-finals</h2>'
              f'<div class="fill"></div><div class="meta">2 ties &#183; two legs</div></div>'
              + two_legged(d["semis"], "2 ties"))

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; 2 and 16 November 2008</div>
      <div class="fc-line">
        <div class="fc-t"><span>Al-Ahly (Cairo)</span>{crest("Al-Ahly (Cairo)", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">4&#8211;2</div>
        <div class="fc-t">{crest("Cotonsport (Garoua)", root="../", cls="fc-cr")}<span>Cotonsport (Garoua)</span></div>
      </div>
      <div class="fc-sub">Al-Ahly won 4&#8211;2 on aggregate &#183; 2&#8211;0 in Cairo, 2&#8211;2 in Garoua</div>
      <div class="fc-goals"><span>Gomaa 4&#8242;, Flavio 15&#8242;</span><span>Hassan 38&#8242;, Shady Mohamed 89&#8242; pen</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "first leg &#183; 2 Nov", "Al-Ahly (Cairo)", "Cotonsport (Garoua)", 2, 0, "", "", *es_scorers("Gomaa 4, Flavio 15", 2, 0))}
      {cl_row(2, "second leg &#183; 16 Nov", "Cotonsport (Garoua)", "Al-Ahly (Cairo)", 2, 2, "", "", *es_scorers("Lancina 45, Kmalo 63; Hassan 38, Shady Mohamed 89pen", 2, 2))}
    </div>"""

    facts = [("Winner", "Al-Ahly (Cairo)"), ("Final", "4&#8211;2 on aggregate v Cotonsport"),
             ("First leg", "2&#8211;0, 2 November"), ("Second leg", "2&#8211;2, 16 November"),
             ("Ties", str(sum(len(r["ties"]) for r in d["qual"]) + len(d["semis"]) + 1))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; CAF Champions League</span></div>
  <h1>CAF Champions<br>League 2008</h1>
  <div class="comp-sub">50 ties and two groups &#183; preliminary round to the final &#183; February &#8212; 16 November 2008</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Cairo and Garoua &#183; 2 and 16 November 2008</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Al-Ahly won the 2008 CAF Champions League 4&#8211;2 on aggregate against Cotonsport, winning the first leg 2&#8211;0 in Cairo and drawing the second 2&#8211;2 in Garoua. It was Al-Ahly&#8217;s sixth African title. The source prints one preliminary-round tie, Al-Ahly against Al-Tahrir, as a walkover after Al-Tahrir withdrew before the first leg; the page carries it as a walkover rather than a score.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, both legs with the aggregate, plus the two group tables recomputed here from the twelve matches in each group and checked against the source&#8217;s own tables (both agree). The country code the source prints beside each club is kept in the name. Group B&#8217;s table is printed with two clubs sharing second place and no third, as the source gives it; the order shown is the source&#8217;s own. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2008 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and group table from the RSSSF archive of the 2008 African club competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2007/08</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2008 — Anno Zero", body, root="../", active="season",
               nav_season="season-2007-08.html", nav_label="Season 2007/08",
               foot_season="Season 2007/08", foot_src=SRC_2007)
    open(os.path.join(OUT, "c", "caf-champions-league-2008.html"), "w").write(doc)
    print("caf 2008 built")

def build_caf_2007():
    """CAF Champions League 2007 - Etoile du Sahel beat Al Ahly over two legs."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2007.json")))

    def sc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def two_legged(ties, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = sc(m["l1"]); x2, y2 = sc(m["l2"])
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            body = (cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2))
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>' + body + '</div>')
        return out

    titles = {"Preliminary Round": "Preliminary round", "1/16 Finals": "Last 32", "1/8 Finals": "Last 16"}
    parts, no = "", 2
    for r in d["qual"]:
        if not r["ties"]:
            continue
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties</div></div>'
                  + two_legged(r["ties"], f'{len(r["ties"])} ties'))
        no += 1

    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"], m["h"], m["a"], m["hg"], m["ag"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    parts += (f'<div class="sec-head" id="semis"><div class="no">{no:02d}</div><h2>Semi-finals</h2>'
              f'<div class="fill"></div><div class="meta">2 ties &#183; two legs</div></div>'
              + two_legged(d["semis"], "2 ties"))

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; 27 October and 9 November 2007</div>
      <div class="fc-line">
        <div class="fc-t"><span>Etoile du Sahel</span>{crest("Etoile du Sahel", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;1</div>
        <div class="fc-t">{crest("Al Ahly", root="../", cls="fc-cr")}<span>Al Ahly</span></div>
      </div>
      <div class="fc-sub">Etoile du Sahel won 3&#8211;1 on aggregate &#183; their first African title</div>
      <div class="fc-goals"><span>0&#8211;0 in the first leg</span><span>3&#8211;1 in the second leg</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "first leg &#183; 27 Oct", "Etoile du Sahel", "Al Ahly", 0, 0, "", "", "", "")}
      {cl_row(2, "second leg &#183; 9 Nov", "Al Ahly", "Etoile du Sahel", 1, 3, "", "", "", "")}
    </div>"""

    facts = [("Winner", "Etoile du Sahel"), ("Final", "3&#8211;1 on aggregate v Al Ahly"),
             ("First leg", "0&#8211;0, 27 October"), ("Second leg", "3&#8211;1, 9 November"),
             ("Ties", str(sum(len(r["ties"]) for r in d["qual"]) + len(d["semis"]) + 1))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; CAF Champions League</span></div>
  <h1>CAF Champions<br>League 2005</h1>
  <div class="comp-sub">46 ties and two groups &#183; preliminary round to the final &#183; January &#8212; 12 November 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Sousse and Cairo &#183; 29 October and 12 November 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Etoile du Sahel won the 2007 CAF Champions League 3&#8211;1 on aggregate against Al Ahly, after a goalless first leg and a 3&#8211;1 win in the second. It was Etoile&#8217;s first African title and it denied Al Ahly a third in a row.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, both legs with the aggregate, plus the two group tables recomputed here from the twelve matches in each group and checked against the source&#8217;s own tables (both agree). The country code the source prints beside each club is kept in the name. The source prints the preliminary-round tie between Asante Kotoko and Wallidan as a walkover with no scores, after Wallidan were withdrawn by the Gambian federation; the page carries the competition without that tie rather than inventing a score. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2005 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and group table from the RSSSF archive of the 2005 African club competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2006/07</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2005 — Anno Zero", body, root="../", active="season",
               nav_season="season-2006-07.html", nav_label="Season 2006/07",
               foot_season="Season 2006/07", foot_src=SRC_2006)
    open(os.path.join(OUT, "c", "caf-champions-league-2007.html"), "w").write(doc)
    print("caf 2007 built")
def build_afcon_2004():
    """Africa Cup of Nations 2004 - Tunisia win it at home."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afcon2004.json")))
    groups, ko = d["groups"], d["ko"]
    total = sum(len(g["matches"]) for g in groups) + sum(len(v["matches"]) for v in ko.values())

    def tbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"].title(), root="../")}'
                     f'<span>{esc(t["team"].title())}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th>'
                '<th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table></div>')

    def grp(g, no):
        ms = ""
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            lab = m["d"] + (f' &#183; {esc(m["venue"])}' if m["venue"] else "")
            if m["note"]:
                lab += f' &#183; {esc(m["note"])}'
            ms += cl_row(i, lab, m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                + tbl(g) + '<div class="ko-div">Matches</div>' + ms)

    def round_html(name, label, no):
        ms = ko.get(name, {}).get("matches", [])
        out = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2><div class="fill"></div>' \
              f'<div class="meta">{len(ms)} matches</div></div>'
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            lab = m["d"] + (f' &#183; {esc(m["venue"])}' if m["venue"] else "")
            if m["note"]:
                lab += f' &#183; {esc(m["note"])}'
            out += cl_row(i, lab, m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        return out

    final = ko["Final"]["matches"][0]
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Stade Olympique de Rades, Tunis &#183; 14 February 2004</div>
      <div class="fc-line">
        <div class="fc-t"><span>Tunisia</span>{crest("Tunisia", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Morocco", root="../", cls="fc-cr")}<span>Morocco</span></div>
      </div>
      <div class="fc-sub">Tunisia's first Africa Cup of Nations, won at home</div>
      <div class="fc-goals"><span>Francileudo dos Santos 5&#8242;, Ziad Jaziri 52&#8242;</span><span>Youssef Mokhtari 38&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Rades, Tunis &#183; 14 Feb", "Tunisia", "Morocco", 2, 1, "", "", *es_scorers("Francileudo dos Santos 5, Ziad Jaziri 52", 2, 1))}
    </div>"""

    facts = [("Teams", "16"), ("Groups", "Four of four"), ("Matches", str(total)),
             ("Champions", "Tunisia"), ("Final", "2&#8211;1 v Morocco &#183; 14 February 2004")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2003-04.html">Season 2003/04</a> <span>/</span> <a href="../season-2003-04.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>Africa Cup<br>of Nations 2004</h1>
  <div class="comp-sub">16 teams &#183; four groups, then a straight knockout &#183; 24 January — 14 February 2004 &#183; Tunisia</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Stade Olympique de Rades, Tunis &#183; 14 February 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Tunisia won the Africa Cup of Nations for the first time, at home, beating Morocco in the final in Rades. Francileudo dos Santos scored after five minutes, Youssef Mokhtari levelled before half-time, and Ziad Jaziri won it seven minutes into the second half. Egypt went out in the group stage: a 2-1 defeat by Algeria on the last day left them third in Group C behind Cameroon and Algeria.</p>

  {''.join(grp(g, i) for i, g in enumerate(groups, 2))}
  {round_html("Quarterfinals", "Quarter-finals", 6)}
  {round_html("Semifinals", "Semi-finals", 7)}
  {round_html("Third Place Match", "Third place", 8)}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All four groups with every match, each table recomputed from its six matches and matching the source's own table exactly, and the knockout rounds with the extra-time and penalty notes as printed. Not carried: lineups, attendances and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess. The qualifying competition is on the 2002/03 season page.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, venue and scorer from the RSSSF archive of the African Nations Cup 2004. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2003/04</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2003-04.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2004 — Anno Zero", body, root="../", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2003)
    open(os.path.join(OUT, "c", "afcon-2004.html"), "w").write(doc)
    print("afcon 2004 built:", total, "matches")


def build_cl_2004():
    """UEFA Champions League 2003/04 - Porto's year."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2004.json")))
    g1, r16, qf, sf, final = d["g1"], d["r16"], d["qf"], d["sf"], d["final"]

    def grp(g, no):
        rows, last_d = "", None
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as_"], m["hht"], m["aht"], gh, ga)
        trows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            trows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(clname(t["team"]), root="../")}'
                      f'<span>{esc(clname(t["team"]))}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                      f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                '<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th>'
                '<th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + trows + '</tbody></table></div><div class="ko-div">Matches</div>' + rows)

    def ties(ts, label, no):
        out = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2><div class="fill"></div>' \
              f'<div class="meta">{len(ts)} ties</div></div><div class="ko-div">{len(ts)} ties</div>'
        for i, m in enumerate(ts, 1):
            agg = re.sub(r"[*a-z]", "", m["agg"]) + " on aggregate"
            if m.get("pens"):
                agg += " · " + m["pens"] + " on penalties"
            gh1, ga1 = es_scorers(m.get("sc1", ""), 0, 0)
            gh2, ga2 = es_scorers(m.get("sc2", ""), 0, 0)
            x1, y1 = (m["l1"].split("-") + ["0", "0"])[:2]
            x2, y2 = (m["l2"].split("-") + ["0", "0"])[:2]
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(clname(m["h"]))} ({esc(m["hc"])}) v {esc(clname(m["a"]))} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{esc(agg)}</div></div>'
                    + cl_row(1, "first leg", clname(m["h"]), clname(m["a"]), x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", clname(m["a"]), clname(m["h"]), y2, x2, "", "", gh2, ga2) + '</div>')
        return out

    clubs = sorted({clname(t["team"]) for g in g1 for t in g["table"]})
    clubgrid = "".join(f'<a class="cglink" href="club/cl2003-{_slug(c)}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div></a>' for c in clubs)

    gh1, ga1 = es_scorers("", 0, 0)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Arena auf Schalke, Gelsenkirchen &#183; 26 May 2004</div>
      <div class="fc-line">
        <div class="fc-t"><span>Monaco</span>{crest("AS Monaco", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;3</div>
        <div class="fc-t">{crest("FC Porto", root="../", cls="fc-cr")}<span>Porto</span></div>
      </div>
      <div class="fc-sub">Porto's second European Cup, a year after the UEFA Cup</div>
      <div class="fc-goals"><span></span><span>Carlos Alberto 39&#8242;, Deco 71&#8242;, Alenichev 75&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Arena auf Schalke, Gelsenkirchen &#183; 26 May", "AS Monaco", "FC Porto", 0, 3, "", "", gh1, ga1)}
    </div>"""

    facts = [("Clubs", "32 in the group stage"), ("Format", "Eight groups, then straight knockout"),
             ("Opened", "16 September 2003"), ("Final", "26 May 2004 &#183; Gelsenkirchen"),
             ("Champions", "Porto")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2003-04.html">Season 2003/04</a> <span>/</span> <a href="../season-2003-04.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 16 September 2003 — 26 May 2004</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Arena auf Schalke, Gelsenkirchen &#183; 26 May 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Jose Mourinho's Porto won the European Cup a year after taking the UEFA Cup, and they did it the hard way: Monaco had knocked out Real Madrid and Chelsea, but Porto scored three times in the second half through Carlos Alberto, Deco and Alenichev. The season was the first with a single group stage: sixteen teams went straight from the groups to the last sixteen, and the second group phase of the previous four years was gone.</p>

  {''.join(grp(g, i) for i, g in enumerate(g1, 2))}
  {ties(r16, "Round of 16", 10)}
  {ties(qf, "Quarter-finals", 11)}
  {ties(sf, "Semi-finals", 12)}
  <div class="sec-head" id="clubs"><div class="no">13</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All eight groups with every match, each group table recomputed from its twelve matches and matching the source's own table exactly, the knockouts from the round of 16 to the final with both legs and the aggregate, and the final. Not carried: the qualifying rounds before the group stage, attendances, lineups and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, table and the final's goals from the RSSSF archive of the UEFA Champions League and UEFA Cup 2003/04. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2003/04</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2003-04.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2003/04 — Anno Zero", body, root="../", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2003)
    open(os.path.join(OUT, "c", "champions-league-2003-04.html"), "w").write(doc)
    print("cl 2004 built:", len(clubs), "clubs")


def build_cl_2005():
    """UEFA Champions League 2004/05 - Liverpool in Istanbul."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2005.json")))
    g1, r16, qf, sf, final = d["g1"], d["r16"], d["qf"], d["sf"], d["final"]

    def grp(g, no):
        rows, last_d = "", None
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as_"], m["hht"], m["aht"], gh, ga)
        trows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            trows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(clname(t["team"]), root="../")}'
                      f'<span>{esc(clname(t["team"]))}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                      f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                '<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th>'
                '<th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + trows + '</tbody></table></div><div class="ko-div">Matches</div>' + rows)

    def ties(ts, label, no):
        out = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2><div class="fill"></div>' \
              f'<div class="meta">{len(ts)} ties</div></div><div class="ko-div">{len(ts)} ties</div>'
        for i, m in enumerate(ts, 1):
            agg = re.sub(r"[*a-z]", "", m["agg"]) + " on aggregate"
            if m.get("pens"):
                agg += " · " + m["pens"] + " on penalties"
            gh1, ga1 = es_scorers(m.get("sc1", ""), 0, 0)
            gh2, ga2 = es_scorers(m.get("sc2", ""), 0, 0)
            x1, y1 = (m["l1"].split("-") + ["0", "0"])[:2]
            x2, y2 = (m["l2"].split("-") + ["0", "0"])[:2]
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(clname(m["h"]))} ({esc(m["hc"])}) v {esc(clname(m["a"]))} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{esc(agg)}</div></div>'
                    + cl_row(1, "first leg", clname(m["h"]), clname(m["a"]), x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", clname(m["a"]), clname(m["h"]), y2, x2, "", "", gh2, ga2) + '</div>')
        return out

    clubs = sorted({clname(t["team"]) for g in g1 for t in g["table"]})
    clubgrid = "".join(f'<a class="cglink" href="club/cl2004-{_slug(c)}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div></a>' for c in clubs)

    gh1, ga1 = es_scorers("", 0, 0)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Ataturk Olympic Stadium, Istanbul &#183; 25 May 2005</div>
      <div class="fc-line">
        <div class="fc-t"><span>Liverpool</span>{crest("Liverpool", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;3</div>
        <div class="fc-t">{crest("Milan AC", root="../", cls="fc-cr")}<span>Milan</span></div>
      </div>
      <div class="fc-sub">3&#8211;3 after extra time &#183; Liverpool won 3&#8211;2 on penalties</div>
      <div class="fc-goals"><span>Gerrard 54&#8242;, Smicer 56&#8242;, Alonso 60&#8242;</span><span>Maldini 1&#8242;, Crespo 38&#8242;, 43&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Ataturk Olympic Stadium, Istanbul &#183; 25 May &#183; att. after extra time", "Liverpool", "Milan AC", 3, 3, "", "", gh1, ga1)}
    </div>"""

    facts = [("Clubs", "32 in the group stage"), ("Format", "Eight groups, then straight knockout"),
             ("Opened", "14 September 2004"), ("Final", "25 May 2005 &#183; Istanbul"),
             ("Champions", "Liverpool")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 12 September 2006 &#8212; 23 May 2007</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Olympic Stadium, Athens &#183; 23 May 2007</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Liverpool won their fifth European Cup from three goals down at half-time. Paolo Maldini scored after a minute, Hernan Crespo twice before the break, and then Steven Gerrard, Vladimir Smicer and Xabi Alonso, from the rebound of his own saved penalty, levelled inside seven second-half minutes. Jerzy Dudek saved from Andriy Shevchenko in the shoot-out, which Liverpool won 3&#8211;2.</p>

  {''.join(grp(g, i) for i, g in enumerate(g1, 2))}
  {ties(r16, "Round of 16", 10)}
  {ties(qf, "Quarter-finals", 11)}
  {ties(sf, "Semi-finals", 12)}
  <div class="sec-head" id="clubs"><div class="no">13</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All eight groups with every match, each group table recomputed from its twelve matches and matching the source's own table exactly, the knockouts from the round of 16 to the final with both legs and the aggregate, and the final. Not carried: the qualifying rounds before the group stage, attendances, lineups and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, table and the final's goals from the RSSSF archive of the UEFA Champions League and UEFA Cup 2004/05. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2004/05 — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2003)
    open(os.path.join(OUT, "c", "champions-league-2004-05.html"), "w").write(doc)
    print("cl 2005 built:", len(clubs), "clubs")


def build_cl_2006():
    """UEFA Champions League 2005/06 - Barcelona beat ten-man Arsenal in Paris."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2006.json")))
    g1, r16, qf, sf, final = d["g1"], d["r16"], d["qf"], d["sf"], d["final"]

    def grp(g, no):
        rows, last_d = "", None
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as_"], m["hht"], m["aht"], gh, ga)
        trows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            trows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(clname(t["team"]), root="../")}'
                      f'<span>{esc(clname(t["team"]))}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                      f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                '<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th>'
                '<th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + trows + '</tbody></table></div><div class="ko-div">Matches</div>' + rows)

    def ties(ts, label, no):
        out = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2><div class="fill"></div>' \
              f'<div class="meta">{len(ts)} ties</div></div><div class="ko-div">{len(ts)} ties</div>'
        for i, m in enumerate(ts, 1):
            agg = re.sub(r"[*a-z]", "", m["agg"]) + " on aggregate"
            if m.get("pens"):
                agg += " · " + m["pens"] + " on penalties"
            gh1, ga1 = es_scorers(m.get("sc1", ""), 0, 0)
            gh2, ga2 = es_scorers(m.get("sc2", ""), 0, 0)
            x1, y1 = (m["l1"].split("-") + ["0", "0"])[:2]
            x2, y2 = (m["l2"].split("-") + ["0", "0"])[:2]
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(clname(m["h"]))} ({esc(m["hc"])}) v {esc(clname(m["a"]))} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{esc(agg)}</div></div>'
                    + cl_row(1, "first leg", clname(m["h"]), clname(m["a"]), x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", clname(m["a"]), clname(m["h"]), y2, x2, "", "", gh2, ga2) + '</div>')
        return out

    clubs = sorted({clname(t["team"]) for g in g1 for t in g["table"]})
    clubgrid = "".join(f'<a class="cglink" href="club/cl2005-{_slug(c)}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div></a>' for c in clubs)

    gh1, ga1 = es_scorers("", 0, 0)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Stade de France, Saint-Denis &#183; 17 May 2006 &#183; 79,610</div>
      <div class="fc-line">
        <div class="fc-t"><span>Barcelona</span>{crest("FC Barcelona", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Arsenal", root="../", cls="fc-cr")}<span>Arsenal</span></div>
      </div>
      <div class="fc-sub">Arsenal led with ten men after Jens Lehmann was sent off on 18 minutes</div>
      <div class="fc-goals"><span>Eto&#8217;o 76&#8242;, Belletti 81&#8242;</span><span>Campbell 37&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Stade de France, Saint-Denis &#183; 17 May", "FC Barcelona", "Arsenal", 2, 1, "", "", *es_scorers("Etoo 76, Belletti 81; Campbell 37", 2, 1))}
    </div>"""

    facts = [("Clubs", "32 in the group stage"), ("Format", "Eight groups, then straight knockout"),
             ("Opened", "13 September 2005"), ("Final", "17 May 2006 &#183; Saint-Denis"),
             ("Champions", "Barcelona")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2005-06.html">Season 2005/06</a> <span>/</span> <a href="../season-2005-06.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 14 September 2004 — 25 May 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Ataturk Olympic Stadium, Istanbul &#183; 25 May 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Liverpool won their fifth European Cup from three goals down at half-time. Paolo Maldini scored after a minute, Hernan Crespo twice before the break, and then Steven Gerrard, Vladimir Smicer and Xabi Alonso, from the rebound of his own saved penalty, levelled inside seven second-half minutes. Jerzy Dudek saved from Andriy Shevchenko in the shoot-out, which Liverpool won 3&#8211;2.</p>

  {''.join(grp(g, i) for i, g in enumerate(g1, 2))}
  {ties(r16, "Round of 16", 10)}
  {ties(qf, "Quarter-finals", 11)}
  {ties(sf, "Semi-finals", 12)}
  <div class="sec-head" id="clubs"><div class="no">13</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All eight groups with every match, each group table recomputed from its twelve matches and matching the source's own table exactly, the knockouts from the round of 16 to the final with both legs and the aggregate, and the final. Not carried: the qualifying rounds before the group stage, attendances, lineups and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, table and the final's goals from the RSSSF archive of the UEFA Champions League and UEFA Cup 2005/06. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2005/06</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2005-06.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2005/06 — Anno Zero", body, root="../", active="season",
               nav_season="season-2005-06.html", nav_label="Season 2005/06",
               foot_season="Season 2005/06", foot_src=SRC_2003)
    open(os.path.join(OUT, "c", "champions-league-2005-06.html"), "w").write(doc)
    print("cl 2006 built:", len(clubs), "clubs")

def build_cl_2007():
    """UEFA Champions League 2006/07 - Milan beat Liverpool in Athens."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2007.json")))
    g1, r16, qf, sf, final = d["g1"], d["r16"], d["qf"], d["sf"], d["final"]

    def grp(g, no):
        rows, last_d = "", None
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as_"], m["hht"], m["aht"], gh, ga)
        trows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            trows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(clname(t["team"]), root="../")}'
                      f'<span>{esc(clname(t["team"]))}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                      f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                '<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th>'
                '<th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + trows + '</tbody></table></div><div class="ko-div">Matches</div>' + rows)

    def ties(ts, label, no):
        out = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2><div class="fill"></div>' \
              f'<div class="meta">{len(ts)} ties</div></div><div class="ko-div">{len(ts)} ties</div>'
        for i, m in enumerate(ts, 1):
            agg = re.sub(r"[*a-z]", "", m["agg"]) + " on aggregate"
            if m.get("pens"):
                agg += " · " + m["pens"] + " on penalties"
            gh1, ga1 = es_scorers(m.get("sc1", ""), 0, 0)
            gh2, ga2 = es_scorers(m.get("sc2", ""), 0, 0)
            x1, y1 = (m["l1"].split("-") + ["0", "0"])[:2]
            x2, y2 = (m["l2"].split("-") + ["0", "0"])[:2]
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(clname(m["h"]))} ({esc(m["hc"])}) v {esc(clname(m["a"]))} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{esc(agg)}</div></div>'
                    + cl_row(1, "first leg", clname(m["h"]), clname(m["a"]), x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", clname(m["a"]), clname(m["h"]), y2, x2, "", "", gh2, ga2) + '</div>')
        return out

    clubs = sorted({clname(t["team"]) for g in g1 for t in g["table"]})
    clubgrid = "".join(f'<a class="cglink" href="club/cl2006-{_slug(c)}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div></a>' for c in clubs)

    gh1, ga1 = es_scorers("", 0, 0)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Olympic Stadium, Athens &#183; 23 May 2007</div>
      <div class="fc-line">
        <div class="fc-t"><span>Milan</span>{crest("Milan AC", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Liverpool", root="../", cls="fc-cr")}<span>Liverpool</span></div>
      </div>
      <div class="fc-sub">Filippo Inzaghi twice &#183; Milan&#8217;s seventh European Cup, two years after Istanbul</div>
      <div class="fc-goals"><span>Inzaghi 45&#8242;, 82&#8242;</span><span>Kuyt 89&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Olympic Stadium, Athens &#183; 23 May", "Milan AC", "Liverpool", 2, 1, "", "", *es_scorers("Inzaghi 45, 82; Kuyt 89", 2, 1))}
    </div>"""

    facts = [("Clubs", "32 in the group stage"), ("Format", "Eight groups, then straight knockout"),
             ("Opened", "12 September 2006"), ("Final", "23 May 2007 &#183; Athens"),
             ("Champions", "Milan")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 14 September 2004 — 25 May 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Ataturk Olympic Stadium, Istanbul &#183; 25 May 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Milan won the 2007 Champions League 2&#8211;1 against Liverpool in Athens, Filippo Inzaghi scoring in first-half stoppage time and again on 82 minutes before Dirk Kuyt pulled one back. It was Milan&#8217;s seventh European Cup and a rematch of the 2005 final in Istanbul, which Liverpool had won on penalties.</p>

  {''.join(grp(g, i) for i, g in enumerate(g1, 2))}
  {ties(r16, "Round of 16", 10)}
  {ties(qf, "Quarter-finals", 11)}
  {ties(sf, "Semi-finals", 12)}
  <div class="sec-head" id="clubs"><div class="no">13</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All eight groups with every match, each group table recomputed from its twelve matches and matching the source's own table exactly, the knockouts from the round of 16 to the final with both legs and the aggregate, and the final. Not carried: the qualifying rounds before the group stage, attendances, lineups and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, table and the final's goals from the RSSSF archive of the UEFA Champions League and UEFA Cup 2006/07. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2006/07</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2006/07 — Anno Zero", body, root="../", active="season",
               nav_season="season-2006-07.html", nav_label="Season 2006/07",
               foot_season="Season 2006/07", foot_src=SRC_2003)
    open(os.path.join(OUT, "c", "champions-league-2006-07.html"), "w").write(doc)
    print("cl 2007 built:", len(clubs), "clubs")
def build_cl_2010():
    """UEFA Champions League 2009/10 - Internazionale beat Bayern Munchen in Madrid."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2010.json")))
    g1, r16, qf, sf, final = d["g1"], d["r16"], d["qf"], d["sf"], d["final"]

    def grp(g, no):
        rows, last_d = "", None
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as_"], m["hht"], m["aht"], gh, ga)
        trows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            trows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(clname(t["team"]), root="../")}'
                      f'<span>{esc(clname(t["team"]))}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                      f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                '<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th>'
                '<th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + trows + '</tbody></table></div><div class="ko-div">Matches</div>' + rows)

    def ties(ts, label, no):
        out = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2><div class="fill"></div>' \
              f'<div class="meta">{len(ts)} ties</div></div><div class="ko-div">{len(ts)} ties</div>'
        for i, m in enumerate(ts, 1):
            agg = re.sub(r"[*a-z]", "", m["agg"]) + " on aggregate"
            if m.get("pens"):
                agg += " · " + m["pens"] + " on penalties"
            gh1, ga1 = es_scorers(m.get("sc1", ""), 0, 0)
            gh2, ga2 = es_scorers(m.get("sc2", ""), 0, 0)
            x1, y1 = (m["l1"].split("-") + ["0", "0"])[:2]
            x2, y2 = (m["l2"].split("-") + ["0", "0"])[:2]
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(clname(m["h"]))} ({esc(m["hc"])}) v {esc(clname(m["a"]))} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{esc(agg)}</div></div>'
                    + cl_row(1, "first leg", clname(m["h"]), clname(m["a"]), x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", clname(m["a"]), clname(m["h"]), y2, x2, "", "", gh2, ga2) + '</div>')
        return out

    clubs = sorted({clname(t["team"]) for g in g1 for t in g["table"]})
    clubgrid = "".join(f'<a class="cglink" href="club/cl2009-{_slug(c)}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div></a>' for c in clubs)

    gh1, ga1 = es_scorers("", 0, 0)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Estadio Santiago Bernab&#233;u, Madrid &#183; 22 May 2010</div>
      <div class="fc-line">
        <div class="fc-t"><span>Internazionale</span>{crest("Internazionale", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;0</div>
        <div class="fc-t">{crest("Bayern M&#252;nchen", root="../", cls="fc-cr")}<span>Bayern M&#252;nchen</span></div>
      </div>
      <div class="fc-sub">Diego Milito on 35 and 70</div>
      <div class="fc-goals"><span>Milito 35&#8242;, 70&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Bernab&#233;u, Madrid &#183; 22 May", "Internazionale", "Bayern M&#252;nchen", 2, 0, "", "", *es_scorers("Milito 35, 70", 2, 0))}
    </div>"""

    facts = [("Clubs", "32 in the group stage"), ("Format", "Eight groups, then straight knockout"),
             ("Opened", "15 September 2009"), ("Final", "22 May 2010 &#183; Madrid"),
             ("Champions", "Internazionale")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 15 September 2009 &#8212; 22 May 2010</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Estadio Santiago Bernab&#233;u, Madrid &#183; 22 May 2010</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Internazionale won the 2010 Champions League 2&#8211;0 against Bayern M&#252;nchen at the Bernab&#233;u in Madrid, Diego Milito scoring on 35 and 70 minutes. It was Inter&#8217;s first European Cup since 1965 and Jos&#233; Mourinho&#8217;s second, after Porto in 2004. Inter had knocked out Chelsea, CSKA Moskva and holders Barcelona on the way; Bayern had beaten Fiorentina, Manchester United and Lyon.</p>

  {''.join(grp(g, i) for i, g in enumerate(g1, 2))}
  {ties(r16, "Round of 16", 10)}
  {ties(qf, "Quarter-finals", 11)}
  {ties(sf, "Semi-finals", 12)}
  <div class="sec-head" id="clubs"><div class="no">13</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All eight groups with every match, each group table recomputed from its twelve matches and matching the source's own table exactly, the knockouts from the round of 16 to the final with both legs and the aggregate, and the final. Not carried: the qualifying rounds before the group stage, attendances, lineups and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, table and the final's goals from the RSSSF archive of the UEFA Champions League and UEFA Cup 2009/10. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2009/10</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2009/10 — Anno Zero", body, root="../", active="season",
               nav_season="season-2009-10.html", nav_label="Season 2009/10",
               foot_season="Season 2009/10", foot_src=SRC_2009)
    open(os.path.join(OUT, "c", "champions-league-2009-10.html"), "w").write(doc)
    print("cl 2010 built:", len(clubs), "clubs")

def build_cl_2009():
    """UEFA Champions League 2008/09 - Barcelona beat Manchester United in Rome."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2009.json")))
    g1, r16, qf, sf, final = d["g1"], d["r16"], d["qf"], d["sf"], d["final"]

    def grp(g, no):
        rows, last_d = "", None
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as_"], m["hht"], m["aht"], gh, ga)
        trows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            trows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(clname(t["team"]), root="../")}'
                      f'<span>{esc(clname(t["team"]))}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                      f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                '<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th>'
                '<th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + trows + '</tbody></table></div><div class="ko-div">Matches</div>' + rows)

    def ties(ts, label, no):
        out = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2><div class="fill"></div>' \
              f'<div class="meta">{len(ts)} ties</div></div><div class="ko-div">{len(ts)} ties</div>'
        for i, m in enumerate(ts, 1):
            agg = re.sub(r"[*a-z]", "", m["agg"]) + " on aggregate"
            if m.get("pens"):
                agg += " · " + m["pens"] + " on penalties"
            gh1, ga1 = es_scorers(m.get("sc1", ""), 0, 0)
            gh2, ga2 = es_scorers(m.get("sc2", ""), 0, 0)
            x1, y1 = (m["l1"].split("-") + ["0", "0"])[:2]
            x2, y2 = (m["l2"].split("-") + ["0", "0"])[:2]
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(clname(m["h"]))} ({esc(m["hc"])}) v {esc(clname(m["a"]))} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{esc(agg)}</div></div>'
                    + cl_row(1, "first leg", clname(m["h"]), clname(m["a"]), x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", clname(m["a"]), clname(m["h"]), y2, x2, "", "", gh2, ga2) + '</div>')
        return out

    clubs = sorted({clname(t["team"]) for g in g1 for t in g["table"]})
    clubgrid = "".join(f'<a class="cglink" href="club/cl2008-{_slug(c)}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div></a>' for c in clubs)

    gh1, ga1 = es_scorers("", 0, 0)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Stadio Olimpico, Roma &#183; 27 May 2009</div>
      <div class="fc-line">
        <div class="fc-t"><span>Barcelona</span>{crest("FC Barcelona", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;0</div>
        <div class="fc-t">{crest("Manchester United", root="../", cls="fc-cr")}<span>Manchester United</span></div>
      </div>
      <div class="fc-sub">Eto&#8217;o after 10 minutes, Messi on 70</div>
      <div class="fc-goals"><span>Eto&#8217;o 10&#8242;, Messi 70&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Stadio Olimpico, Roma &#183; 27 May", "FC Barcelona", "Manchester United", 2, 0, "", "", *es_scorers("Etoo 10, Messi 70", 2, 0))}
    </div>"""

    facts = [("Clubs", "32 in the group stage"), ("Format", "Eight groups, then straight knockout"),
             ("Opened", "16 September 2008"), ("Final", "27 May 2009 &#183; Roma"),
             ("Champions", "Barcelona")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 16 September 2008 &#8212; 27 May 2009</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Stadio Olimpico, Roma &#183; 27 May 2009</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Barcelona won the 2009 Champions League 2&#8211;0 against Manchester United in Rome, Samuel Eto&#8217;o opening the scoring after 10 minutes and Lionel Messi adding the second on 70. Barcelona had knocked out Bayern M&#252;nchen, Lyon and Chelsea on the way; United, the holders, had beaten Inter, Porto and Arsenal.</p>

  {''.join(grp(g, i) for i, g in enumerate(g1, 2))}
  {ties(r16, "Round of 16", 10)}
  {ties(qf, "Quarter-finals", 11)}
  {ties(sf, "Semi-finals", 12)}
  <div class="sec-head" id="clubs"><div class="no">13</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All eight groups with every match, each group table recomputed from its twelve matches and matching the source's own table exactly, the knockouts from the round of 16 to the final with both legs and the aggregate, and the final. Not carried: the qualifying rounds before the group stage, attendances, lineups and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, table and the final's goals from the RSSSF archive of the UEFA Champions League and UEFA Cup 2008/09. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2008/09</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2008/09 — Anno Zero", body, root="../", active="season",
               nav_season="season-2008-09.html", nav_label="Season 2008/09",
               foot_season="Season 2008/09", foot_src=SRC_2008)
    open(os.path.join(OUT, "c", "champions-league-2008-09.html"), "w").write(doc)
    print("cl 2009 built:", len(clubs), "clubs")

def build_cl_2008():
    """UEFA Champions League 2007/08 - Manchester United beat Chelsea on penalties in Moscow."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2008.json")))
    g1, r16, qf, sf, final = d["g1"], d["r16"], d["qf"], d["sf"], d["final"]

    def grp(g, no):
        rows, last_d = "", None
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as_"], m["hht"], m["aht"], gh, ga)
        trows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            trows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(clname(t["team"]), root="../")}'
                      f'<span>{esc(clname(t["team"]))}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                      f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                '<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th>'
                '<th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + trows + '</tbody></table></div><div class="ko-div">Matches</div>' + rows)

    def ties(ts, label, no):
        out = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2><div class="fill"></div>' \
              f'<div class="meta">{len(ts)} ties</div></div><div class="ko-div">{len(ts)} ties</div>'
        for i, m in enumerate(ts, 1):
            agg = re.sub(r"[*a-z]", "", m["agg"]) + " on aggregate"
            if m.get("pens"):
                agg += " · " + m["pens"] + " on penalties"
            gh1, ga1 = es_scorers(m.get("sc1", ""), 0, 0)
            gh2, ga2 = es_scorers(m.get("sc2", ""), 0, 0)
            x1, y1 = (m["l1"].split("-") + ["0", "0"])[:2]
            x2, y2 = (m["l2"].split("-") + ["0", "0"])[:2]
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(clname(m["h"]))} ({esc(m["hc"])}) v {esc(clname(m["a"]))} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{esc(agg)}</div></div>'
                    + cl_row(1, "first leg", clname(m["h"]), clname(m["a"]), x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", clname(m["a"]), clname(m["h"]), y2, x2, "", "", gh2, ga2) + '</div>')
        return out

    clubs = sorted({clname(t["team"]) for g in g1 for t in g["table"]})
    clubgrid = "".join(f'<a class="cglink" href="club/cl2007-{_slug(c)}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div></a>' for c in clubs)

    gh1, ga1 = es_scorers("", 0, 0)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Luzhniki Stadium, Moskva &#183; 21 May 2008</div>
      <div class="fc-line">
        <div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;1</div>
        <div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>
      </div>
      <div class="fc-sub">1&#8211;1 after extra time &#183; Manchester United won 6&#8211;5 on penalties</div>
      <div class="fc-goals"><span>Ronaldo 26&#8242;</span><span>Lampard 45&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Luzhniki Stadium, Moskva &#183; 21 May", "Manchester United", "Chelsea", 1, 1, "", "", *es_scorers("Ronaldo 26; Lampard 45", 1, 1))}
    </div>"""

    facts = [("Clubs", "32 in the group stage"), ("Format", "Eight groups, then straight knockout"),
             ("Opened", "18 September 2007"), ("Final", "21 May 2008 &#183; Moskva"),
             ("Champions", "Manchester United")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 18 September 2007 &#8212; 21 May 2008</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Luzhniki Stadium, Moskva &#183; 21 May 2008</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Manchester United won the 2008 Champions League by beating Chelsea 6&#8211;5 on penalties after a 1&#8211;1 draw in Moscow, Edwin van der Sar saving Nicolas Anelka&#8217;s kick after John Terry had missed his. Cristiano Ronaldo had headed United ahead on 26 minutes and Frank Lampard equalised before half-time. It was United&#8217;s third European Cup, forty years after their first, and the first all-English final.</p>

  {''.join(grp(g, i) for i, g in enumerate(g1, 2))}
  {ties(r16, "Round of 16", 10)}
  {ties(qf, "Quarter-finals", 11)}
  {ties(sf, "Semi-finals", 12)}
  <div class="sec-head" id="clubs"><div class="no">13</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All eight groups with every match, each group table recomputed from its twelve matches and matching the source's own table exactly, the knockouts from the round of 16 to the final with both legs and the aggregate, and the final. Not carried: the qualifying rounds before the group stage, attendances, lineups and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, table and the final's goals from the RSSSF archive of the UEFA Champions League and UEFA Cup 2007/08. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2007/08</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2007/08 — Anno Zero", body, root="../", active="season",
               nav_season="season-2007-08.html", nav_label="Season 2007/08",
               foot_season="Season 2007/08", foot_src=SRC_2007)
    open(os.path.join(OUT, "c", "champions-league-2007-08.html"), "w").write(doc)
    print("cl 2008 built:", len(clubs), "clubs")

def build_cl_2003():
    """UEFA Champions League 2002/03 - Milan at Old Trafford."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2003.json")))
    g1, g2, qf, sf, final = d["g1"], d["g2"], d["qf"], d["sf"], d["final"]

    def grp(g):
        rows, last_d = "", None
        for i, m in enumerate(g["matches"], 1):
            if m["d"] != last_d:
                rows += f'<div class="md-div"><span>{m["d"]}</span></div>'
                last_d = m["d"]
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as_"], m["hht"], m["aht"], gh, ga)
        trows, h2h = "", []
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            note = (t.get("note") or "").strip()
            tag = ""
            if note and note[0].isdigit():
                h2h.append(f'{esc(t["team"])} {esc(note)}')
                tag = '<span class="pm-ven">level on points</span>'
            elif note:
                tag = f'<span class="pm-ven">{esc(note)}</span>'
            trows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cnm">{crest(t["team"], root="../")}'
                      f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                      f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td>'
                      f'<td class="l">{tag}</td></tr>')
        tbl = ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
               '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th><th class="l"></th></tr></thead><tbody>'
               + trows + '</tbody></table>')
        if h2h:
            tbl += ('<div class="tbl-note">Level on points, separated by the head-to-head record the source gives '
                    '(played, won, drawn, lost, goals, points): ' + " &#183; ".join(h2h) + '</div>')
        return (f'<div class="grp"><div class="grp-head"><h3>Group {g["name"]}</h3><div class="fill"></div>'
                f'<div class="meta">{len(g["matches"])} matches</div></div>{tbl}'
                f'<details class="rnd"><summary><span class="rn">The six matchdays</span><span class="rd">every result</span>'
                f'<span class="rc">{len(g["matches"])} matches</span></summary><div class="gw-body">{rows}</div></details></div>')

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x)
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    def two_legged(rows, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(rows, 1):
            h, a = clname(m["h"]), clname(m["a"])
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            agg = re.sub(r"[a-z*]", "", m["agg"])
            extra = ""
            if m["agg"].endswith("y"): extra = " &#183; second leg a day later than scheduled"
            if m["agg"].endswith("x"): extra = " &#183; second leg a day earlier than scheduled"
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(h)} v {esc(a)}</div><div class="ko-agg">{agg} on aggregate{extra}</div></div>'
                    + cl_row(1, "first leg", h, a, x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", a, h, y2, x2, "", "", gh2, ga2) + '</div>')
        return out

    def qual_round(r):
        out = f'<div class="ko-div">{esc(r["name"])} &#183; {len(r["ties"])} ties</div>'
        for i, m in enumerate(r["ties"], 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            agg = re.sub(r"[a-z*]", "", m["agg"]) if m["agg"] else ""
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2) if m["l2"] else ([], [])
            body = cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
            if m["l2"]:
                body += cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2)
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} v {esc(m["a"])}</div><div class="ko-agg">{agg} on aggregate</div></div>'
                    + body + '</div>')
        return out

    clubs = set()
    for g in g1:
        for t in g["table"]:
            clubs.add(clname(t["team"]))
    clubs = sorted(clubs)
    clubgrid = "".join(f'<a class="cglink" href="club/cl2002-{_slug(c)}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div></a>' for c in clubs)

    gh1, ga1 = es_scorers("", 0, 0)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Old Trafford, Manchester &#183; 28 May 2003</div>
      <div class="fc-line">
        <div class="fc-t"><span>Juventus</span>{crest("Juventus", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;0</div>
        <div class="fc-t">{crest("Milan AC", root="../", cls="fc-cr")}<span>Milan</span></div>
      </div>
      <div class="fc-sub">Milan won 3&#8211;2 on penalties after extra time</div>
      <div class="fc-goals"><span>No goals in 120 minutes</span><span>Juventus missed Trezeguet, Zalayeta and Montero; Milan missed Seedorf and Kaladze</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Old Trafford, Manchester &#183; 28 May", "Juventus", "Milan AC", 0, 0, "", "", gh1, ga1)}
    </div>"""

    g1html = "".join(grp(g) for g in g1)
    g2html = "".join(grp(g) for g in g2)
    qualhtml = "".join(qual_round(r) for r in d["qual"])

    facts = [("Clubs", "32 in the group stage"), ("Format", "Two group stages, then knockout"),
             ("Opened", "17 September 2002"), ("Final", "28 May 2003 &#183; Old Trafford"),
             ("Champions", "Milan")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2002-03.html">Season 2002/03</a> <span>/</span> <a href="../season-2002-03.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs &#183; two group stages &#183; 13 knockout matches &#183; 17 September 2002 — 28 May 2003</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Old Trafford, Manchester &#183; 28 May 2003</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">The first European Cup final between two Italian clubs finished goalless after 120 minutes at Old Trafford, and Milan won the shoot-out 3&#8211;2, Andriy Shevchenko scoring the last penalty after Juventus had missed three of their four. Milan had beaten Ajax 3&#8211;2 in the quarter-final, then Internazionale on away goals in the semi-final, the derby 1&#8211;1 on aggregate with Shevchenko scoring at San Siro. Juventus put out Real Madrid 4&#8211;3 in the other semi-final.</p>

  <div class="sec-head" id="clubs"><div class="no">02</div><h2>The 32 clubs</h2><div class="fill"></div>
    <div class="meta">Group stage entrants</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="sec-head" id="group1"><div class="no">03</div><h2>The first group stage</h2><div class="fill"></div>
    <div class="meta">8 groups &#183; 96 matches</div></div>
  <p class="lede">Eight groups of four, home and away. The top two went through to the second group stage and the third-placed teams dropped into the UEFA Cup. Maccabi Haifa played all their home matches in Lefkosia (Nicosia), as the source notes; its home matches are marked x.</p>
  {g1html}

  <div class="sec-head" id="group2"><div class="no">04</div><h2>The second group stage</h2><div class="fill"></div>
    <div class="meta">4 groups &#183; 48 matches</div></div>
  <p class="lede">The sixteen survivors were drawn into four new groups of four. The top two in each went to the quarter-finals: Barcelona, Internazionale, Milan, Real Madrid, Manchester United, Juventus, Ajax and Valencia.</p>
  {g2html}

  <div class="sec-head" id="knockout"><div class="no">05</div><h2>The knockout rounds</h2><div class="fill"></div>
    <div class="meta">Quarter-finals &#183; semi-finals</div></div>
  {two_legged(qf, 'Quarter-finals')}
  {two_legged(sf, 'Semi-finals')}

  <div class="sec-head" id="qualifying"><div class="no">06</div><h2>Qualifying</h2><div class="fill"></div>
    <div class="meta">3 phases &#183; 40 ties &#183; July and August 2001</div></div>
  {qualhtml}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All 96 first-stage matches, all 48 second-stage matches, both legs of every quarter-final and semi-final, the final, and all 40 qualifying ties &#8212; each with its half-time score where the source gives one, its scorers, and the group table as the source prints it. Every group table on this page was recomputed from that group's twelve matches and agrees with the source's own table exactly. Not carried: lineups (except the final, which the source prints in full), attendances except the final, and minutes played. Internazionale&#8211;Valencia in the quarter-final and Milan&#8211;Internazionale in the semi-final were both level on aggregate and decided on away goals; the page says so rather than calling them draws.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, half-time score, goalscorer and group table from the RSSSF archive of the UEFA Champions League and UEFA Cup 2002/03. Single source for the results; the group tables are checked against the matches themselves as described above. Club crests are current badges from each club's Wikipedia entry, not the 2002/03 versions.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2002/03</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2002-03.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2002/03 — Anno Zero", body, root="../", active="season",
               nav_season="season-2002-03.html", nav_label="Season 2002/03",
               foot_season="Season 2002/03", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "champions-league-2002-03.html"), "w").write(doc)
    print("cl 2003 built:", len(clubs), "clubs,", len(g1), "+", len(g2), "groups")


def build_caf_2002():
    """CAF Champions League 2002 - Zamalek's fifth title."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2002.json")))

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def grp(g, no):
        ms = ""
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            extra = f' <span class="pm-ven">({esc(m["venue"])})</span>' if m.get("venue") else ""
            ms += cl_row(i, m["date"] + extra, m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                f'<div class="tbl-wrap">{gtbl(g)}</div>'
                f'<div class="ko-div">Matches</div>{ms}')

    def two_legged(ties, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, 1):
            l1, l2 = m["l1"], m["l2"]
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            if not l2:
                body = _legrow("only leg", m["h"], m["a"], l1[0], l1[2])
            else:
                body = (_legrow("first leg", m["h"], m["a"], l1[0], l1[2])
                        + _legrow("second leg", m["a"], m["h"], l2[0], l2[2]))
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} v {esc(m["a"])}</div>'
                    f'<div class="ko-agg">{esc(m["agg"])} on aggregate{note}</div></div>'
                    + body + '</div>')
        return out

    f = d["final"]
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; Casablanca and Cairo</div>
      <div class="fc-line">
        <div class="fc-t"><span>{esc(f["h"])}</span>{crest(f["h"], root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;1</div>
        <div class="fc-t">{crest(f["a"], root="../", cls="fc-cr")}<span>{esc(f["a"])}</span></div>
      </div>
      <div class="fc-sub">Zamalek won 1&#8211;0 on aggregate &#183; 30 November and 13 December 2002</div>
      <div class="fc-goals"><span>First leg 0&#8211;0 &#183; 60,000 &#183; Falla N'Doye</span><span>Second leg: Tamer Abdel Hamid 45+4&#8242; &#183; 67,310 &#183; Al-Shelmani</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "First leg &#183; Stade Mohamed V, Casablanca &#183; 30 Nov", f["h"], f["a"], 0, 0, "", "", *es_scorers("", 0, 0))}
      {cl_row(2, "Second leg &#183; Cairo International Stadium &#183; 13 Dec", f["a"], f["h"], 1, 0, "", "", *es_scorers("Tamer Abdel Hamid 45+4", 1, 0))}
    </div>"""

    groups_html = "".join(grp(g, i) for i, g in enumerate(d["groups"], 2))
    semis_html = two_legged(d["semis"], "Semi-finals")
    qual_html = "".join(two_legged(r["ties"], r["name"] + " &#183; " + str(len(r["ties"])) + " ties") for r in d["qual"])

    clubs = set()
    for r in d["qual"]:
        for t in r["ties"]:
            clubs.add(t["h"]); clubs.add(t["a"])
    for g in d["groups"]:
        for t in g["table"]:
            clubs.add(t["team"])
    for t in d["semis"]:
        clubs.add(t["h"]); clubs.add(t["a"])
    clubs = sorted(clubs)
    clubgrid = "".join(f'<div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div>' for c in clubs)

    srows = ""
    for i, (goals, who) in enumerate(d["topscorers"], 1):
        m = re.match(r"^(.*?) \((.*)\)$", who)
        nm, club = (m.group(1), m.group(2)) if m else (who, "")
        srows += (f'<div class="scorer-row"><div class="n">{i}</div>'
                  f'<div><div class="p">{esc(nm)}</div><div class="c">{esc(club)}</div></div>'
                  f'<div class="g">{goals}</div></div>')

    facts = [("Clubs", str(len(clubs))), ("Format", "Two-legged rounds, then two groups of four"),
             ("Champion", "Zamalek"), ("Final", "0&#8211;0 and 1&#8211;0 v Raja Casablanca"),
             ("Egypt", "Zamalek champions, Al Ahly in the group stage")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2001-02.html">Season 2001/02</a> <span>/</span> <a href="../season-2001-02.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>CAF Champions<br>League</h1>
  <div class="comp-sub">Two-legged rounds, two groups of four, then a two-legged final &#183; 2002 calendar year</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Casablanca &#183; 30 November 2002 &#183; Cairo &#183; 13 December 2002</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Zamalek won their fifth African title in December 2002, and they won it without conceding in either leg of the final: a goalless night in Casablanca, then Tamer Abdel Hamid's goal four minutes into first-half stoppage time in Cairo in front of 67,310. Hossam Hassan had carried them there with two goals in the semi-final second leg against TP Mazembe, the first from the penalty spot after four minutes.</p>

  {groups_html}
  <div class="sec-head" id="semis"><div class="no">04</div><h2>Semi-finals</h2><div class="fill"></div><div class="meta">2 ties</div></div>
  {semis_html}
  <div class="sec-head" id="qual"><div class="no">05</div><h2>The rounds before the groups</h2><div class="fill"></div>
    <div class="meta">33 ties &#183; February to April 2002</div></div>
  {qual_html}
  <div class="sec-head" id="clubs"><div class="no">06</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>
  <div class="sec-head" id="scorers"><div class="no">07</div><h2>The scorers</h2><div class="fill"></div>
    <div class="meta">As the source gives them</div></div>
  <div class="scorers">{srows}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie of the competition with both legs and the aggregate, all 24 group matches with dates, and both group tables &#8212; each table recomputed from the 12 matches and matching the source's own table exactly. Scorers come from the Egyptian archive, which carries them for the Zamalek and Al Ahly matches only; the other group matches have no scorer list in either source, so their rows say so rather than showing an empty line. One tie disagrees with itself in the source: Red Star&#8211;Simba SC prints legs of 0&#8211;1 and 0&#8211;3 but an aggregate of 1&#8211;3. Both are shown as printed. No verified video of the final was found, so no watch link is published here; a link goes in only after it is opened and checked.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, table and the final's attendances and referees from the RSSSF archive of the African club competitions 2002. Scorers for the Zamalek and Al Ahly matches, and the topscorer list, cross-checked against Dr Tarek Said's Egyptian clubs in African competitions 2002 (zamalek-eg.net) and the BBC's 2002 Champions League index. The group tables were recomputed from the matches and agree.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2001/02</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2001-02.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2002 — Anno Zero", body, root="../", active="season",
               nav_season="season-2001-02.html", nav_label="Season 2001/02",
               foot_season=FOOT_2001, foot_src=SRC_2001)
    open(os.path.join(OUT, "c", "caf-champions-league-2002.html"), "w").write(doc)
    print("caf 2002 built:", len(clubs), "clubs")


def build_caf_2003():
    """CAF Champions League 2003 - Enyimba, the first Nigerian winners."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2003.json")))

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def grp(g, no):
        ms = ""
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            extra = f' <span class="pm-ven">({esc(m["venue"])})</span>' if m.get("venue") else ""
            ms += cl_row(i, m["date"] + extra, m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                f'<div class="tbl-wrap">{gtbl(g)}</div>'
                f'<div class="ko-div">Matches</div>{ms}')

    def two_legged(ties, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, 1):
            l1, l2 = m["l1"], m["l2"]
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            if not l2:
                body = _legrow("only leg", m["h"], m["a"], l1[0], l1[2])
            else:
                body = (_legrow("first leg", m["h"], m["a"], l1[0], l1[2])
                        + _legrow("second leg", m["a"], m["h"], l2[0], l2[2]))
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} v {esc(m["a"])}</div>'
                    f'<div class="ko-agg">{esc(m["agg"])} on aggregate{note}</div></div>'
                    + body + '</div>')
        return out

    f = d["final"]
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; Aba and Ismailia</div>
      <div class="fc-line">
        <div class="fc-t"><span>Enyimba</span>{crest("Enyimba", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Ismaily", root="../", cls="fc-cr")}<span>Ismaily</span></div>
      </div>
      <div class="fc-sub">Enyimba won 2&#8211;1 on aggregate &#183; 30 November and 12 December 2003</div>
      <div class="fc-goals"><span>First leg: Nwanna Emeka 28&#8242;, Anumunu Ndidi 49&#8242;</span><span>Second leg: Abd Rabbou Hosni 27&#8242; pen</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "First leg &#183; Aba &#183; 30 Nov", "Enyimba", "Ismaily", 2, 0, "", "", *es_scorers("Nwanna Emeka 28, Anumunu Ndidi 49", 2, 0))}
      {cl_row(2, "Second leg &#183; Ismailia &#183; 12 Dec", "Ismaily", "Enyimba", 1, 0, "", "", *es_scorers("Abd Rabbou Hosni 27pen", 1, 0))}
    </div>"""

    groups_html = "".join(grp(g, i) for i, g in enumerate(d["groups"], 2))
    semis_html = two_legged(d["semis"], "Semi-finals")
    qual_html = "".join(two_legged(r["ties"], r["name"] + " &#183; " + str(len(r["ties"])) + " ties") for r in d["qual"])

    clubs = set()
    for r in d["qual"]:
        for t in r["ties"]:
            clubs.add(t["h"]); clubs.add(t["a"])
    for g in d["groups"]:
        for t in g["table"]:
            clubs.add(t["team"])
    for t in d["semis"]:
        clubs.add(t["h"]); clubs.add(t["a"])
    clubs = sorted(clubs)
    clubgrid = "".join(f'<div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div>' for c in clubs)

    srows = ""
    for i, (goals, who) in enumerate(d.get("topscorers", []), 1):
        m = re.match(r"^(.*?) \((.*)\)$", who)
        nm, club = (m.group(1), m.group(2)) if m else (who, "")
        srows += (f'<div class="scorer-row"><div class="n">{i}</div>'
                  f'<div><div class="p">{esc(nm)}</div><div class="c">{esc(club)}</div></div>'
                  f'<div class="g">{goals}</div></div>')

    facts = [("Clubs", str(len(clubs))), ("Format", "Two-legged rounds, then two groups of four"),
             ("Champion", "Enyimba"), ("Final", "2&#8211;0 and 0&#8211;1 v Ismaily"),
             ("Egypt", "Ismaily reached the final")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2002-03.html">Season 2002/03</a> <span>/</span> <a href="../season-2002-03.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>CAF Champions<br>League</h1>
  <div class="comp-sub">Two-legged rounds, two groups of four, then a two-legged final &#183; 2003 calendar year</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Aba &#183; 30 November 2003 &#183; Ismailia &#183; 12 December 2003</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Enyimba became the first Nigerian club to win the African Champions League, beating Ismaily 2&#8211;1 over two legs: Nwanna Emeka and Anumunu Ndidi scored in Aba on 30 November, and although Abd Rabbou Hosni's penalty won the second leg in Ismailia, it was not enough. Ismaily then protested that Enyimba had fielded Ahmed Garba, who they said was registered with Kano Pillars; the source records that CAF rejected the protest on 7 June 2004, months after the final.</p>

  {groups_html}
  <div class="sec-head" id="semis"><div class="no">04</div><h2>Semi-finals</h2><div class="fill"></div><div class="meta">2 ties</div></div>
  {semis_html}
  <div class="sec-head" id="qual"><div class="no">05</div><h2>The rounds before the groups</h2><div class="fill"></div>
    <div class="meta">33 ties &#183; February to April 2002</div></div>
  {qual_html}
  <div class="sec-head" id="clubs"><div class="no">06</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>
<div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie the source prints, with both legs and the aggregate, all 24 group matches with dates and scorers, and both group tables &#8212; each table recomputed from its 12 matches and matching the source's own table exactly. The source lists nine ties in the preliminary round, sixteen in the first round and eight in the second; the page carries exactly those. Not carried: attendances, lineups, and video &#8212; no verified footage of either leg of this final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and both group tables from the RSSSF archive of the African club competitions 2003, prepared by Karel Stokkermans. Single source &#8212; not cross-checked match by match against a second archive. The Ismaily protest over Ahmed Garba's registration is reported as the source records it, including its own note that CAF's stated ground for rejection rests on a date the source says is wrong.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2002/03</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2002-03.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2003 — Anno Zero", body, root="../", active="season",
               nav_season="season-2002-03.html", nav_label="Season 2002/03",
               foot_season="Season 2002/03", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "caf-champions-league-2002-03.html"), "w").write(doc)
    print("caf 2003 built:", len(clubs), "clubs")


def build_caf_2004():
    """CAF Champions League 2004 - Enyimba retain it on penalties."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2004.json")))

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def grp(g, no):
        ms = ""
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            extra = f' <span class="pm-ven">({esc(m["venue"])})</span>' if m.get("venue") else ""
            ms += cl_row(i, m["date"] + extra, m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                f'<div class="tbl-wrap">{gtbl(g)}</div>'
                f'<div class="ko-div">Matches</div>{ms}')

    def two_legged(ties, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, 1):
            l1, l2 = m["l1"], m["l2"]
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            if not l2:
                body = _legrow("only leg", m["h"], m["a"], l1[0], l1[2])
            else:
                body = (_legrow("first leg", m["h"], m["a"], l1[0], l1[2])
                        + _legrow("second leg", m["a"], m["h"], l2[0], l2[2]))
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} v {esc(m["a"])}</div>'
                    f'<div class="ko-agg">{esc(m["agg"])} on aggregate{note}</div></div>'
                    + body + '</div>')
        return out

    f = d["final"]
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; Sousse and Abuja</div>
      <div class="fc-line">
        <div class="fc-t"><span>Etoile du Sahel</span>{crest("Etoile du Sahel", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;3</div>
        <div class="fc-t">{crest("Enyimba", root="../", cls="fc-cr")}<span>Enyimba</span></div>
      </div>
      <div class="fc-sub">3&#8211;3 on aggregate &#183; Enyimba won 5&#8211;3 on penalties &#183; 4 and 12 December 2004</div>
      <div class="fc-goals"><span>First leg: Mhadhebi 44&#8242; pen, Traore 53&#8242;</span><span>Second leg: Enyeama 43&#8242; pen, Ogunbiyi 53&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "First leg &#183; Sousse &#183; 4 Dec", "Etoile du Sahel", "Enyimba", 2, 1, "", "", *es_scorers("Imed Mhadhebi 44pen, Kandia Traore 53", 2, 1))}
      {cl_row(2, "Second leg &#183; Abuja &#183; 12 Dec", "Enyimba", "Etoile du Sahel", 2, 1, "", "", *es_scorers("Vincent Enyeama 43pen, Mouri Ogunbiyi 53", 2, 1))}
    </div>"""

    groups_html = "".join(grp(g, i) for i, g in enumerate(d["groups"], 2))
    semis_html = two_legged(d["semis"], "Semi-finals")
    qual_html = "".join(two_legged(r["ties"], r["name"] + " &#183; " + str(len(r["ties"])) + " ties") for r in d["qual"])

    clubs = set()
    for r in d["qual"]:
        for t in r["ties"]:
            clubs.add(t["h"]); clubs.add(t["a"])
    for g in d["groups"]:
        for t in g["table"]:
            clubs.add(t["team"])
    for t in d["semis"]:
        clubs.add(t["h"]); clubs.add(t["a"])
    clubs = sorted(clubs)
    clubgrid = "".join(f'<div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div>' for c in clubs)

    srows = ""
    for i, (goals, who) in enumerate(d.get("topscorers", []), 1):
        m = re.match(r"^(.*?) \((.*)\)$", who)
        nm, club = (m.group(1), m.group(2)) if m else (who, "")
        srows += (f'<div class="scorer-row"><div class="n">{i}</div>'
                  f'<div><div class="p">{esc(nm)}</div><div class="c">{esc(club)}</div></div>'
                  f'<div class="g">{goals}</div></div>')

    facts = [("Clubs", str(len(clubs))), ("Format", "Two-legged rounds, then two groups of four"),
             ("Champion", "Enyimba"), ("Final", "3&#8211;3 v Etoile du Sahel, 5&#8211;3 on penalties"),
             ("Egypt", "No Egyptian club in the group stage")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2003-04.html">Season 2003/04</a> <span>/</span> <a href="../season-2003-04.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>CAF Champions<br>League</h1>
  <div class="comp-sub">Two-legged rounds, two groups of four, then a two-legged final &#183; 2004 calendar year</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Sousse &#183; 4 December 2004 &#183; Abuja &#183; 12 December 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Enyimba kept the African Champions League, and they kept it on penalties: Etoile du Sahel won the first leg in Sousse 2&#8211;1, Enyimba won the second in Abuja by the same score with a penalty from the goalkeeper Vincent Enyeama among the goals, and the shoot-out went 5&#8211;3. The source notes that the second leg was played in Abuja rather than Aba. Enyimba had beaten Esperance of Tunis on penalties in the semi-final.</p>

  {groups_html}
  <div class="sec-head" id="semis"><div class="no">04</div><h2>Semi-finals</h2><div class="fill"></div><div class="meta">2 ties</div></div>
  {semis_html}
  <div class="sec-head" id="qual"><div class="no">05</div><h2>The rounds before the groups</h2><div class="fill"></div>
    <div class="meta">33 ties &#183; February to April 2002</div></div>
  {qual_html}
  <div class="sec-head" id="clubs"><div class="no">06</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>
<div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie the source prints, with both legs and the aggregate, all 24 group matches with dates and scorers, and both group tables &#8212; each table recomputed from its 12 matches and matching the source's own table exactly. This season's file prints the preliminary round, forty ties, and then the group stage; the rounds between them are not in it, so they are not here either. Not carried: attendances, lineups, and video &#8212; no verified footage of either leg of this final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and both group tables from the RSSSF archive of the African club competitions 2004. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2003/04</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2003-04.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2004 — Anno Zero", body, root="../", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "caf-champions-league-2003-04.html"), "w").write(doc)
    print("caf 2004 built:", len(clubs), "clubs")


def build_caf_super_cup():
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>CAF<br>Super Cup</h1>
  <div class="comp-sub">One match &#183; Cairo &#183; 15 March 2002</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Champion</div><div class="v">Al Ahly</div></div>
    <div class="fact"><div class="k">Score</div><div class="v">4&#8211;1</div></div>
    <div class="fact"><div class="k">Opponent</div><div class="v">Kaizer Chiefs</div></div>
    <div class="fact"><div class="k">Attendance</div><div class="v">80,000</div></div>
    <div class="fact"><div class="k">Referee</div><div class="v">Shelmani (Libya)</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The match</h2><div class="fill"></div>
    <div class="meta">Cairo &#183; 15 March 2002</div></div>
  <div class="final-card">
    <div class="fc-k">CAF Super Cup &#183; Cairo &#183; 15 March 2002 &#183; att. 80,000</div>
    <div class="fc-line">
      <div class="fc-t"><span>Al Ahly</span>{crest("Al Ahly", root="../", cls="fc-cr")}</div>
      <div class="fc-sc">4&#8211;1</div>
      <div class="fc-t">{crest("Kaizer Chiefs", root="../", cls="fc-cr")}<span>Kaizer Chiefs</span></div>
    </div>
    <div class="fc-sub">Played in March 2002 between the 2001 Champions League and Cup Winners' Cup winners</div>
    <div class="fc-goals"><span>Bebo 7&#8242;, Ghaly 30&#8242;, El-Hadary 65&#8242;, Abdelhafiz 69&#8242;</span><span>Nzama 20&#8242;</span></div>
  </div>
  <p class="lede" style="margin-top:26px">Al Ahly beat Kaizer Chiefs 4&#8211;1 in Cairo, four different scorers, in the Super Cup that opened the 2002 African season &#8212; a tie that belongs to the 2000/01 season page because the two clubs won their continental titles in 2001.</p>
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>One match, and it is here with its scorers, attendance and referee. Not carried: lineups beyond the source's list, and video &#8212; no checked footage of this match exists. The source gives the competition as a single final, so there are no rounds to show.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Score, scorers, attendance and referee from the RSSSF archive of the 2001 African club competitions.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Super Cup 2001 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "caf-super-cup.html"), "w").write(doc)
    print("caf super cup built")


def build_copa_del_rey():
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2001.json")))
    def matches(ms):
        out = ""
        for i, m in enumerate(ms, 1):
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            label = m["date"] or ""
            if m["note"]:
                label = (label + " &#183; " if label else "") + esc(m["note"])
            out += cl_row(i, label, m["h"], m["a"], hs, as_, "", "", gh, ga)
        return out
    def ties(ts, no):
        out = ""
        for i, t in enumerate(ts, 1):
            h, a = t["h"], t["a"]
            l1h, l1a = t["l1"].split("-"); l2h, l2a = t["l2"].split("-")
            hg = int(l1h) + int(l2a); ag = int(l1a) + int(l2h)
            note = f' &#183; {esc(t["note"])}' if t.get("note") and "aggregate" not in t["note"] else ""
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(h)} v {esc(a)}</div>'
                    f'<div class="ko-agg">{hg}&#8211;{ag} on aggregate{note}</div></div>'
                    + _legrow("first leg", h, a, l1h, l1a)
                    + _legrow("second leg", a, h, l2h, l2a)
                    + '</div>')
        return out
    parts = ""
    total = 0
    for no, r in enumerate(d[:-1], 2):
        n_t, n_m = len(r["ties"]), len(r["matches"])
        total += n_t * 2 + n_m
        meta_txt = f'{n_t} ties' if n_t else f'{n_m} matches'
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{r["name"]}</h2>'
                  f'<div class="fill"></div><div class="meta">{meta_txt}</div></div>')
        parts += ties(r["ties"], no) if n_t else matches(r["matches"])
    fin = d[-1]["matches"][0]
    total += 1
    fgh, fga = es_scorers(fin["sc"], "3", "1")
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Seville &#183; 30 June 2001</div>
      <div class="fc-line">
        <div class="fc-t"><span>Real Zaragoza</span>{crest("Real Zaragoza", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;1</div>
        <div class="fc-t">{crest("Celta de Vigo", root="../", cls="fc-cr")}<span>Celta de Vigo</span></div>
      </div>
      <div class="fc-sub">Zaragoza's third Copa del Rey in eight years</div>
      <div class="fc-goals"><span>Aguado 24&#8242;, Jamelli 38&#8242; pen, Yordi 90&#8242;</span><span>Mostovoi 6&#8242;</span></div>
    </div>"""
    clubs = set()
    for r in d:
        for t in r["ties"]: clubs.add(t["h"]); clubs.add(t["a"])
        for m in r["matches"]: clubs.add(m["h"]); clubs.add(m["a"])
    clubs = sorted(c for c in clubs if c)
    facts = [("Clubs", str(len(clubs))), ("Matches", str(total)), ("Rounds", "Seven, from the preliminary round"),
             ("Winner", "Real Zaragoza"), ("Final", "3&#8211;1 v Celta de Vigo")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">{total} matches &#183; August 2000 &#8212; June 2001</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Seville &#183; 30 June 2001</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Zaragoza went ahead through Aguado and Jamelli, Mostovoi pulled one back for Celta, and Yordi settled it in the ninetieth minute. It was the club's second Copa in eight seasons and it came in a year they were also fighting relegation.</p>
  {parts}
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie and match from the preliminary round to the final, with dates, aggregates and the source's notes on extra time and penalties. Scorers appear where the source gives them; the early rounds list scores only, and those rows say the scorers are not in the source. Not carried: lineups, attendances except where the source states them, and video, since nothing has been checked yet.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and scorer from the RSSSF archive of the Spanish cups of 2000/01. Single source &#8212; not yet cross-checked against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2000/01 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "copa-del-rey.html"), "w").write(doc)
    print("copa built:", len(clubs), "clubs,", total, "matches")


def build_copa_2005():
    """Copa del Rey 2004/05 - Betis beat Osasuna in extra time in Madrid."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2005.json")))
    titles = {"Preliminary Round": "Preliminary round", "1/32 Finals": "Last 64",
              "Round 3": "Last 32", "Round 4": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals", "Final": "Final"}
    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles or r["name"] == "Final":
            continue
        ts = r["ties"]
        if not ts:
            continue
        total += len(ts)
        out = ""
        for i, t in enumerate(ts, 1):
            def sc(v):
                mm = re.fullmatch(r"(\d+)-(\d+)", v or "")
                return (int(mm.group(1)), int(mm.group(2))) if mm else None
            x1, x2 = sc(t["l1"]), sc(t["l2"])
            note = f' &#183; {esc(t["note"])}' if t["note"] else ""
            if x1 and x2:
                agg = f"{x1[0]+x2[0]}-{x1[1]+x2[1]}"
                gh1, ga1 = es_scorers(t["sc1"], x1[0], x1[1])
                gh2, ga2 = es_scorers(t["sc2"], x2[1], x2[0])
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg" + (" &#183; " + t["date"] if t["date"] else ""), t["h"], t["a"], x1[0], x1[1], "", "", gh1, ga1)
                        + cl_row(2, "second leg", t["a"], t["h"], x2[1], x2[0], "", "", gh2, ga2) + '</div>')
            elif x1:
                gh, ga = es_scorers(t["sc1"], x1[0], x1[1])
                out += cl_row(i, (t["date"] or "") + note, t["h"], t["a"], x1[0], x1[1], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ts)} ties</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Estadio Vicente Calder&#243;n, Madrid &#183; 11 June 2005</div>
      <div class="fc-line">
        <div class="fc-t"><span>Real Betis</span>{crest("Real Betis", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Osasuna", root="../", cls="fc-cr")}<span>Osasuna</span></div>
      </div>
      <div class="fc-sub">After extra time &#183; Betis&#8217;s second Copa del Rey, 28 years after the first</div>
      <div class="fc-goals"><span>Ricardo Oliveira 75&#8242;, Dani 115&#8242;</span><span>John Aloisi 84&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Vicente Calder&#243;n, Madrid &#183; 11 Jun", "Real Betis", "Osasuna", 2, 1, "", "", *es_scorers("Ricardo Oliveira 75, Dani 115; John Aloisi 84", 2, 1))}
    </div>"""

    facts = [("Winner", "Real Betis"), ("Final", "2&#8211;1 v Osasuna, after extra time"),
             ("Final venue", "Estadio Vicente Calder&#243;n, Madrid"), ("Final date", "11 June 2005"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">{total} ties &#183; preliminary round to the final &#183; September 2004 &#8212; 11 June 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Estadio Santiago Bernab&#233;u, Madrid &#183; 23 June 2007</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Real Betis won the 2005 Copa del Rey in extra time at the Vicente Calder&#243;n, Ricardo Oliveira opening the scoring on 75 minutes, John Aloisi equalising for Osasuna, and Dani heading the winner in the 115th. It was Betis&#8217;s second Copa, 28 years after the first, and it came in a season in which they also finished fourth in La Liga to reach the Champions League. The final was played in Madrid because the Spanish federation had moved it away from a fixed venue.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, with both legs and the aggregate where the source gives two legs, and the scorers as printed. The early rounds were single matches; the quarter-finals and semi-finals were two-legged. The division code the source prints beside each smaller club is kept in the name. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2005 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final&#8217;s venue from the RSSSF archive of the 2004/05 Spanish season. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2004/05 — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "c", "copa-del-rey-2004-05.html"), "w").write(doc)
    print("copa 2005 built:", total, "ties")


def build_copa_2006():
    """Copa del Rey 2005/06 - Espanyol beat Zaragoza in Madrid."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2006.json")))
    titles = {"Preliminary Round": "Preliminary round", "Round 1": "Round 1", "Round 2": "Round 2",
              "Round 3": "Round 3", "Round 4": "Round 4", "1/8 Finals": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals", "Final": "Final"}
    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles or r["name"] == "Final":
            continue
        ts = r["ties"]
        if not ts:
            continue
        total += len(ts)
        out = ""
        for i, t in enumerate(ts, 1):
            def sc(v):
                mm = re.fullmatch(r"(\d+)-(\d+)", v or "")
                return (int(mm.group(1)), int(mm.group(2))) if mm else None
            x1, x2 = sc(t["l1"]), sc(t["l2"])
            note = f' &#183; {esc(t.get("note", ""))}' if t.get("note", "") else ""
            if x1 and x2:
                agg = f"{x1[0]+x2[0]}-{x1[1]+x2[1]}"
                gh1, ga1 = es_scorers(t.get("sc1", ""), x1[0], x1[1])
                gh2, ga2 = es_scorers(t.get("sc2", ""), x2[1], x2[0])
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg" + (" &#183; " + t.get("date", "") if t.get("date", "") else ""), t["h"], t["a"], x1[0], x1[1], "", "", gh1, ga1)
                        + cl_row(2, "second leg", t["a"], t["h"], x2[1], x2[0], "", "", gh2, ga2) + '</div>')
            elif x1:
                gh, ga = es_scorers(t.get("sc1", ""), x1[0], x1[1])
                out += cl_row(i, (t.get("date", "") or "") + note, t["h"], t["a"], x1[0], x1[1], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ts)} ties</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Estadio Santiago Bernab&#233;u, Madrid &#183; 12 April 2006 &#183; 78,500</div>
      <div class="fc-line">
        <div class="fc-t"><span>Espanyol</span>{crest("Espanyol", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">4&#8211;1</div>
        <div class="fc-t">{crest("Real Zaragoza", root="../", cls="fc-cr")}<span>Real Zaragoza</span></div>
      </div>
      <div class="fc-sub">Espanyol&#8217;s fourth Copa del Rey, and their first since 2000</div>
      <div class="fc-goals"><span>Tamudo 2&#8242;, Luis Garc&#237;a 33&#8242;, 86&#8242;, Coro 71&#8242;</span><span>Ewerthon 28&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Bernab&#233;u, Madrid &#183; 12 Apr &#183; att. 78,500", "Espanyol", "Real Zaragoza", 4, 1, "", "", *es_scorers("Tamudo 2, Luis Garcia 33, 86, Coro 71; Ewerthon 28", 4, 1))}
    </div>"""

    facts = [("Winner", "Espanyol"), ("Final", "4&#8211;1 v Real Zaragoza"),
             ("Final venue", "Estadio Santiago Bernab&#233;u, Madrid"), ("Final date", "12 April 2006"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2005-06.html">Season 2005/06</a> <span>/</span> <a href="../season-2005-06.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">{total} ties &#183; preliminary round to the final &#183; August 2005 &#8212; 12 April 2006</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Vicente Calder&#243;n, Madrid &#183; 11 June 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Espanyol won the 2006 Copa del Rey 4&#8211;1 against Real Zaragoza at the Bernab&#233;u, Ra&#250;l Tamudo scoring after two minutes and Luis Garc&#237;a twice. It was Espanyol&#8217;s fourth Copa. The final was played in Madrid, at Real Madrid&#8217;s ground, rather than at a neutral venue chosen in advance.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, with both legs and the aggregate where the source gives two legs, and the scorers as printed. The early rounds were single matches; the quarter-finals and semi-finals were two-legged. The division code the source prints beside each smaller club is kept in the name. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2006 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final&#8217;s venue from the RSSSF archive of the 2005/06 Spanish season. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2005/06</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2005-06.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2005/06 — Anno Zero", body, root="../", active="season",
               nav_season="season-2005-06.html", nav_label="Season 2005/06",
               foot_season="Season 2005/06", foot_src=SRC_2005)
    open(os.path.join(OUT, "c", "copa-del-rey-2005-06.html"), "w").write(doc)
    print("copa 2006 built:", total, "ties")

def build_copa_2010():
    """Copa del Rey 2009/10 - Sevilla beat Atletico Madrid in Barcelona."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2009-10.json")))
    titles = {"Preliminary Round": "Preliminary round", "Round 1": "First round", "Round 2": "Second round",
              "Primera Eliminatoria": "First round", "Segunda Eliminatoria": "Second round",
              "Tercera Eliminatoria": "Third round", "1/16 Finals": "Last 32", "1/8 Finals": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals", "Final": "Final"}
    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles or r["name"] == "Final":
            continue
        ts = r["ties"]
        if not ts:
            continue
        total += len(ts)
        out = ""
        for i, t in enumerate(ts, 1):
            def sc(v):
                mm = re.fullmatch(r"(\d+)-(\d+)", v or "")
                return (int(mm.group(1)), int(mm.group(2))) if mm else None
            x1, x2 = sc(t["l1"]), sc(t["l2"])
            note = f' &#183; {esc(t.get("note", ""))}' if t.get("note", "") else ""
            if x1 and x2:
                agg = f"{x1[0]+x2[0]}-{x1[1]+x2[1]}"
                gh1, ga1 = es_scorers(t.get("sc1", ""), x1[0], x1[1])
                gh2, ga2 = es_scorers(t.get("sc2", ""), x2[1], x2[0])
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg" + (" &#183; " + t.get("date", "") if t.get("date", "") else ""), t["h"], t["a"], x1[0], x1[1], "", "", gh1, ga1)
                        + cl_row(2, "second leg", t["a"], t["h"], x2[1], x2[0], "", "", gh2, ga2) + '</div>')
            elif x1:
                gh, ga = es_scorers(t.get("sc1", ""), x1[0], x1[1])
                out += cl_row(i, (t.get("date", "") or "") + note, t["h"], t["a"], x1[0], x1[1], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ts)} ties</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Camp Nou, Barcelona &#183; 19 May 2010</div>
      <div class="fc-line">
        <div class="fc-t"><span>Atl&#233;tico Madrid</span>{crest("Atl&#233;tico de Madrid", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;2</div>
        <div class="fc-t">{crest("Sevilla FC", root="../", cls="fc-cr")}<span>Sevilla</span></div>
      </div>
      <div class="fc-sub">2&#8211;0 at the Camp Nou &#183; the source prints no scorers for this final</div>
      <div class="fc-goals"><span></span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Camp Nou, Barcelona &#183; 19 May", "Atl&#233;tico Madrid", "Sevilla FC", 0, 2, "", "", "", "")}
    </div>"""

    facts = [("Winner", "Sevilla FC"), ("Final", "2&#8211;0 v Atl&#233;tico Madrid"),
             ("Final venue", "Camp Nou, Barcelona"), ("Final date", "19 May 2010"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">{total} ties &#183; first round to the final &#183; 22 August 2009 &#8212; 19 May 2010</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Camp Nou, Barcelona &#183; 19 May 2010</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Sevilla won the 2010 Copa del Rey 2&#8211;0 against Atl&#233;tico Madrid at the Camp Nou on 19 May 2010. The source prints the score only, without scorers, so the final&#8217;s goals are not named here. Sevilla had beaten Barcelona over two legs in the last 16 and Getafe 2&#8211;1 on aggregate in the semi-final; Atl&#233;tico had knocked out Racing 6&#8211;3 in theirs.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, with both legs and the aggregate where the source gives two legs, and the scorers as printed. The three elimination rounds were single matches; the last 32, last 16, quarter-finals and semi-finals were two-legged. The division code the source prints beside each smaller club is kept in the name. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2010 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final&#8217;s venue from the RSSSF archive of the 2009/10 Spanish season. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2009/10</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2009/10 — Anno Zero", body, root="../", active="season",
               nav_season="season-2009-10.html", nav_label="Season 2009/10",
               foot_season="Season 2009/10", foot_src=SRC_2009)
    open(os.path.join(OUT, "c", "copa-del-rey-2009-10.html"), "w").write(doc)
    print("copa 2010 built:", total, "ties")

def build_copa_2009():
    """Copa del Rey 2008/09 - Barcelona beat Athletic Club in Valencia."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2008-09.json")))
    titles = {"Preliminary Round": "Preliminary round", "Round 1": "First round", "Round 2": "Second round",
              "First Elimination Round": "First round", "Second Elimination Round": "Second round",
              "Third Elimination Round": "Third round", "Round 3": "Third round", "1/16 Finals": "Last 32", "1/8 Finals": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals", "Final": "Final"}
    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles or r["name"] == "Final":
            continue
        ts = r["ties"]
        if not ts:
            continue
        total += len(ts)
        out = ""
        for i, t in enumerate(ts, 1):
            def sc(v):
                mm = re.fullmatch(r"(\d+)-(\d+)", v or "")
                return (int(mm.group(1)), int(mm.group(2))) if mm else None
            x1, x2 = sc(t["l1"]), sc(t["l2"])
            note = f' &#183; {esc(t.get("note", ""))}' if t.get("note", "") else ""
            if x1 and x2:
                agg = f"{x1[0]+x2[0]}-{x1[1]+x2[1]}"
                gh1, ga1 = es_scorers(t.get("sc1", ""), x1[0], x1[1])
                gh2, ga2 = es_scorers(t.get("sc2", ""), x2[1], x2[0])
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg" + (" &#183; " + t.get("date", "") if t.get("date", "") else ""), t["h"], t["a"], x1[0], x1[1], "", "", gh1, ga1)
                        + cl_row(2, "second leg", t["a"], t["h"], x2[1], x2[0], "", "", gh2, ga2) + '</div>')
            elif x1:
                gh, ga = es_scorers(t.get("sc1", ""), x1[0], x1[1])
                out += cl_row(i, (t.get("date", "") or "") + note, t["h"], t["a"], x1[0], x1[1], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ts)} ties</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Estadio de Mestalla, Valencia &#183; 13 May 2009</div>
      <div class="fc-line">
        <div class="fc-t"><span>Athletic Club</span>{crest("Athletic Club", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;4</div>
        <div class="fc-t">{crest("FC Barcelona", root="../", cls="fc-cr")}<span>Barcelona</span></div>
      </div>
      <div class="fc-sub">4&#8211;1 in Valencia &#183; the source prints no scorers for this final</div>
      <div class="fc-goals"><span></span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Mestalla, Valencia &#183; 13 May", "Athletic Club", "FC Barcelona", 1, 4, "", "", "", "")}
    </div>"""

    facts = [("Winner", "FC Barcelona"), ("Final", "4&#8211;1 v Athletic Club"),
             ("Final venue", "Estadio de Mestalla, Valencia"), ("Final date", "13 May 2009"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">{total} ties &#183; first round to the final &#183; 23 August 2008 &#8212; 13 May 2009</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Estadio de Mestalla, Valencia &#183; 13 May 2009</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Barcelona won the 2009 Copa del Rey 4&#8211;1 against Athletic Club at Mestalla in Valencia on 13 May 2009. The source prints the score only, without scorers, so the final&#8217;s goals are not named here. Barcelona had beaten Espanyol 3&#8211;2 on aggregate in the quarter-final and Mallorca 3&#8211;1 over two legs in the semi-final; Athletic had knocked out Sevilla 4&#8211;2.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, with both legs and the aggregate where the source gives two legs, and the scorers as printed. The three elimination rounds were single matches; the last 32, last 16, quarter-finals and semi-finals were two-legged. The division code the source prints beside each smaller club is kept in the name. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2009 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final&#8217;s venue from the RSSSF archive of the 2008/09 Spanish season. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2008/09</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2008/09 — Anno Zero", body, root="../", active="season",
               nav_season="season-2008-09.html", nav_label="Season 2008/09",
               foot_season="Season 2008/09", foot_src=SRC_2008)
    open(os.path.join(OUT, "c", "copa-del-rey-2008-09.html"), "w").write(doc)
    print("copa 2009 built:", total, "ties")

def build_copa_2008():
    """Copa del Rey 2007/08 - Valencia beat Getafe in Madrid."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2008.json")))
    titles = {"Preliminary Round": "Preliminary round", "Round 1": "Round 1", "Round 2": "Round 2",
              "Round 3": "Round 3", "1/16 Finals": "Last 32", "1/8 Finals": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals", "Final": "Final"}
    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles or r["name"] == "Final":
            continue
        ts = r["ties"]
        if not ts:
            continue
        total += len(ts)
        out = ""
        for i, t in enumerate(ts, 1):
            def sc(v):
                mm = re.fullmatch(r"(\d+)-(\d+)", v or "")
                return (int(mm.group(1)), int(mm.group(2))) if mm else None
            x1, x2 = sc(t["l1"]), sc(t["l2"])
            note = f' &#183; {esc(t.get("note", ""))}' if t.get("note", "") else ""
            if x1 and x2:
                agg = f"{x1[0]+x2[0]}-{x1[1]+x2[1]}"
                gh1, ga1 = es_scorers(t.get("sc1", ""), x1[0], x1[1])
                gh2, ga2 = es_scorers(t.get("sc2", ""), x2[1], x2[0])
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg" + (" &#183; " + t.get("date", "") if t.get("date", "") else ""), t["h"], t["a"], x1[0], x1[1], "", "", gh1, ga1)
                        + cl_row(2, "second leg", t["a"], t["h"], x2[1], x2[0], "", "", gh2, ga2) + '</div>')
            elif x1:
                gh, ga = es_scorers(t.get("sc1", ""), x1[0], x1[1])
                out += cl_row(i, (t.get("date", "") or "") + note, t["h"], t["a"], x1[0], x1[1], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ts)} ties</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Estadio Vicente Calder&#243;n, Madrid &#183; 16 April 2008</div>
      <div class="fc-line">
        <div class="fc-t"><span>Getafe</span>{crest("Getafe", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;3</div>
        <div class="fc-t">{crest("Valencia", root="../", cls="fc-cr")}<span>Valencia</span></div>
      </div>
      <div class="fc-sub">3&#8211;1 in Madrid &#183; the source prints no scorers for this final</div>
      <div class="fc-goals"><span></span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Vicente Calder&#243;n, Madrid &#183; 16 Apr", "Getafe", "Valencia", 1, 3, "", "", "", "")}
    </div>"""

    facts = [("Winner", "Valencia"), ("Final", "3&#8211;1 v Getafe"),
             ("Final venue", "Estadio Vicente Calder&#243;n, Madrid"), ("Final date", "16 April 2008"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">{total} ties &#183; first round to the final &#183; 29 August 2007 &#8212; 16 April 2008</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Estadio Vicente Calder&#243;n, Madrid &#183; 16 April 2008</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Valencia won the 2008 Copa del Rey 3&#8211;1 against Getafe at the Vicente Calder&#243;n on 16 April 2008. The source prints the score only, without scorers, so the final&#8217;s goals are not named here. Two quarter-finals finished level on aggregate &#8212; Getafe 2&#8211;2 Mallorca and Valencia 3&#8211;3 Atl&#233;tico Madrid &#8212; and the source does not say which tie-break it applied; the semi-finals show Getafe and Valencia going through.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, with both legs and the aggregate where the source gives two legs, and the scorers as printed. The first three rounds were single matches; the last 32, last 16, quarter-finals and semi-finals were two-legged. The division code the source prints beside each smaller club is kept in the name. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2008 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final&#8217;s venue from the RSSSF archive of the 2007/08 Spanish season. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2007/08</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2007/08 — Anno Zero", body, root="../", active="season",
               nav_season="season-2007-08.html", nav_label="Season 2007/08",
               foot_season="Season 2007/08", foot_src=SRC_2007)
    open(os.path.join(OUT, "c", "copa-del-rey-2007-08.html"), "w").write(doc)
    print("copa 2008 built:", total, "ties")

def build_copa_2007():
    """Copa del Rey 2006/07 - Sevilla beat Getafe in Madrid."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2007.json")))
    titles = {"Preliminary Round": "Preliminary round", "Round 1": "Round 1", "Round 2": "Round 2",
              "Round 3": "Round 3", "Round 4": "Round 4", "1/8 Finals": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals", "Final": "Final"}
    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles or r["name"] == "Final":
            continue
        ts = r["ties"]
        if not ts:
            continue
        total += len(ts)
        out = ""
        for i, t in enumerate(ts, 1):
            def sc(v):
                mm = re.fullmatch(r"(\d+)-(\d+)", v or "")
                return (int(mm.group(1)), int(mm.group(2))) if mm else None
            x1, x2 = sc(t["l1"]), sc(t["l2"])
            note = f' &#183; {esc(t.get("note", ""))}' if t.get("note", "") else ""
            if x1 and x2:
                agg = f"{x1[0]+x2[0]}-{x1[1]+x2[1]}"
                gh1, ga1 = es_scorers(t.get("sc1", ""), x1[0], x1[1])
                gh2, ga2 = es_scorers(t.get("sc2", ""), x2[1], x2[0])
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg" + (" &#183; " + t.get("date", "") if t.get("date", "") else ""), t["h"], t["a"], x1[0], x1[1], "", "", gh1, ga1)
                        + cl_row(2, "second leg", t["a"], t["h"], x2[1], x2[0], "", "", gh2, ga2) + '</div>')
            elif x1:
                gh, ga = es_scorers(t.get("sc1", ""), x1[0], x1[1])
                out += cl_row(i, (t.get("date", "") or "") + note, t["h"], t["a"], x1[0], x1[1], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ts)} ties</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Estadio Santiago Bernab&#233;u, Madrid &#183; 23 June 2007</div>
      <div class="fc-line">
        <div class="fc-t"><span>Sevilla</span>{crest("Sevilla", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;0</div>
        <div class="fc-t">{crest("Getafe", root="../", cls="fc-cr")}<span>Getafe</span></div>
      </div>
      <div class="fc-sub">Fr&#233;d&#233;ric Kanout&#233; on 11 minutes &#183; Sevilla&#8217;s fourth Copa del Rey</div>
      <div class="fc-goals"><span>Kanout&#233; 11&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Bernab&#233;u, Madrid &#183; 23 Jun", "Sevilla", "Getafe", 1, 0, "", "", *es_scorers("Kanoute 11", 1, 0))}
    </div>"""

    facts = [("Winner", "Sevilla"), ("Final", "1&#8211;0 v Getafe"),
             ("Final venue", "Estadio Santiago Bernab&#233;u, Madrid"), ("Final date", "23 June 2007"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">{total} ties &#183; preliminary round to the final &#183; August 2006 &#8212; 23 June 2007</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Vicente Calder&#243;n, Madrid &#183; 11 June 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Sevilla won the 2007 Copa del Rey 1&#8211;0 against Getafe at the Bernab&#233;u, Fr&#233;d&#233;ric Kanout&#233; scoring on 11 minutes. It was Sevilla&#8217;s fourth Copa and came in the same season they retained the UEFA Cup.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, with both legs and the aggregate where the source gives two legs, and the scorers as printed. The early rounds were single matches; the quarter-finals and semi-finals were two-legged. The division code the source prints beside each smaller club is kept in the name. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2007 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final&#8217;s venue from the RSSSF archive of the 2006/07 Spanish season. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2006/07</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2006/07 — Anno Zero", body, root="../", active="season",
               nav_season="season-2006-07.html", nav_label="Season 2006/07",
               foot_season="Season 2006/07", foot_src=SRC_2006)
    open(os.path.join(OUT, "c", "copa-del-rey-2006-07.html"), "w").write(doc)
    print("copa 2007 built:", total, "ties")
def build_uefa_2005():
    """UEFA Cup 2004/05 - CSKA Moskva beat Sporting in Lisbon, the first Russian winner."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "uefa2005.json")))

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    titles = {"First Qualifying Phase": "First qualifying round", "Second Qualifying Phase": "Second qualifying round",
              "First Round": "First round", "Intermediate Round": "Last 32",
              "1/8 Finals": "Last 16", "Quarter-Finals": "Quarter-finals", "Semi-Finals": "Semi-finals"}
    order = ["First Qualifying Phase", "Second Qualifying Phase", "First Round", "GROUP",
             "Intermediate Round", "1/8 Finals", "Quarter-Finals", "Semi-Finals"]
    by = {r["name"]: r for r in d["rounds"]}
    total = sum(len(r["ties"]) for r in d["rounds"])

    parts, no = "", 2
    for key in order:
        if key == "GROUP":
            out = ""
            for g in d["groups"]:
                rows = "".join(
                    cl_row(i, m["date"], m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                    for i, m in enumerate(g["matches"], 1))
                out += (f'<div class="grp"><div class="grp-head"><h3>{g["name"]}</h3><div class="fill"></div>'
                        f'<div class="meta">{len(g["matches"])} matches</div></div>'
                        + cl_table(g["table"]) + rows + '</div>')
            parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Group phase</h2>'
                      f'<div class="fill"></div><div class="meta">8 groups &#183; one match each &#183; tables recomputed from the results</div></div>{out}')
            no += 1
            continue
        r = by.get(key)
        if not r:
            continue
        ties = r["ties"]
        out = f'<div class="ko-div">{len(ties)} ties</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            if m["l2"]:
                agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                gh2, ga2 = es_scorers(m["sc2"], y2, x2)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                        + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2) + '</div>')
            else:
                agg = re.sub(r"[a-z*]", "", m["agg"] or m["l1"])
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1) + '</div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[key]}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc((r.get("meta") or "").replace("(", "").replace(")", ""))}</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Est&#225;dio Jos&#233; Alvalade, Lisboa &#183; 18 May 2005</div>
      <div class="fc-line">
        <div class="fc-t"><span>Sporting CP</span>{crest("Sporting CP", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;3</div>
        <div class="fc-t">{crest("CSKA Moscow", root="../", cls="fc-cr")}<span>CSKA Moskva</span></div>
      </div>
      <div class="fc-sub">CSKA became the first Russian club to win a European trophy, in Sporting&#8217;s own stadium</div>
      <div class="fc-goals"><span>Rog&#233;rio 29&#8242;</span><span>Aleksei Berezoutski 56&#8242;, Yuri Zhirkov 66&#8242;, Vagner Love 75&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Jos&#233; Alvalade, Lisboa &#183; 18 May", "Sporting CP (Lisboa)", "CSKA Moskva", 1, 3, "", "", *es_scorers("Rogerio 29; Aleksei Berezoutski 56, Yuri Zhirkov 66, Vagner Love 75", 1, 3))}
    </div>"""

    facts = [("Winner", "CSKA Moskva"), ("Final", "3&#8211;1 v Sporting CP"),
             ("Venue", "Est&#225;dio Jos&#233; Alvalade, Lisboa"), ("Date", "18 May 2005"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe &#183; UEFA Cup</span></div>
  <h1>UEFA<br>Cup</h1>
  <div class="comp-sub">{total} ties and a group phase &#183; qualifying rounds to the final &#183; July 2004 &#8212; 18 May 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Hampden Park, Glasgow &#183; 16 May 2007</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">CSKA Moskva won the 2005 UEFA Cup in Sporting&#8217;s own stadium, coming from behind after Rog&#233;rio had given the home side the lead on 29 minutes. Aleksei Berezoutski equalised early in the second half, Yuri Zhirkov put CSKA ahead on 66 and Vagner Love finished it on 75. It was the first European trophy won by a Russian club, and it came in the same season CSKA won the Russian league; the final was played in Lisbon because Sporting, the hosts, had reached it.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the first qualifying round to the final, both legs with the aggregate, plus the group phase: eight groups of five, one match against each opponent, with the tables recomputed here from the results and checked against the source&#8217;s own tables (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances, the qualifying rounds before the first qualifying phase, and video &#8212; no verified footage of the 2005 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer, group table and the final&#8217;s venue from the RSSSF archive of the 2004/05 European competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive. Where the source prints a tie without a second-leg score (Maccabi Petah-Tikva v Heerenveen in the first round) the page says so rather than filling the gap.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Cup 2004/05 — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "c", "uefa-cup-2004-05.html"), "w").write(doc)
    print("uefa 2005 built:", total, "ties")


def build_uefa_2006():
    """UEFA Cup 2005/06 - Sevilla beat Middlesbrough in Eindhoven."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "uefa2006.json")))

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    titles = {"First Qualifying Phase": "First qualifying round", "Second Qualifying Phase": "Second qualifying round",
              "First Round": "First round", "Intermediate Round": "Last 32",
              "1/8 Finals": "Last 16", "Quarter-Finals": "Quarter-finals", "Semi-Finals": "Semi-finals"}
    order = ["First Qualifying Phase", "Second Qualifying Phase", "First Round", "GROUP",
             "Intermediate Round", "1/8 Finals", "Quarter-Finals", "Semi-Finals"]
    by = {r["name"]: r for r in d["rounds"]}
    total = sum(len(r["ties"]) for r in d["rounds"])

    parts, no = "", 2
    for key in order:
        if key == "GROUP":
            out = ""
            for g in d["groups"]:
                rows = "".join(
                    cl_row(i, m["date"], m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                    for i, m in enumerate(g["matches"], 1))
                out += (f'<div class="grp"><div class="grp-head"><h3>{g["name"]}</h3><div class="fill"></div>'
                        f'<div class="meta">{len(g["matches"])} matches</div></div>'
                        + cl_table(g["table"]) + rows + '</div>')
            parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Group phase</h2>'
                      f'<div class="fill"></div><div class="meta">8 groups &#183; one match each &#183; tables recomputed from the results</div></div>{out}')
            no += 1
            continue
        r = by.get(key)
        if not r:
            continue
        ties = r["ties"]
        out = f'<div class="ko-div">{len(ties)} ties</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            if m["l2"]:
                agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                gh2, ga2 = es_scorers(m["sc2"], y2, x2)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                        + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2) + '</div>')
            else:
                agg = re.sub(r"[a-z*]", "", m["agg"] or m["l1"])
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1) + '</div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[key]}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc((r.get("meta") or "").replace("(", "").replace(")", ""))}</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Philipsstadion, Eindhoven &#183; 10 May 2006</div>
      <div class="fc-line">
        <div class="fc-t"><span>Middlesbrough</span>{crest("Middlesbrough", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;4</div>
        <div class="fc-t">{crest("Sevilla", root="../", cls="fc-cr")}<span>Sevilla</span></div>
      </div>
      <div class="fc-sub">Sevilla&#8217;s first European trophy &#183; Middlesbrough&#8217;s first European final</div>
      <div class="fc-goals"><span></span><span>Luis Fabiano 27&#8242;, Maresca 78&#8242;, 84&#8242;, Kanout&#233; 89&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Philipsstadion, Eindhoven &#183; 10 May", "Middlesbrough", "Sevilla FC", 0, 4, "", "", *es_scorers("Luis Fabiano 27, Maresca 78, 84, Kanoute 89", 0, 4))}
    </div>"""

    facts = [("Winner", "Sevilla"), ("Final", "4&#8211;0 v Middlesbrough"),
             ("Venue", "Philipsstadion, Eindhoven"), ("Date", "10 May 2006"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2005-06.html">Season 2005/06</a> <span>/</span> <a href="../season-2005-06.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe &#183; UEFA Cup</span></div>
  <h1>UEFA<br>Cup</h1>
  <div class="comp-sub">{total} ties and a group phase &#183; qualifying rounds to the final &#183; July 2005 &#8212; 10 May 2006</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Jos&#233; Alvalade, Lisboa &#183; 18 May 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Sevilla won the 2006 UEFA Cup 4&#8211;0 against Middlesbrough in Eindhoven, Luis Fabiano scoring before half time and Enzo Maresca adding two more late on. It was Sevilla&#8217;s first European trophy and the start of a run that took them to two more UEFA Cups in the next two seasons. Middlesbrough had come from behind in both the quarter-final and the semi-final to reach their first European final.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the first qualifying round to the final, both legs with the aggregate, plus the group phase: eight groups of five, one match against each opponent, with the tables recomputed here from the results and checked against the source&#8217;s own tables (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances, the qualifying rounds before the first qualifying phase, and video &#8212; no verified footage of the 2006 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer, group table and the final&#8217;s venue from the RSSSF archive of the 2005/06 European competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive. Where the source prints a tie without a second-leg score (Maccabi Petah-Tikva v Heerenveen in the first round) the page says so rather than filling the gap.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2005/06</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2005-06.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Cup 2005/06 — Anno Zero", body, root="../", active="season",
               nav_season="season-2005-06.html", nav_label="Season 2005/06",
               foot_season="Season 2005/06", foot_src=SRC_2005)
    open(os.path.join(OUT, "c", "uefa-cup-2005-06.html"), "w").write(doc)
    print("uefa 2006 built:", total, "ties")

def build_uefa_2010():
    """Europa League 2009/10 - Atletico Madrid beat Fulham in Hamburg."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "europa2010.json")))

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    titles = {"First Qualifying Phase": "First qualifying round", "Second Qualifying Phase": "Second qualifying round",
              "Third Qualifying Phase": "Third qualifying round", "First Round": "Play-off round",
              "Intermediate Round": "Last 32",
              "1/8 Finals": "Last 16", "Quarter-Finals": "Quarter-finals", "Semi-Finals": "Semi-finals"}
    order = ["First Qualifying Phase", "Second Qualifying Phase", "Third Qualifying Phase", "First Round", "GROUP",
             "Intermediate Round", "1/8 Finals", "Quarter-Finals", "Semi-Finals"]
    by = {r["name"]: r for r in d["rounds"]}
    total = sum(len(r["ties"]) for r in d["rounds"])

    parts, no = "", 2
    for key in order:
        if key == "GROUP":
            out = ""
            for g in d["groups"]:
                rows = "".join(
                    cl_row(i, m["date"], m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                    for i, m in enumerate(g["matches"], 1))
                out += (f'<div class="grp"><div class="grp-head"><h3>{g["name"]}</h3><div class="fill"></div>'
                        f'<div class="meta">{len(g["matches"])} matches</div></div>'
                        + cl_table(g["table"]) + rows + '</div>')
            parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Group phase</h2>'
                      f'<div class="fill"></div><div class="meta">12 groups of four &#183; home and away &#183; tables recomputed from the results</div></div>{out}')
            no += 1
            continue
        r = by.get(key)
        if not r:
            continue
        ties = r["ties"]
        out = f'<div class="ko-div">{len(ties)} ties</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            if m["l2"]:
                agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                gh2, ga2 = es_scorers(m["sc2"], y2, x2)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                        + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2) + '</div>')
            else:
                agg = re.sub(r"[a-z*]", "", m["agg"] or m["l1"])
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1) + '</div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[key]}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc((r.get("meta") or "").replace("(", "").replace(")", ""))}</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Volksparkstadion, Hamburg &#183; 12 May 2010</div>
      <div class="fc-line">
        <div class="fc-t"><span>Atl&#233;tico Madrid</span>{crest("Atl&#233;tico de Madrid", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Fulham", root="../", cls="fc-cr")}<span>Fulham</span></div>
      </div>
      <div class="fc-sub">After extra time &#183; Forl&#225;n on 32 and 116</div>
      <div class="fc-goals"><span>Forl&#225;n 32&#8242;, 116&#8242;</span><span>Davies 37&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Volksparkstadion, Hamburg &#183; 12 May", "Atl&#233;tico Madrid", "Fulham", 2, 1, "", "", *es_scorers("Forlan 32, 116; Davies 37", 2, 1))}
    </div>"""

    facts = [("Winner", "Atl&#233;tico Madrid"), ("Final", "2&#8211;1 after extra time v Fulham"),
             ("Venue", "Volksparkstadion, Hamburg"), ("Date", "12 May 2010"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe &#183; Europa League</span></div>
  <h1>Europa<br>League</h1>
  <div class="comp-sub">{total} ties and a group phase &#183; first qualifying round to the final &#183; 2 July 2009 &#8212; 12 May 2010</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Volksparkstadion, Hamburg &#183; 12 May 2010</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Atl&#233;tico Madrid won the first Europa League 2&#8211;1 against Fulham after extra time in Hamburg, Diego Forl&#225;n scoring on 32 minutes and again on 116 after Simon Davies had equalised on 37. Fulham had come through the qualifying rounds and knocked out Juventus, Wolfsburg and Hamburg on the way to the final; Atl&#233;tico had beaten Liverpool in the semi-final.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the first round to the final, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source&#8217;s own tables (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round played after the third qualifying round, and it is labelled that way here. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2010 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer, group table and the final&#8217;s venue from the RSSSF archive of the 2009/10 European competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2009/10</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2009-10.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Europa League 2009/10 — Anno Zero", body, root="../", active="season",
               nav_season="season-2009-10.html", nav_label="Season 2009/10",
               foot_season="Season 2009/10", foot_src=SRC_2009)
    open(os.path.join(OUT, "c", "europa-league-2009-10.html"), "w").write(doc)
    print("europa 2010 built:", total, "ties")

def build_uefa_2009():
    """UEFA Cup 2008/09 - Shakhtar Donetsk beat Werder Bremen in Istanbul."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "uefa2009.json")))

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    titles = {"First Qualifying Phase": "First qualifying round", "Second Qualifying Phase": "Second qualifying round",
              "First Round": "First round", "Intermediate Round": "Last 32",
              "1/8 Finals": "Last 16", "Quarter-Finals": "Quarter-finals", "Semi-Finals": "Semi-finals"}
    order = ["First Qualifying Phase", "Second Qualifying Phase", "First Round", "GROUP",
             "Intermediate Round", "1/8 Finals", "Quarter-Finals", "Semi-Finals"]
    by = {r["name"]: r for r in d["rounds"]}
    total = sum(len(r["ties"]) for r in d["rounds"])

    parts, no = "", 2
    for key in order:
        if key == "GROUP":
            out = ""
            for g in d["groups"]:
                rows = "".join(
                    cl_row(i, m["date"], m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                    for i, m in enumerate(g["matches"], 1))
                out += (f'<div class="grp"><div class="grp-head"><h3>{g["name"]}</h3><div class="fill"></div>'
                        f'<div class="meta">{len(g["matches"])} matches</div></div>'
                        + cl_table(g["table"]) + rows + '</div>')
            parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Group phase</h2>'
                      f'<div class="fill"></div><div class="meta">8 groups &#183; one match each &#183; tables recomputed from the results</div></div>{out}')
            no += 1
            continue
        r = by.get(key)
        if not r:
            continue
        ties = r["ties"]
        out = f'<div class="ko-div">{len(ties)} ties</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            if m["l2"]:
                agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                gh2, ga2 = es_scorers(m["sc2"], y2, x2)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                        + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2) + '</div>')
            else:
                agg = re.sub(r"[a-z*]", "", m["agg"] or m["l1"])
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1) + '</div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[key]}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc((r.get("meta") or "").replace("(", "").replace(")", ""))}</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul &#183; 20 May 2009</div>
      <div class="fc-line">
        <div class="fc-t"><span>Shakhtar Donetsk</span>{crest("Shakhtar Donetsk", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Werder Bremen", root="../", cls="fc-cr")}<span>Werder Bremen</span></div>
      </div>
      <div class="fc-sub">After extra time &#183; Jadson won it on 97 minutes</div>
      <div class="fc-goals"><span>Luis Adriano 25&#8242;, Jadson 97&#8242;</span><span>Naldo 35&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul &#183; 20 May", "Shakhtar Donetsk", "Werder Bremen", 2, 1, "", "", *es_scorers("Luis Adriano 25, Jadson 97; Naldo 35", 2, 1))}
    </div>"""

    facts = [("Winner", "Shakhtar Donetsk"), ("Final", "2&#8211;1 after extra time v Werder Bremen"),
             ("Venue", "S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul"), ("Date", "20 May 2009"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe &#183; UEFA Cup</span></div>
  <h1>UEFA<br>Cup</h1>
  <div class="comp-sub">{total} ties and a group phase &#183; first round to the final &#183; 17 July 2008 &#8212; 20 May 2009</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul &#183; 20 May 2009</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Shakhtar Donetsk won the 2009 UEFA Cup 2&#8211;1 against Werder Bremen after extra time in Istanbul, Luis Adriano scoring on 25 minutes, Naldo equalising on 35 and Jadson winning it on 97. Shakhtar had beaten Dynamo Kyiv in the semi-final; Werder had knocked out Hamburg on away goals.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the first round to the final, both legs with the aggregate, plus the group phase: eight groups of five, one match against each opponent, with the tables recomputed here from the results and checked against the source&#8217;s own tables (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2009 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer, group table and the final&#8217;s venue from the RSSSF archive of the 2008/09 European competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2008/09</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Cup 2008/09 — Anno Zero", body, root="../", active="season",
               nav_season="season-2008-09.html", nav_label="Season 2008/09",
               foot_season="Season 2008/09", foot_src=SRC_2008)
    open(os.path.join(OUT, "c", "uefa-cup-2008-09.html"), "w").write(doc)
    print("uefa 2009 built:", total, "ties")

def build_uefa_2008():
    """UEFA Cup 2007/08 - Zenit Sankt-Peterburg beat Rangers in Manchester."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "uefa2008.json")))

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    titles = {"First Qualifying Phase": "First qualifying round", "Second Qualifying Phase": "Second qualifying round",
              "First Round": "First round", "Intermediate Round": "Last 32",
              "1/8 Finals": "Last 16", "Quarter-Finals": "Quarter-finals", "Semi-Finals": "Semi-finals"}
    order = ["First Qualifying Phase", "Second Qualifying Phase", "First Round", "GROUP",
             "Intermediate Round", "1/8 Finals", "Quarter-Finals", "Semi-Finals"]
    by = {r["name"]: r for r in d["rounds"]}
    total = sum(len(r["ties"]) for r in d["rounds"])

    parts, no = "", 2
    for key in order:
        if key == "GROUP":
            out = ""
            for g in d["groups"]:
                rows = "".join(
                    cl_row(i, m["date"], m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                    for i, m in enumerate(g["matches"], 1))
                out += (f'<div class="grp"><div class="grp-head"><h3>{g["name"]}</h3><div class="fill"></div>'
                        f'<div class="meta">{len(g["matches"])} matches</div></div>'
                        + cl_table(g["table"]) + rows + '</div>')
            parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Group phase</h2>'
                      f'<div class="fill"></div><div class="meta">8 groups &#183; one match each &#183; tables recomputed from the results</div></div>{out}')
            no += 1
            continue
        r = by.get(key)
        if not r:
            continue
        ties = r["ties"]
        out = f'<div class="ko-div">{len(ties)} ties</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            if m["l2"]:
                agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                gh2, ga2 = es_scorers(m["sc2"], y2, x2)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                        + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2) + '</div>')
            else:
                agg = re.sub(r"[a-z*]", "", m["agg"] or m["l1"])
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1) + '</div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[key]}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc((r.get("meta") or "").replace("(", "").replace(")", ""))}</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; City of Manchester Stadium &#183; 14 May 2008</div>
      <div class="fc-line">
        <div class="fc-t"><span>Zenit Sankt-Peterburg</span>{crest("Zenit Sankt-Peterburg", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;0</div>
        <div class="fc-t">{crest("Rangers", root="../", cls="fc-cr")}<span>Rangers</span></div>
      </div>
      <div class="fc-sub">Denisov on 72 minutes and Zyrianov in stoppage time</div>
      <div class="fc-goals"><span>Denisov 72&#8242;, Zyrianov 93&#8242;</span><span></span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "City of Manchester Stadium &#183; 14 May", "Zenit Sankt-Peterburg", "Rangers", 2, 0, "", "", *es_scorers("Denisov 72, Zyrianov 93", 2, 0))}
    </div>"""

    facts = [("Winner", "Zenit Sankt-Peterburg"), ("Final", "2&#8211;0 v Rangers"),
             ("Venue", "City of Manchester Stadium"), ("Date", "14 May 2008"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe &#183; UEFA Cup</span></div>
  <h1>UEFA<br>Cup</h1>
  <div class="comp-sub">{total} ties and a group phase &#183; first round to the final &#183; 20 September 2007 &#8212; 14 May 2008</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">City of Manchester Stadium &#183; 14 May 2008</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Zenit Sankt-Peterburg won the 2008 UEFA Cup 2&#8211;0 against Rangers at the City of Manchester Stadium, Igor Denisov scoring on 72 minutes and Konstantin Zyrianov in stoppage time. Zenit had beaten Bayern M&#252;nchen 5&#8211;1 on aggregate in the semi-final; Rangers had knocked out Fiorentina on penalties.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the first round to the final, both legs with the aggregate, plus the group phase: eight groups of five, one match against each opponent, with the tables recomputed here from the results and checked against the source&#8217;s own tables (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances, the two qualifying rounds before the first round, and video &#8212; no verified footage of the 2008 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer, group table and the final&#8217;s venue from the RSSSF archive of the 2007/08 European competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2007/08</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Cup 2007/08 — Anno Zero", body, root="../", active="season",
               nav_season="season-2007-08.html", nav_label="Season 2007/08",
               foot_season="Season 2007/08", foot_src=SRC_2007)
    open(os.path.join(OUT, "c", "uefa-cup-2007-08.html"), "w").write(doc)
    print("uefa 2008 built:", total, "ties")

def build_uefa_2007():
    """UEFA Cup 2006/07 - Sevilla beat Espanyol on penalties in Glasgow."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "uefa2007.json")))

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    titles = {"First Qualifying Phase": "First qualifying round", "Second Qualifying Phase": "Second qualifying round",
              "First Round": "First round", "Intermediate Round": "Last 32",
              "1/8 Finals": "Last 16", "Quarter-Finals": "Quarter-finals", "Semi-Finals": "Semi-finals"}
    order = ["First Qualifying Phase", "Second Qualifying Phase", "First Round", "GROUP",
             "Intermediate Round", "1/8 Finals", "Quarter-Finals", "Semi-Finals"]
    by = {r["name"]: r for r in d["rounds"]}
    total = sum(len(r["ties"]) for r in d["rounds"])

    parts, no = "", 2
    for key in order:
        if key == "GROUP":
            out = ""
            for g in d["groups"]:
                rows = "".join(
                    cl_row(i, m["date"], m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                    for i, m in enumerate(g["matches"], 1))
                out += (f'<div class="grp"><div class="grp-head"><h3>{g["name"]}</h3><div class="fill"></div>'
                        f'<div class="meta">{len(g["matches"])} matches</div></div>'
                        + cl_table(g["table"]) + rows + '</div>')
            parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Group phase</h2>'
                      f'<div class="fill"></div><div class="meta">8 groups &#183; one match each &#183; tables recomputed from the results</div></div>{out}')
            no += 1
            continue
        r = by.get(key)
        if not r:
            continue
        ties = r["ties"]
        out = f'<div class="ko-div">{len(ties)} ties</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            if m["l2"]:
                agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                gh2, ga2 = es_scorers(m["sc2"], y2, x2)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                        + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2) + '</div>')
            else:
                agg = re.sub(r"[a-z*]", "", m["agg"] or m["l1"])
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1) + '</div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[key]}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc((r.get("meta") or "").replace("(", "").replace(")", ""))}</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Hampden Park, Glasgow &#183; 16 May 2007</div>
      <div class="fc-line">
        <div class="fc-t"><span>Sevilla</span>{crest("Sevilla", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;2</div>
        <div class="fc-t">{crest("Espanyol", root="../", cls="fc-cr")}<span>Espanyol</span></div>
      </div>
      <div class="fc-sub">2&#8211;2 after extra time &#183; Sevilla won 3&#8211;1 on penalties &#183; their second UEFA Cup in a row</div>
      <div class="fc-goals"><span>Adriano 18&#8242;, Kanout&#233; 105&#8242;</span><span>Riera 28&#8242;, J&#244;natas 115&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Hampden Park, Glasgow &#183; 16 May", "Sevilla FC", "RCD Espanyol", 2, 2, "", "", *es_scorers("Adriano 18, Kanoute 105; Riera 28, Jonatas 115", 2, 2))}
    </div>"""

    facts = [("Winner", "Sevilla"), ("Final", "2&#8211;2, 3&#8211;1 on pens v Espanyol"),
             ("Venue", "Hampden Park, Glasgow"), ("Date", "16 May 2007"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe &#183; UEFA Cup</span></div>
  <h1>UEFA<br>Cup</h1>
  <div class="comp-sub">{total} ties and a group phase &#183; first round to the final &#183; September 2006 &#8212; 16 May 2007</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Jos&#233; Alvalade, Lisboa &#183; 18 May 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Sevilla won their second UEFA Cup in a row, beating Espanyol 2&#8211;2 and then 3&#8211;1 on penalties at Hampden Park in Glasgow. Adriano scored early and Fr&#233;d&#233;ric Kanout&#233; restored the lead in extra time before J&#244;natas equalised again; Antonio Puerta saved Sevilla in the shoot-out.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the first round to the final, both legs with the aggregate, plus the group phase: eight groups of five, one match against each opponent, with the tables recomputed here from the results and checked against the source&#8217;s own tables (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances, the two qualifying rounds before the first round, and video &#8212; no verified footage of the 2007 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer, group table and the final&#8217;s venue from the RSSSF archive of the 2006/07 European competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive. Where the source prints a tie without a second-leg score (Maccabi Petah-Tikva v Heerenveen in the first round) the page says so rather than filling the gap.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2006/07</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Cup 2006/07 — Anno Zero", body, root="../", active="season",
               nav_season="season-2006-07.html", nav_label="Season 2006/07",
               foot_season="Season 2006/07", foot_src=SRC_2006)
    open(os.path.join(OUT, "c", "uefa-cup-2006-07.html"), "w").write(doc)
    print("uefa 2007 built:", total, "ties")
def build_supercopa():
    legs = [("First leg", "20 August 2000", "Ol&#237;mpic Llu&#237;s Companys, Barcelona", "Espanyol", "Deportivo La Coru&#241;a", 0, 0, "16,800", "Ansu&#225;tegui Roca"),
            ("Second leg", "27 August 2000", "Riazor, A Coru&#241;a", "Deportivo La Coru&#241;a", "Espanyol", 2, 0, "28,000", "Mejuto Gonz&#225;lez")]
    rows = "".join(_legrow(l[0], l[3], l[4], l[5], l[6]) +
                   f'<div style="font-size:11.5px;color:var(--dim);padding:0 0 12px;line-height:1.5">{l[1]} &#183; {l[2]} &#183; att. {l[7]} &#183; ref. {l[8]}</div>'
                   for l in legs)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Spain</span></div>
  <h1>Supercopa<br>de Espa&#241;a</h1>
  <div class="comp-sub">Two legs &#183; 20 and 27 August 2000</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Winner</div><div class="v">Deportivo La Coru&#241;a</div></div>
    <div class="fact"><div class="k">Aggregate</div><div class="v">2&#8211;0</div></div>
    <div class="fact"><div class="k">Opponent</div><div class="v">Espanyol</div></div>
    <div class="fact"><div class="k">First leg</div><div class="v">Barcelona &#183; 16,800</div></div>
    <div class="fact"><div class="k">Second leg</div><div class="v">A Coru&#241;a &#183; 28,000</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The two legs</h2><div class="fill"></div>
    <div class="meta">August 2000</div></div>
  <div class="final-card">
    <div class="fc-k">Supercopa de Espa&#241;a &#183; two legs</div>
    <div class="fc-line">
      <div class="fc-t"><span>Espanyol</span>{crest("Espanyol", root="../", cls="fc-cr")}</div>
      <div class="fc-sc">0&#8211;2</div>
      <div class="fc-t">{crest("Deportivo La Coru&#241;a", root="../", cls="fc-cr")}<span>Deportivo</span></div>
    </div>
    <div class="fc-sub">Deportivo La Coru&#241;a won 2&#8211;0 on aggregate</div>
  </div>
  <div style="margin-top:20px">{rows}</div>
  <p class="lede" style="margin-top:26px">Deportivo, league champions in 2000, beat cup winners Espanyol over two legs: a goalless first leg in Barcelona, then two without reply at the Riazor a week later.</p>
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Both legs with dates, venues, attendances and referees. Not carried: the scorers of the second leg (the sources checked give the scoreline without a goal list), lineups, and video &#8212; no checked footage of either leg exists.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Dates, venues, attendances, referees and the aggregate from the Wikipedia article on the 2000 Supercopa de Espa&#241;a. Single source.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Supercopa de España 2000 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "supercopa.html"), "w").write(doc)
    print("supercopa built")


def build_olympics():
    import json
    d = json.load(open(os.path.join(OUT, "data", "olympics2000.json")))
    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"].title(), root="../")}'
                     f'<span>{esc(t["team"].title())}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>' + rows + '</tbody></table>')
    def mrows(ms, start=1):
        out = ""
        for i, m in enumerate(ms, start):
            gh, ga = es_scorers(m["sc"], str(m["hg"]), str(m["ag"]))
            label = m["date"] + (" &#183; " + esc(m["venue"]) if m.get("venue") else "")
            if m.get("note"): label += " &#183; " + esc(m["note"])
            out += cl_row(i, label, m["h"].title(), m["a"].title(), str(m["hg"]), str(m["ag"]), "", "", gh, ga)
        return out
    parts = ""
    no = 2
    for g in d["groups"]:
        parts += (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">6 matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{mrows(g["matches"])}')
        no += 1
    labels = {"QUARTERFINALS": "Quarter-finals", "SEMIFINALS": "Semi-finals", "BRONZE MEDAL": "Bronze medal", "FINAL": "The final"}
    for k in d["knock"]:
        parts += (f'<div class="sec-head" id="k{no}"><div class="no">{no:02d}</div>'
                  f'<h2>{labels.get(k["name"], k["name"])}</h2><div class="fill"></div>'
                  f'<div class="meta">{len(k["matches"])} {"matches" if len(k["matches"])>1 else "match"}</div></div>'
                  f'{mrows(k["matches"])}')
        no += 1
    teams = sorted({t["team"].title() for g in d["groups"] for t in g["table"]})
    facts = [("Teams", "16"), ("Matches", "32"), ("Gold", "Cameroon"), ("Final", "2&#8211;2, 5&#8211;3 on penalties v Spain"),
             ("Host", "Sydney, Australia")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>International</span></div>
  <h1>Sydney<br>2000</h1>
  <div class="comp-sub">Olympic football tournament &#183; under-23 with three over-age players &#183; 13&#8211;30 September 2000</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Stadium Australia, Sydney &#183; 30 September 2000</div></div>
  <div class="final-card">
    <div class="fc-k">Olympic final &#183; Stadium Australia, Sydney &#183; 30 September 2000</div>
    <div class="fc-line">
      <div class="fc-t"><span>Cameroon</span>{crest("Cameroon", root="../", cls="fc-cr")}</div>
      <div class="fc-sc">2&#8211;2</div>
      <div class="fc-t">{crest("Spain", root="../", cls="fc-cr")}<span>Spain</span></div>
    </div>
    <div class="fc-sub">Cameroon won 5&#8211;3 on penalties</div>
  </div>
  <p class="lede" style="margin-top:26px">Cameroon won the Olympic gold medal on penalties after a 2&#8211;2 final with Spain, having knocked out Brazil in the quarter-final in extra time. It was Africa's second Olympic football title.</p>
  {parts}
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All 32 matches with dates, venues and scorers, and the four group tables. Not carried: lineups, attendances except where the source gives them, and video &#8212; nothing has been checked. Where a match went to extra time or penalties the source's note is shown beside the date.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, venue and scorer from the RSSSF archive of the Sydney 2000 Olympic football tournament. Single source.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Sydney 2000 Olympic football — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "olympics-2000.html"), "w").write(doc)
    print("olympics built:", len(teams), "teams")


def build_intertoto():
    import json
    d = json.load(open(os.path.join(OUT, "data", "intertoto2000.json")))
    def ties(ts):
        out = ""
        for i, t in enumerate(ts, 1):
            h, a = t["h"], t["a"]
            l1h, l1a = _sc2(t["l1"]); l2h, l2a = _sc2(t["l2"])
            try:
                hg = int(l1h) + int(l2a); ag = int(l1a) + int(l2h)
                agg = f'{hg}&#8211;{ag}'
            except Exception:
                agg = esc(t["agg"])
            note = " &#183; away goals" if "*" in t["agg"] else ""
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(h)} v {esc(a)}</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                    + _legrow("first leg", h, a, l1h, l1a)
                    + _legrow("second leg", a, h, l2h, l2a)
                    + '</div>')
        return out
    parts = ""
    total = 0
    for no, r in enumerate(d, 2):
        total += len(r["ties"])
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{r["name"]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties &#183; {esc(r["meta"].split("(")[-1].rstrip(")"))}</div></div>'
                  + ties(r["ties"]))
    clubs = sorted({t["h"] for r in d for t in r["ties"]} | {t["a"] for r in d for t in r["ties"]})
    facts = [("Clubs", str(len(clubs))), ("Ties", str(total)),
             ("Winners", "Udinese, Celta de Vigo, VfB Stuttgart"),
             ("Route", "Three winners into the UEFA Cup"), ("Played", "June &#8212; August 2000")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>UEFA<br>Intertoto</h1>
  <div class="comp-sub">Five two-legged rounds &#183; 57 ties &#183; June &#8212; August 2000</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The three places</h2><div class="fill"></div>
    <div class="meta">Round 5 winners</div></div>
  <div class="final-card">
    <div class="fc-k">Intertoto Cup 2000 &#183; the winners went into the UEFA Cup</div>
    <div class="fc-line" style="justify-content:space-around">
      <div class="fc-t"><span>Udinese</span>{crest("Udinese", root="../", cls="fc-cr")}</div>
      <div class="fc-t"><span>Celta de Vigo</span>{crest("Celta de Vigo", root="../", cls="fc-cr")}</div>
      <div class="fc-t"><span>VfB Stuttgart</span>{crest("VfB Stuttgart", root="../", cls="fc-cr")}</div>
    </div>
    <div class="fc-sub">Udinese beat Sigma Olomouc, Celta beat Zenit Sankt-Peterburg and Stuttgart beat AJ Auxerre in the fifth round</div>
  </div>
  <p class="lede" style="margin-top:26px">The Intertoto was a summer ladder: five two-legged rounds through June, July and August, and the three winners of the fifth round went into the UEFA Cup. In 2000 they were Udinese, Celta de Vigo and VfB Stuttgart &#8212; each of them winning their last tie by two goals or more.</p>
  {parts}
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All 57 ties with both legs and the aggregate, from round one to round five. Not carried: scorers (the source gives results only for this competition), lineups, attendances and video. The source's markers for away-goal decisions are shown beside the aggregate where it states them.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result and date from the RSSSF archive of the 2000 UEFA Intertoto Cup. Single source.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Intertoto Cup 2000 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "intertoto.html"), "w").write(doc)
    print("intertoto built:", len(clubs), "clubs,", total, "ties")


def build_afcon_qual():
    import json
    d = json.load(open(os.path.join(OUT, "data", "afconq2002.json")))
    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            nm = t["team"].title().replace("Ivory Coast", "Ivory Coast")
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(nm, root="../")}'
                     f'<span>{esc(nm)}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>' + rows + '</tbody></table>')
    def mrows(ms, start=1):
        out = ""
        for i, m in enumerate(ms, start):
            gh, ga = es_scorers(m["sc"], str(m["hg"]), str(m["ag"]))
            label = m["date"] + (" &#183; " + esc(m["venue"]) if m.get("venue") else "")
            out += cl_row(i, label, m["h"].title(), m["a"].title(), str(m["hg"]), str(m["ag"]), "", "", gh, ga)
        return out
    ties = {}
    for m in d["prelim"]:
        ties.setdefault(frozenset([m["h"], m["a"]]), []).append(m)
    prelim_html = ""
    for i, (k, legs) in enumerate(sorted(ties.items(), key=lambda kv: sorted(kv[0])), 1):
        names = sorted(k)
        agg = {}
        for m in legs:
            agg[m["h"]] = agg.get(m["h"], 0) + m["hg"]
            agg[m["a"]] = agg.get(m["a"], 0) + m["ag"]
        prelim_html += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(names[0].title())} v {esc(names[1].title())}</div>'
                        f'<div class="ko-agg">{agg.get(names[0],0)}&#8211;{agg.get(names[1],0)} on aggregate</div></div>'
                        + "".join(_legrow("leg", m["h"].title(), m["a"].title(), m["hg"], m["ag"]) for m in legs)
                        + '</div>')
    parts = ""
    no = 2
    for g in d["groups"]:
        parts += (f'<div class="sec-head" id="g{g["name"][-1]}"><div class="no">{no:02d}</div>'
                  f'<h2>{g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{mrows(g["matches"])}')
        no += 1
    facts = [("Entrants", "47"), ("Groups", "Seven, plus a preliminary round"),
             ("Qualified", "Egypt, Ivory Coast and 13 others with Mali and Cameroon"),
             ("Egypt", "Won Group 7 with 13 points"), ("Played", "July 2000 &#8212; June 2001")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>Africa Cup of<br>Nations 2002<br>qualifying</h1>
  <div class="comp-sub">A preliminary round and seven groups &#183; July 2000 &#8212; June 2001 &#183; the finals were in Mali</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="prelim"><div class="no">01</div><h2>Preliminary round</h2><div class="fill"></div>
    <div class="meta">{len(d["prelim"])} matches &#183; June &#8212; September 2000</div></div>
  <p class="lede">The preliminary round was played over two legs in the summer of 2000; the matches are listed here in date order rather than paired, because the source spells some of the smaller nations differently from leg to leg. Egypt, as a quarter-finalist in 2000, went straight into the groups.</p>
  {mrows(d["prelim"])}
  {parts}
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every qualifying match with dates, venues and scorers, and all seven group tables. Not carried: lineups, attendances and video. The finals tournament itself belongs to the 2001/02 season page and is not on this one.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, venue and scorer from the RSSSF archive of the 2002 African Nations Cup. Single source.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("AFCON 2002 qualifying — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "afcon-qualifying.html"), "w").write(doc)
    print("afcon qualifying built:", len(ties), "ties")


def build_arab_cup():
    import json
    d = json.load(open(os.path.join(OUT, "data", "arabchamp2001.json")))
    def tbl(rows, label="Team"):
        out = ('<table class="pl-tbl"><thead><tr><th></th><th class="l">%s</th><th>P</th><th>W</th><th>D</th>'
               '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>' % label)
        for t in rows:
            try:
                gd = int(t["gf"]) - int(t["ga"]); gds = f'{gd:+d}'
            except Exception:
                gds = ""
            nm = t["team"]
            out += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(nm, root="../")}'
                    f'<span>{esc(nm)}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                    f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gds}</td><td class="pts">{t["pts"]}</td></tr>')
        return out + '</tbody></table>'
    def mrows(ms, start=1):
        out = ""
        for i, m in enumerate(ms, start):
            if m["score"] == "n/p":
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} v {esc(m["a"])}</div>'
                        f'<div class="ko-agg">not played</div></div></div>')
                continue
            hs, as_ = m["score"].split("-")
            gh, ga = es_scorers(m["sc"], hs, as_)
            out += cl_row(i, m["date"], m["h"], m["a"], hs, as_, "", "", gh, ga)
        return out
    g1 = d["groups"][0]; g2 = d["groups"][1]
    sf = [k for k in d["ko"] if k["name"] == "Semifinals"][0]
    fin = [k for k in d["ko"] if k["name"] == "Final"][0]
    zone1 = d["zones"][0]
    zrows = ""
    for z in d["zones"][1:]:
        parts = [n.replace("participants:", "").strip() for n in z["notes"] if n.startswith("participants")]
        qual = [n.replace("qualified:", "").strip() for n in z["notes"] if n.startswith("qualified")]
        zrows += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">&#183;</div>'
                  f'<div class="ko-t">{esc(z["name"])}</div>'
                  f'<div class="ko-agg">{"qualified: " + esc(", ".join(qual)) if qual else ""}</div></div>'
                  f'<div style="font-size:12.5px;color:var(--dim);padding:10px 0;line-height:1.6">'
                  f'{esc(" ".join(parts))}</div></div>')
    facts = [("Edition", "17th &#183; 2001"), ("Winner", "Al-Sadd (Doha)"), ("Final", "3&#8211;1 v MC Oran"),
             ("Final stage", "Doha &#183; 28 November &#8212; 12 December 2001"), ("Egypt", "Zamalek, qualifying round")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2000-01.html">Season 2000/01</a> <span>/</span> <a href="../season-2000-01.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Arab world</span></div>
  <h1>Arab Club<br>Champions Cup</h1>
  <div class="comp-sub">17th edition &#183; zonal qualifying through 2000 and 2001 &#183; final stage in Doha, November &#8212; December 2001</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Doha &#183; 10 December 2001</div></div>
  <div class="final-card">
    <div class="fc-k">Final &#183; Doha &#183; 10 December 2001</div>
    <div class="fc-line">
      <div class="fc-t"><span>Al-Sadd</span>{crest("Al-Sadd", root="../", cls="fc-cr")}</div>
      <div class="fc-sc">3&#8211;1</div>
      <div class="fc-t">{crest("MC Oran", root="../", cls="fc-cr")}<span>MC Oran</span></div>
    </div>
    <div class="fc-sub">Ahmed Khalifa scored twice and John Otaka once</div>
    <div class="fc-goals"><span>Khalifa 25&#8242;, 53&#8242;, Otaka 82&#8242;</span><span>Hadou 61&#8242; pen</span></div>
  </div>
  <p class="lede" style="margin-top:26px">Al-Sadd, hosts of the final stage, won the last Arab Club Champions Cup before the competition was merged into the Prince Faysal bin Fahad Tournament. MC Oran had knocked out Al-Ahly of Jeddah on penalties in the semi-final.</p>

  <div class="sec-head" id="g1"><div class="no">02</div><h2>Final stage &#183; Group 1</h2><div class="fill"></div>
    <div class="meta">{len(g1["matches"])} matches</div></div>
  <div class="tbl-wrap">{tbl(g1["table"])}</div><div class="ko-div">Matches</div>{mrows(g1["matches"])}

  <div class="sec-head" id="g2"><div class="no">03</div><h2>Final stage &#183; Group 2</h2><div class="fill"></div>
    <div class="meta">{len(g2["matches"])} matches</div></div>
  <div class="tbl-wrap">{tbl(g2["table"])}</div><div class="ko-div">Matches</div>{mrows(g2["matches"])}
  <p style="font-size:12.5px;color:var(--dim);margin-top:14px">Al-Faysali withdrew from the group; their matches are shown as not played.</p>

  <div class="sec-head" id="sf"><div class="no">04</div><h2>Semi-finals</h2><div class="fill"></div>
    <div class="meta">7 December 2001</div></div>
  {mrows(sf["matches"])}

  <div class="sec-head" id="z1"><div class="no">05</div><h2>Preliminary stage &#183; Zone 1</h2><div class="fill"></div>
    <div class="meta">{len(zone1["matches"])} matches</div></div>
  <div class="tbl-wrap">{tbl(zone1["table"])}</div><div class="ko-div">Matches</div>{mrows(zone1["matches"])}

  <div class="sec-head" id="z234"><div class="no">06</div><h2>Preliminary stage &#183; Zones 2, 3 and 4</h2><div class="fill"></div>
    <div class="meta">Participants and qualifiers</div></div>
  {zrows}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>The final stage is complete: both groups with their tables and every match, the semi-finals and the final. Zone 1 of the preliminary stage is here with its table and all fifteen matches. Zones 2, 3 and 4 are listed with their participants and who came through, because the source gives no match results for them &#8212; that is a gap in the record, not something left out. Also not carried: lineups, attendances and video.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and scorer from the RSSSF archive of the 17th Arab Club Champions Cup. Single source. The 16th edition was completed in April 2000, before this season began.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2000/01</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2000-01.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Arab Club Champions Cup 2001 — Anno Zero", body, root="../", active="season")
    open(os.path.join(OUT, "c", "arab-cup.html"), "w").write(doc)
    print("arab cup built")


def build_pl_season(season_label, rounds_file, table_file, out_name, season_page, opened, final_day, champions, extra_note=""):
    """Build a Premier League page for a season from parsed RSSSF data."""
    import json
    rounds = json.load(open(os.path.join(OUT, "data", rounds_file)))
    table = json.load(open(os.path.join(OUT, "data", table_file)))
    rout = ""
    for r in rounds:
        ds = " &#8212; ".join(r["dates"]) if r["dates"] else ""
        ms = ""
        for i, m in enumerate(r["matches"], 1):
            segs = (m["scorers"] or "").split(";")
            hg = parse_goals(segs[0]) if segs[0].strip() else []
            ag = parse_goals(segs[1]) if len(segs) > 1 and segs[1].strip() else []
            hmiss = '<span class="g">No goals</span>' if str(m['hs']) == '0' else '<span class="g">Scorers not in the source</span>'
            amiss = '<span class="g">No goals</span>' if str(m['as']) == '0' else '<span class="g">Scorers not in the source</span>'
            detail = f"""<div class="pm-more">
            <div class="pm-gh">{goal_lines(hg, 'h') or hmiss}</div>
            <div class="pm-ht"></div>
            <div class="pm-ga">{goal_lines(ag, 'a') or amiss}</div>
          </div>"""
            slots = wbtn(None, "No full match") + wbtn(None, "No highlights")
            ms += f"""<details class="pm">
          <summary>
            <div class="pm-n">{i:02d}</div>
            <div class="pm-h"><span class="pm-tn">{esc(m['h'])}</span>{crest(m['h'], cls='pm-cr')}</div>
            <div class="pm-sc">{m['hs']}&#8211;{m['as']}</div>
            <div class="pm-a">{crest(m['a'], cls='pm-cr')}<span class="pm-tn">{esc(m['a'])}</span></div>
            <div class="pm-caret">&#9656;</div>
            <div class="pm-w">{slots}</div>
          </summary>
          {detail}
        </details>"""
        op = " open" if r["round"] == 1 else ""
        rid = ' id="gw1"' if r["round"] == 1 else ""
        rout += f"""<details class="rnd"{op}{rid}><summary><span class="rn">Gameweek {r['round']}</span><span class="rd">{ds}</span><span class="rc">{len(r['matches'])} matches</span></summary>
        <div class="gw-body">{ms}
          <div class="gw-stand" data-r="{r['round']}"><div class="stand-k">Table after gameweek {r['round']}</div></div>
        </div>
      </details>"""
    trows = ""
    for t in table:
        gd = t["gf"] - t["ga"]
        trows += f"""<tr><td class="pos">{t['pos']}</td><td class="l"><span class="cnm">{crest(t['team'])}<span>{esc(t['team'])}</span></span></td>
          <td>{t['p']}</td><td>{t['w']}</td><td>{t['d']}</td><td>{t['l']}</td>
          <td>{t['gf']}</td><td>{t['ga']}</td><td>{gd:+d}</td><td class="pts">{t['pts']}</td></tr>"""
    cg = ""
    for i, t in enumerate(table, 1):
        cg += f"""<div class="cg"><div class="no">{i:02d}</div>
          <div><div class="cn2">{crest(t['team'])}<div class="n">{esc(t['team'])}</div></div></div></div>"""
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../{season_page}">Season {season_label}</a> <span>/</span> <a href="../{season_page}#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; England</span></div>
  <h1>Premier League</h1>
  <div class="comp-sub">20 clubs &#183; 38 rounds &#183; 380 matches &#183; {opened} &#8212; {final_day}</div>
  <a class="cta" href="#gw1" style="margin-top:26px"><span>Start at gameweek 1</span><span class="arrow">&#8594;</span></a>
  <div class="facts-row">
    <div class="fact"><div class="k">Clubs</div><div class="v">20</div></div>
    <div class="fact"><div class="k">Matches</div><div class="v">380, all present</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">{opened}</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">{final_day}</div></div>
    <div class="fact"><div class="k">Champions</div><div class="v">{champions}</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head"><div class="no">01</div><h2>The final table</h2><div class="fill"></div>
    <div class="meta">After gameweek 38 &#183; the end of the season</div></div>
  <table class="pl-tbl">
    <thead><tr><th class="l">#</th><th class="l">Club</th><th>P</th><th>W</th><th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th>Pts</th></tr></thead>
    <tbody>{trows}</tbody>
  </table>

  <div class="sec-head"><div class="no">02</div><h2>The 20 clubs</h2><div class="fill"></div>
    <div class="meta">As they finished</div></div>
  <div class="clubgrid">{cg}</div>

  <div class="sec-head"><div class="no">03</div><h2>The 38 rounds</h2><div class="fill"></div>
    <div class="meta">380 matches &#183; every result</div></div>
  <p class="lede">Every match of the season in the order it was played. Tap any match for who scored.</p>
  <div class="rounds">{rout}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All 380 results with dates and scorers, the final table and the table after each round, and a page for every club built from this season's own results. Not carried: half-time scores, attendances, and watch links &#8212; no footage has been checked for this season, so the match rows carry none rather than a guess.{extra_note}</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>All 380 results, dates and scorers from the RSSSF archive of the {season_label} English season, and the final table from the same file. Single source for this season: not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season {season_label}</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../{season_page}" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    payload = {"teams": sorted({m["h"] for r in rounds for m in r["matches"]}),
               "rounds": [{"n": r["round"], "matches": [[m["h"], m["a"], m["hs"], m["as"]] for m in r["matches"]]} for r in rounds]}
    import json as _json
    data_js = "<script>const PLDATA = " + _json.dumps(payload, ensure_ascii=False) + ";</script>"
    doc = page("Premier League %s — Anno Zero" % season_label, body + data_js + PL_JS, root="../", active="season",
               nav_season=season_page, nav_label="Season " + season_label,
               foot_season="Season " + season_label, foot_src=(SRC_2001 if season_label == "2001/02" else (SRC_2002 if season_label == "2002/03" else None)))
    open(os.path.join(OUT, "c", out_name + ".html"), "w").write(doc)
    print(out_name, "built:", len(rounds), "rounds,", len(table), "clubs")


SEASON2_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2001-02.html"),
  ("Champions League", "Europe", "32 clubs &#183; two group stages &#183; final at Hampden", "open", "c/champions-league-2001-02.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2001-02.html"),
  ("Egyptian Premier League", "Egypt", "14 clubs &#183; 26 rounds &#183; every result", "open", "c/egyptian-premier-league-2001-02.html"),
  ("Egypt Cup", "Egypt", "61 matches &#183; first round to the final", "open", "c/egypt-cup-2001-02.html"),
  ("CAF Champions League 2002", "Africa", "Two-legged rounds &#183; two groups &#183; final", "open", "c/caf-champions-league-2002.html"),
  ("FA Cup", "England", "148 matches &#183; first round to the final", "open", "c/fa-cup-2001-02.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2001-02.html"),
  ("Copa del Rey", "Spain", "81 clubs &#183; preliminary round to the final", "open", "c/copa-del-rey-2001-02.html"),
  ("UEFA Cup", "Europe", "143 ties &#183; qualifying round to the final", "open", "c/uefa-cup-2001-02.html"),
  ("World Cup 2002", "Korea and Japan", "32 teams &#183; 64 matches", "open", "c/world-cup-2002.html"),
  ("AFCON 2002", "Mali", "16 teams &#183; 32 matches &#183; Cameroon champions", "open", "c/afcon-2002.html"),
]



SEASON3_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2002-03.html"),
  ("Champions League", "Europe", "32 clubs &#183; two group stages &#183; final at Old Trafford", "open", "c/champions-league-2002-03.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2002-03.html"),
  ("Egyptian Premier League", "Egypt", "14 clubs &#183; 26 rounds &#183; every result", "open", "c/egyptian-premier-league-2002-03.html"),
  ("FA Cup", "England", "Every round from the first to the final, replays and all", "open", "c/fa-cup-2002-03.html"),
  ("League Cup", "England", "Every round from the first to the final, semi-finals as ties", "open", "c/league-cup-2002-03.html"),
  ("Copa del Rey", "Spain", "81 clubs &#183; preliminary round to the final", "open", "c/copa-del-rey-2002-03.html"),
  ("UEFA Cup", "Europe", "143 ties &#183; qualifying round to the final", "open", "c/uefa-cup-2002-03.html"),
  ("CAF Champions League 2003", "Africa", "Enyimba's title &#183; qualifying, two groups, two-legged final", "open", "c/caf-champions-league-2002-03.html"),
  ("Africa Cup of Nations 2004 qualifying", "Africa", "13 groups &#183; the road to Tunisia", "open", "c/afcon-2004-qualifying.html"),
]


SEASON4_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2003-04.html"),
  ("Champions League", "Europe", "32 clubs &#183; eight groups &#183; final in Gelsenkirchen", "open", "c/champions-league-2003-04.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2003-04.html"),
  ("Egyptian Premier League", "Egypt", "14 clubs &#183; 26 rounds &#183; every result", "open", "c/egyptian-premier-league-2003-04.html"),
  ("FA Cup", "England", "Every round from the first to the final, replays and all", "open", "c/fa-cup-2003-04.html"),
  ("League Cup", "England", "Every round from the first to the final, semi-finals as ties", "open", "c/league-cup-2003-04.html"),
  ("Copa del Rey", "Spain", "81 clubs &#183; first round to the final", "open", "c/copa-del-rey-2003-04.html"),
  ("UEFA Cup", "Europe", "143 ties &#183; qualifying round to the final", "open", "c/uefa-cup-2003-04.html"),
  ("Africa Cup of Nations 2004", "Africa", "16 teams &#183; Tunisia won it at home", "open", "c/afcon-2004.html"),
  ("CAF Champions League 2004", "Africa", "Enyimba retain it on penalties", "open", "c/caf-champions-league-2003-04.html"),
]


SEASON5_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2004-05.html"),
  ("Champions League", "Europe", "32 clubs &#183; eight groups &#183; final in Istanbul", "open", "c/champions-league-2004-05.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2004-05.html"),
  ("Egyptian Premier League", "Egypt", "14 clubs &#183; 26 rounds &#183; every result", "open", "c/egyptian-premier-league-2004-05.html"),
  ("FA Cup", "England", "146 matches &#183; first round to the final", "open", "c/fa-cup-2004-05.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2004-05.html"),
  ("Copa del Rey", "Spain", "80 ties &#183; preliminary round to the final", "open", "c/copa-del-rey-2004-05.html"),
  ("UEFA Cup", "Europe", "127 ties &#183; group phase &#183; final in Lisbon", "open", "c/uefa-cup-2004-05.html"),
  ("Africa Cup of Nations 2006 qualifying", "Africa", "20 preliminary ties &#183; five groups &#183; 150 matches", "open", "c/afcon-2006-qualifying.html"),
  ("CAF Champions League 2005", "Africa", "43 ties &#183; two groups &#183; final in Cairo", "open", "c/caf-champions-league-2005.html"),
]


def build_season_2005():
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2005_table.json")))
    _e = _j.load(open(os.path.join(OUT, "data", "es2004-05.json")))["table"]
    _g = _j.load(open(os.path.join(OUT, "data", "eg2004-05.json")))["table"]
    CLUBGRID_EG_2005 = "".join(
        f'<a class="cglink" href="c/club/eg2004-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _g)
    CLUBGRID_ES_2005 = "".join(
        f'<a class="cglink" href="c/club/es2004-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _e)
    CLUBGRID_2005 = "".join(
        f'<a class="cglink" href="c/club/pl2005-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON5_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON5_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2004<em>/05</em></h1>
  <div class="comp-sub">The fifth season &#183; England, Spain and Egypt are open</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON5_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Chelsea &#183; 95 pts</div></div>
    <div class="fact"><div class="k">La Liga</div><div class="v">Barcelona &#183; 84 pts</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">14 August 2004</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">15 May 2005</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON5_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The three leagues and the Champions League are open: every result, the table after every round, and a page for every club. The FA Cup is open from the first round to the final. The cups and the European competitions follow in the same order as the seasons before, and each opens here as it lands.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archives of the 2004/05 English, Spanish and Egyptian seasons. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_2005}</div>
  <div class="sec-head" id="clubpages-es"><div class="no">03</div><h2>The 20 La Liga clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_ES_2005}</div>
  <div class="sec-head" id="clubpages-eg"><div class="no">04</div><h2>The 14 Egyptian clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_EG_2005}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2004/05 — Anno Zero", body, root="", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "season-2004-05.html"), "w").write(doc)
    print("season 2004/05 built:", open_count, "open")

SEASON6_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2005-06.html"),
  ("Champions League", "Europe", "32 clubs &#183; eight groups &#183; final in Paris", "open", "c/champions-league-2005-06.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2005-06.html"),
  ("Egyptian Premier League", "Egypt", "14 clubs &#183; 26 rounds &#183; every result", "open", "c/egyptian-premier-league-2005-06.html"),
  ("FA Cup", "England", "151 matches &#183; first round to the final", "open", "c/fa-cup-2005-06.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2005-06.html"),
  ("Copa del Rey", "Spain", "79 ties &#183; preliminary round to the final", "open", "c/copa-del-rey-2005-06.html"),
  ("UEFA Cup", "Europe", "126 ties &#183; group phase &#183; final in Eindhoven", "open", "c/uefa-cup-2005-06.html"),
  ("Africa Cup of Nations 2008 qualifying", "Africa", "12 groups &#183; 132 matches", "open", "c/afcon-2008-qualifying.html"),
  ("CAF Champions League 2006", "Africa", "51 ties &#183; two groups &#183; final in Cairo", "open", "c/caf-champions-league-2006.html"),
]

def build_season_2006():
    """The 2005/06 season page, opened with the Premier League."""
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2006_table.json")))
    CLUBGRID_2006 = "".join(
        f'<a class="cglink" href="c/club/pl2006-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON6_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON6_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2005<em>/06</em></h1>
  <div class="comp-sub">The sixth season &#183; England is open, Spain and Egypt follow</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON6_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Chelsea &#183; 91 pts</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">13 August 2005</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">7 May 2006</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON6_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The Premier League is open: every result, the table after every round, and a page for every club. La Liga, the Egyptian league and the cups follow in the same order as the seasons before, and each opens here as it lands.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archives of the 2005/06 English season. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_2006}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2005/06 — Anno Zero", body, root="", active="season",
               nav_season="season-2005-06.html", nav_label="Season 2005/06",
               foot_season="Season 2005/06", foot_src=SRC_2005)
    open(os.path.join(OUT, "season-2005-06.html"), "w").write(doc)
    print("season 2005/06 built:", open_count, "open")


SEASON7_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2006-07.html"),
  ("Champions League", "Europe", "32 clubs &#183; eight groups &#183; final in Athens", "open", "c/champions-league-2006-07.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2006-07.html"),
  ("Egyptian Premier League", "Egypt", "16 clubs &#183; 30 rounds &#183; every result", "open", "c/egyptian-premier-league-2006-07.html"),
  ("FA Cup", "England", "156 matches &#183; first round to the final", "open", "c/fa-cup-2006-07.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2006-07.html"),
  ("Copa del Rey", "Spain", "82 ties &#183; first round to the final", "open", "c/copa-del-rey-2006-07.html"),
  ("UEFA Cup", "Europe", "126 ties &#183; group phase &#183; final in Glasgow", "open", "c/uefa-cup-2006-07.html"),
  ("Africa Cup of Nations 2008 finals", "Africa", "16 teams &#183; four groups &#183; final in Accra", "open", "c/afcon-2008.html"),
  ("CAF Champions League 2007", "Africa", "50 ties &#183; two groups &#183; final over two legs", "open", "c/caf-champions-league-2007.html"),
]

def build_season_2007():
    """The 2006/07 season page, opened with the Premier League."""
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2007_table.json")))
    CLUBGRID_2007 = "".join(
        f'<a class="cglink" href="c/club/pl2007-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON7_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON7_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2006<em>/07</em></h1>
  <div class="comp-sub">The sixth season &#183; England is open, Spain and Egypt follow</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON7_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Manchester United &#183; 89 pts</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">19 August 2006</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">13 May 2007</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON7_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The Premier League is open: every result, the table after every round, and a page for every club. La Liga, the Egyptian league and the cups follow in the same order as the seasons before, and each opens here as it lands.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archives of the 2006/07 English season. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_2007}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2006/07 — Anno Zero", body, root="", active="season",
               nav_season="season-2006-07.html", nav_label="Season 2006/07",
               foot_season="Season 2006/07", foot_src=SRC_2006)
    open(os.path.join(OUT, "season-2006-07.html"), "w").write(doc)
    print("season 2006/07 built:", open_count, "open")

SEASON8_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2007-08.html"),
  ("Champions League", "Europe", "32 clubs &#183; 8 groups &#183; knockout from the last 16", "open", "c/champions-league-2007-08.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2007-08.html"),
  ("Egyptian Premier League", "Egypt", "16 clubs &#183; 30 rounds &#183; every result", "open", "c/egyptian-premier-league-2007-08.html"),
  ("FA Cup", "England", "152 matches &#183; first round to the final", "open", "c/fa-cup-2007-08.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2007-08.html"),
  ("Copa del Rey", "Spain", "78 ties &#183; first round to the final", "open", "c/copa-del-rey-2007-08.html"),
  ("UEFA Cup", "Europe", "70 ties &#183; 8 groups &#183; first round to the final", "open", "c/uefa-cup-2007-08.html"),
  ("Africa Cup of Nations 2008 finals", "Africa", "Egypt won in Accra", "open", "c/afcon-2008.html"),
  ("CAF Champions League 2008", "Africa", "50 ties &#183; 2 groups &#183; Al-Ahly won", "open", "c/caf-champions-league-2008.html"),
]

SEASON9_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2008-09.html"),
  ("Champions League", "Europe", "32 clubs &#183; 8 groups &#183; knockout from the last 16", "open", "c/champions-league-2008-09.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2008-09.html"),
  ("Egyptian Premier League", "Egypt", "16 clubs &#183; 30 rounds &#183; every result", "open", "c/egyptian-premier-league-2008-09.html"),
  ("FA Cup", "England", "165 matches &#183; first round to the final", "open", "c/fa-cup-2008-09.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2008-09.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2008-09.html"),
  ("UEFA Cup", "Europe", "139 ties &#183; 8 groups &#183; qualifying rounds to the final", "open", "c/uefa-cup-2008-09.html"),
  ("Africa Cup of Nations 2010 finals", "Africa", "Egypt won in Luanda", "open", "c/afcon-2010.html"),
  ("CAF Champions League 2009", "Africa", "TP Mazembe won on away goals", "open", "c/caf-champions-league-2009.html"),
]

SEASON10_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2009-10.html"),
  ("Champions League", "Europe", "32 clubs &#183; 8 groups &#183; knockout from the last 16", "open", "c/champions-league-2009-10.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2009-10.html"),
  ("Egyptian Premier League", "Egypt", "16 clubs &#183; 30 rounds &#183; every result", "open", "c/egyptian-premier-league-2009-10.html"),
  ("FA Cup", "England", "151 matches &#183; first round to the final", "open", "c/fa-cup-2009-10.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2009-10.html"),
  ("Copa del Rey", "Spain", "81 ties &#183; first round to the final", "open", "c/copa-del-rey-2009-10.html"),
  ("Europa League", "Europe", "166 ties &#183; 12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2009-10.html"),
  ("Africa Cup of Nations 2010 finals", "Africa", "Egypt won in Luanda", "open", "c/afcon-2010.html"),
  ("CAF Champions League 2010", "Africa", "56 ties &#183; 2 groups &#183; TP Mazembe won", "open", "c/caf-champions-league-2010.html"),
]

def build_season_2010():
    """The 2009/10 season page, opened with the Premier League."""
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2010_table.json")))
    CLUBGRID_2010 = "".join(
        f'<a class="cglink" href="c/club/pl2010-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON10_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON10_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2009<em>/10</em></h1>
  <div class="comp-sub">The eighth season &#183; England opens, the rest follow</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON10_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Chelsea &#183; 86 pts</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">15 August 2009</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">9 May 2010</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON10_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The Premier League is open: every result, the table after every round, and a page for every club. La Liga, the Egyptian league and the cups follow in the same order as the seasons before, and each opens here as it lands.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archives of the 2009/10 English season. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_2010}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2009/10 — Anno Zero", body, root="", active="season",
               nav_season="season-2009-10.html", nav_label="Season 2009/10",
               foot_season="Season 2009/10", foot_src=SRC_2009)
    open(os.path.join(OUT, "season-2009-10.html"), "w").write(doc)
    print("season 2009/10 built:", open_count, "open")

def build_season_2009():
    """The 2008/09 season page, opened with the Premier League."""
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2009_table.json")))
    CLUBGRID_2009 = "".join(
        f'<a class="cglink" href="c/club/pl2009-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON9_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON9_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2008<em>/09</em></h1>
  <div class="comp-sub">The seventh season &#183; England opens, the rest follow</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON9_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Manchester United &#183; 90 pts</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">16 August 2008</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">24 May 2009</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON9_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The Premier League is open: every result, the table after every round, and a page for every club. La Liga, the Egyptian league and the cups follow in the same order as the seasons before, and each opens here as it lands.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archives of the 2008/09 English season. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_2009}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2008/09 — Anno Zero", body, root="", active="season",
               nav_season="season-2008-09.html", nav_label="Season 2008/09",
               foot_season="Season 2008/09", foot_src=SRC_2008)
    open(os.path.join(OUT, "season-2008-09.html"), "w").write(doc)
    print("season 2008/09 built:", open_count, "open")

def build_season_2008():
    """The 2007/08 season page, opened with the Premier League."""
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2008_table.json")))
    CLUBGRID_2008 = "".join(
        f'<a class="cglink" href="c/club/pl2008-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON8_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON8_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2007<em>/08</em></h1>
  <div class="comp-sub">The sixth season &#183; England is open, Spain and Egypt follow</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON8_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Manchester United &#183; 87 pts</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">11 August 2007</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">11 May 2008</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON8_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The Premier League is open: every result, the table after every round, and a page for every club. La Liga, the Egyptian league and the cups follow in the same order as the seasons before, and each opens here as it lands.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archives of the 2007/08 English season. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_2008}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2007/08 — Anno Zero", body, root="", active="season",
               nav_season="season-2007-08.html", nav_label="Season 2007/08",
               foot_season="Season 2007/08", foot_src=SRC_2007)
    open(os.path.join(OUT, "season-2007-08.html"), "w").write(doc)
    print("season 2007/08 built:", open_count, "open")
def build_season_2004():
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2003_table.json")))
    _e = _j.load(open(os.path.join(OUT, "data", "es2003-04.json")))["table"]
    _g = _j.load(open(os.path.join(OUT, "data", "eg2003-04.json")))["table"]
    CLUBGRID_EG_2004 = "".join(
        f'<a class="cglink" href="c/club/eg2003-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _g)
    CLUBGRID_ES_2004 = "".join(
        f'<a class="cglink" href="c/club/es2003-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _e)
    CLUBGRID_2004 = "".join(
        f'<a class="cglink" href="c/club/pl2003-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON4_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON4_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2003<em>/04</em></h1>
  <div class="comp-sub">The fourth season &#183; England is open, the rest follow</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON4_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Arsenal &#183; 90 pts, unbeaten</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">16 August 2003</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">15 May 2004</div></div>
    <div class="fact"><div class="k">Status</div><div class="v">In build</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON4_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The Premier League is open: all 380 results with scorers, the final table and the table after every round. The rest of the season is being built in the same order as the seasons before it, and each competition opens here as it lands. Nothing is listed as open until it is built.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archive of the 2003/04 English season. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <p class="lede">Each club's page carries all 38 league matches with dates, scores and scorers, the home and away split worked out from them, the biggest win and heaviest defeat, and the manager and captain.</p>
  <div class="clubgrid">{CLUBGRID_2004}</div>
  <div class="sec-head" id="clubpages-es"><div class="no">03</div><h2>The 20 La Liga clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_ES_2004}</div>
  <div class="sec-head" id="clubpages-eg"><div class="no">04</div><h2>The 14 Egyptian clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_EG_2004}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2003/04 — Anno Zero", body, root="", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2003)
    open(os.path.join(OUT, "season-2003-04.html"), "w").write(doc)
    print("season 2003/04 built:", open_count, "open")

def build_season_2003():
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2002_table.json")))
    _e = _j.load(open(os.path.join(OUT, "data", "es2002-03.json")))["table"]
    _g = _j.load(open(os.path.join(OUT, "data", "eg2002-03.json")))["table"]
    CLUBGRID_EG_2003 = "".join(
        f'<a class="cglink" href="c/club/eg2002-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _g)
    CLUBGRID_ES_2003 = "".join(
        f'<a class="cglink" href="c/club/es2002-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _e)
    CLUBGRID_2003 = "".join(
        f'<a class="cglink" href="c/club/pl2002-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON3_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON3_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2002<em>/03</em></h1>
  <div class="comp-sub">The third season &#183; England is open, the rest follow</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON3_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Manchester United &#183; 83 pts</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">17 August 2002</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">11 May 2003</div></div>
    <div class="fact"><div class="k">Status</div><div class="v">In build</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON3_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The Premier League is open: all 380 results with scorers, the final table and the table after every round. The rest of the season is being built in the same order as 2000/01 and 2001/02, and each competition opens here as it lands. Nothing is listed as open until it is built.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archive of the 2002/03 English season. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <p class="lede">Each club's page carries all 38 league matches with dates, scores and scorers, the home and away split worked out from them, the biggest win and heaviest defeat, and the manager and captain.</p>
  <div class="clubgrid">{CLUBGRID_2003}</div>
  <div class="sec-head" id="clubpages-es"><div class="no">03</div><h2>The 20 La Liga clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_ES_2003}</div>
  <div class="sec-head" id="clubpages-eg"><div class="no">04</div><h2>The 14 Egyptian clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_EG_2003}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2002/03 — Anno Zero", body, root="", active="season",
               nav_season="season-2002-03.html", nav_label="Season 2002/03",
               foot_season="Season 2002/03", foot_src="RSSSF archives for the 2002/03 season; each competition page carries its own source note.")
    open(os.path.join(OUT, "season-2002-03.html"), "w").write(doc)
    print("season 2002/03 built:", open_count, "open")


def build_season_2002():
    rows = ""
    for name, region, fmt, st, href in SEASON2_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON2_COMPS if c[3] == "open")
    import json as _j
    _tbl = _j.load(open(os.path.join(OUT, "data", "pl2001_table.json")))
    _tbl_es = _j.load(open(os.path.join(OUT, "data", "es2001-02_table.json")))
    CLUBGRID_ES_2002 = "".join(
        f'<a class="cglink" href="c/club/es2001-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _tbl_es)
    _tbl_eg = _j.load(open(os.path.join(OUT, "data", "eg2001-02.json")))["table"]
    CLUBGRID_EG_2002 = "".join(
        f'<a class="cglink" href="c/club/eg2001-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _tbl_eg)
    CLUBGRID_2002 = "".join(
        f'<a class="cglink" href="c/club/pl2001-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _tbl)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2001<em>/02</em></h1>
  <div class="comp-sub">The second season &#183; England, Spain, Egypt, Europe and Africa are open, the rest follow</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON2_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Arsenal &#183; 87 pts</div></div>
    <div class="fact"><div class="k">La Liga</div><div class="v">Valencia &#183; 75 pts</div></div>
    <div class="fact"><div class="k">Egypt</div><div class="v">Ismaily &#183; 66 pts</div></div>
    <div class="fact"><div class="k">Europe</div><div class="v">Real Madrid</div></div>
    <div class="fact"><div class="k">Africa</div><div class="v">Zamalek</div></div>
    <div class="fact"><div class="k">Status</div><div class="v">In build</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON2_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>All twelve competitions are open. The Premier League and La Liga are complete: all 380 results each, with scorers, the final tables, the table after every round, and all 20 clubs in each. The Egyptian Premier League is complete too: 26 rounds, 182 matches, and a table that reconciles exactly with those results. The Champions League carries both group stages, the knockout rounds and all 40 qualifying ties, with every group table recomputed from its matches. The CAF Champions League carries every tie of the 2002 competition, both group tables and Zamalek's fifth title. The FA Cup, League Cup and Copa del Rey run from their first rounds to their finals, the UEFA Cup carries all 143 ties, and the World Cup and the African Nations Cup carry all 64 and 32 matches. Every club now has its own page: the 20 Premier League clubs, the 20 in La Liga, the 14 Egyptian clubs and the 32 Champions League clubs &#8212; each with its full league record or its Champions League matches, the home and away split and the biggest and heaviest results. What is still thinner than 2000/01: squads with dates of birth and previous clubs, and the summer transfers, are not carried for this season yet, and the La Liga and Egyptian pages say so where the manager is missing too.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archive: the English season, the Spanish season, the Egyptian season and the European and African club competitions of 2001/02. Each competition page carries its own source note, and says where it is single-sourced.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <p class="lede">Each club's page carries all 38 league matches with dates, scores and scorers, the home and away split worked out from them, the biggest win and heaviest defeat, and the manager and captain. Squad lists and transfers for this season are still to come. The same pages exist for La Liga, the Egyptian league and every Champions League club.</p>
  <div class="clubgrid">{CLUBGRID_2002}</div>
  <div class="sec-head" id="clubpages-es"><div class="no">03</div><h2>The 20 La Liga clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_ES_2002}</div>
  <div class="sec-head" id="clubpages-eg"><div class="no">04</div><h2>The 14 Egyptian clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_EG_2002}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2001/02 — Anno Zero", body, root="", active="season",
               nav_season="season-2001-02.html", nav_label="Season 2001/02",
               foot_season=FOOT_2001, foot_src=SRC_2001)
    open(os.path.join(OUT, "season-2001-02.html"), "w").write(doc)
    print("season 2001/02 built:", open_count, "open")


def build_la_liga_season(season_label, rounds_file, out_name, season_page, champion, dates_line):
    import json
    d = json.load(open(os.path.join(OUT, "data", rounds_file)))
    rounds, table = d["rounds"], d["table"]
    # split any block that carries two rounds, then renumber
    fixed = []
    for r in rounds:
        if len(r["matches"]) > 12:
            half = len(r["matches"]) // 2
            fixed.append({"n": 0, "matches": r["matches"][:half]})
            fixed.append({"n": 0, "matches": r["matches"][half:]})
        else:
            fixed.append(r)
    for i, r in enumerate(fixed, 1):
        r["n"] = i
    rounds = fixed
    clubs = sorted(r["team"] for r in table)
    clubgrid = "".join(f'<div class="cg"><div class="cn2">{crest(c, root="../")}<span>{c}</span></div></div>' for c in clubs)
    played, rhtml = [], ""
    for r in rounds:
        for m in r["matches"]:
            played.append(m)
        rows_html, last_d = "", None
        for i, m in enumerate(r["matches"], 1):
            if m["d"] != last_d:
                rows_html += f'<div class="md-div"><span>{m["d"]}</span></div>'
                last_d = m["d"]
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            rows_html += cl_row(i, m["d"], m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        dates = [m["d"] for m in r["matches"] if m["d"]]
        span = dates[0] if len(set(dates)) == 1 else (f"{dates[0]} &#8211; {dates[-1]}" if dates else "")
        rhtml += f"""<details class="rnd" id="r{r['n']}">
        <summary><span class="rn">Round {r['n']}</span><span class="rd">{span}</span><span class="rc">{len(r['matches'])} matches</span></summary>
          <div class="gw-body">{rows_html}
            <div class="tbl-after"><div class="k">The table after round {r['n']}</div>{es_table(es_standings(played))}</div>
          </div>
        </details>"""
    facts = [("Clubs", "20"), ("Rounds", str(len(rounds))), ("Matches", str(len(played))),
             ("Champions", champion), ("Season", dates_line)]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../{season_page}">Season {season_label}</a> <span>/</span> <a href="../{season_page}#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>La<br>Liga</h1>
  <div class="comp-sub">20 clubs &#183; {len(rounds)} rounds &#183; {len(played)} matches &#183; {dates_line}</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="table"><div class="no">01</div><h2>The final table</h2><div class="fill"></div>
    <div class="meta">{champion}</div></div>
  {es_table(table)}
  <div class="sec-head" id="clubs"><div class="no">02</div><h2>The 20 clubs</h2><div class="fill"></div>
    <div class="meta">As they finished</div></div>
  <div class="clubgrid">{clubgrid}</div>
  <div class="sec-head" id="rounds"><div class="no">03</div><h2>The rounds</h2><div class="fill"></div>
    <div class="meta">{len(played)} matches &#183; the table after each round</div></div>
  <div class="rounds">{rhtml}</div>
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All {len(played)} results with dates and scorers, the final table and the table after every round. Not carried yet for this season: the club pages with squads and transfers, attendances, and watch links &#8212; no footage has been checked, so the match rows carry no video rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>All results, dates, scorers and the final table from the RSSSF archive of the 2001/02 Spanish season. Single source so far for this season.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season {season_label}</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../{season_page}" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("La Liga %s — Anno Zero" % season_label, body, root="../", active="season",
               nav_season=season_page, nav_label="Season " + season_label,
               foot_season="Season " + season_label, foot_src=(SRC_2001 if season_label == "2001/02" else (SRC_2002 if season_label == "2002/03" else None)))
    open(os.path.join(OUT, "c", out_name + ".html"), "w").write(doc)
    print(out_name, "built:", len(rounds), "rounds,", len(played), "matches")


def build_league_season(title_html, kicker, rounds_file, out_name, season_page, season_label,
                        champion, dates_line, source_note, comp_sub=None):
    """Generic league page: final table, clubs, rounds with the table after each round."""
    import json
    d = json.load(open(os.path.join(OUT, "data", rounds_file)))
    rounds, table = d["rounds"], d["table"]
    fixed = []
    for r in rounds:
        if len(r["matches"]) > 12:
            half = len(r["matches"]) // 2
            fixed.append({"n": 0, "matches": r["matches"][:half]})
            fixed.append({"n": 0, "matches": r["matches"][half:]})
        else:
            fixed.append(r)
    for i, r in enumerate(fixed, 1):
        r["n"] = i
    rounds = fixed
    clubs = sorted(r["team"] for r in table)
    clubgrid = "".join(f'<div class="cg"><div class="cn2">{crest(c, root="../")}<span>{c}</span></div></div>' for c in clubs)
    played, rhtml = [], ""
    for r in rounds:
        for m in r["matches"]:
            played.append(m)
        rows_html, last_d = "", None
        for i, m in enumerate(r["matches"], 1):
            if m["d"] != last_d:
                rows_html += f'<div class="md-div"><span>{m["d"]}</span></div>'
                last_d = m["d"]
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            rows_html += cl_row(i, m["d"], m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        dates = [m["d"] for m in r["matches"] if m["d"]]
        span = dates[0] if len(set(dates)) == 1 else (f"{dates[0]} &#8211; {dates[-1]}" if dates else "")
        rhtml += f"""<details class="rnd" id="r{r['n']}">
        <summary><span class="rn">Round {r['n']}</span><span class="rd">{span}</span><span class="rc">{len(r['matches'])} matches</span></summary>
          <div class="gw-body">{rows_html}
            <div class="tbl-after"><div class="k">The table after round {r['n']}</div>{es_table(es_standings(played))}</div>
          </div>
        </details>"""
    facts = [("Clubs", str(len(table))), ("Rounds", str(len(rounds))), ("Matches", str(len(played))),
             ("Champions", champion), ("Season", dates_line)]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    sub = comp_sub or f'{len(table)} clubs &#183; {len(rounds)} rounds &#183; {len(played)} matches &#183; {dates_line}'
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../{season_page}">Season {season_label}</a> <span>/</span> <a href="../{season_page}#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>{kicker}</span></div>
  <h1>{title_html}</h1>
  <div class="comp-sub">{sub}</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="table"><div class="no">01</div><h2>The final table</h2><div class="fill"></div>
    <div class="meta">{champion}</div></div>
  {es_table(table)}
  <div class="sec-head" id="clubs"><div class="no">02</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(table)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>
  <div class="sec-head" id="rounds"><div class="no">03</div><h2>The rounds</h2><div class="fill"></div>
    <div class="meta">{len(played)} matches &#183; the table after each round</div></div>
  <div class="rounds">{rhtml}</div>
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All {len(played)} results with dates and scorers, the final table and the table after every round. Not carried yet for this season: club pages with squads and transfers, attendances, and watch links &#8212; no footage has been checked, so no row carries video rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div><p>{source_note}</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season {season_label}</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../{season_page}" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page(title_html.replace("<br>", " ") + " %s — Anno Zero" % season_label, body, root="../", active="season",
               nav_season=season_page, nav_label="Season " + season_label,
               foot_season="Season " + season_label, foot_src=(SRC_2001 if season_label == "2001/02" else (SRC_2002 if season_label == "2002/03" else None)))
    open(os.path.join(OUT, "c", out_name + ".html"), "w").write(doc)
    print(out_name, "built:", len(rounds), "rounds,", len(played), "matches")


def build_cup_season(rounds_file, out_name, season_page, season_label, title_html, kicker,
                     final_line, final_meta, final_scorers, intro, note, source_note):
    import json
    d = json.load(open(os.path.join(OUT, "data", rounds_file)))
    labels = {"Round 1": "First round", "Round 2": "Second round", "Quarterfinals": "Quarter-finals",
              "Semifinals": "Semi-finals"}
    parts = ""
    total = 0
    no = 2
    for r in d:
        if r["name"] == "Final":
            continue
        out = ""
        for i, t in enumerate(r["ties"], 1):
            h, a = t["h"], t["a"]
            l1h, l1a = _sc2(t["l1"]); l2h, l2a = _sc2(t["l2"])
            try:
                hg = int(l1h) + int(l2a); ag = int(l1a) + int(l2h)
                agg = f'{hg}&#8211;{ag}'
            except Exception:
                agg = esc(t["l1"])
            note = f' &#183; {esc(t["note"])}' if t.get("note") else ""
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(h)} v {esc(a)}</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                    + _legrow("first leg", h, a, l1h, l1a)
                    + _legrow("second leg", a, h, l2h, l2a)
                    + '</div>')
        total += len(r["ties"]) * 2
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{labels.get(r["name"], r["name"])}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties</div></div>{out}')
        no += 1
    fin = [r for r in d if r["name"] == "Final"][0]["single"][0]
    fh, fa = fin["score"].split("-")
    fgh, fga = es_scorers(fin["sc"], fh, fa)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; {final_meta}</div>
      <div class="fc-line">
        <div class="fc-t"><span>{esc(fin['h'])}</span>{crest(fin['h'], root="../", cls="fc-cr")}</div>
        <div class="fc-sc">{fh}&#8211;{fa}</div>
        <div class="fc-t">{crest(fin['a'], root="../", cls="fc-cr")}<span>{esc(fin['a'])}</span></div>
      </div>
      <div class="fc-sub">{final_line}</div>
      <div class="fc-goals"><span>{final_scorers}</span></div>
    </div>"""
    clubs = sorted({t["h"] for r in d for t in r["ties"]} | {t["a"] for r in d for t in r["ties"]})
    facts = [("Clubs", str(len(clubs))), ("Matches", str(total + 1)), ("Winner", fin["h"]),
             ("Final", f"{fh}&#8211;{fa} v {fin['a']}"), ("Venue", final_meta)]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../{season_page}">Season {season_label}</a> <span>/</span> <a href="../{season_page}#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>{kicker}</span></div>
  <h1>{title_html}</h1>
  <div class="comp-sub">{total + 1} matches &#183; five rounds &#183; two legs until the final</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">{final_meta}</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">{intro}</p>
  {parts}
  <div class="note" style="margin-top:44px"><div class="k">What is not here</div><p>{note}</p></div>
  <div class="note"><div class="k">Sources</div><p>{source_note}</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season {season_label}</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../{season_page}" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page(title_html.replace("<br>", " ") + " %s — Anno Zero" % season_label, body, root="../", active="season",
               nav_season=season_page, nav_label="Season " + season_label,
               foot_season="Season " + season_label, foot_src=(SRC_2001 if season_label == "2001/02" else (SRC_2002 if season_label == "2002/03" else None)))
    open(os.path.join(OUT, "c", out_name + ".html"), "w").write(doc)
    print(out_name, "built:", total + 1, "matches")



# ---------------------------------------------------------------- decade two (2010/11 - 2019/20)
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripts', 'd2pages.py')).read(),
             'd2pages.py', 'exec'))

OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024}

SEASON11_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 380 results", "open", "c/premier-league-2010-11.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2010-11.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2010-11.html"),
  ("Egyptian Premier League", "Egypt", "16 clubs &#183; final table", "open", "c/egyptian-premier-league-2010-11.html"),
  ("FA Cup", "England", "150 matches &#183; first round to the final", "open", "c/fa-cup-2010-11.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2010-11.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2010-11.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2010-11.html"),
  ("CAF Champions League 2011", "Africa", "Esp&#233;rance (Tunis) &#183; every tie", "open", "c/caf-champions-league-2010-11.html"),
  ("Africa Cup of Nations 2012 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2011():
    d2_season_page(dict(
        out='season-2010-11.html', page_title='Season 2010/11 — Anno Zero',
        season_label='2010/11', season_num='2010<em>/11</em>',
        sub='The eleventh season &#183; every competition from the source',
        facts=[('Competitions open', '9 of 10'), ('Premier League', 'Manchester United &#183; 80 pts'),
               ('Opened', '13 August 2010'), ('Final day', '22 May 2011')],
        comps=SEASON11_COMPS, table_file='', club_prefix='pl2011-',
        stand='Nine of the ten competitions are open: every result the sources carry, every table recomputed from those results. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2010/11'), foot_src=d2_src('2010/11')))


def build_pages_2011():
    d2_pl_grid(dict(
        file='pl2011.json', out='premier-league-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='Premier League 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        sub='20 clubs &#183; 380 matches &#183; 13 August 2010 &#8212; 22 May 2011',
        facts=[('Clubs', '20'), ('Matches', '380, all present'), ('Champions', 'Manchester United &#183; 80 pts'),
               ('Opened', '13 August 2010'), ('Final day', '22 May 2011')],
        note='All 380 results and the final table, recomputed here from those results and equal to the source&#8217;s own table. The source prints this season as a results grid with only the first nine rounds in round-by-round form, so match dates and scorers are carried for those nine rounds and not for the rest; the grid gives every scoreline. Not carried: attendances and watch links.',
        src='Every result and the final table from the RSSSF archive of the 2010/11 English season. Single source.'))
    build_la_liga_season('2010/11', 'es2010-11.json', 'la-liga-2010-11', 'season-2010-11.html',
                         'Barcelona &#183; 96 pts', '28 August 2010 &#8212; 21 May 2011')
    build_league_season('Egyptian<br>Premier League', 'Domestic &#183; Egypt', 'eg2010-11.json',
                        'egyptian-premier-league-2010-11', 'season-2010-11.html', '2010/11',
                        'Al-Ahly &#183; 61 pts', 'August 2010 &#8212; July 2011',
                        'The final table from the RSSSF archive of the 2010/11 Egyptian season. The source carries no match results for this season, only the table, so the page shows the table and says so rather than inventing a round-by-round record.')
    d2_cup(dict(
        file='facup2011.json', out='fa-cup-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='FA Cup 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='150 matches &#183; first round to the final &#183; 6 November 2010 &#8212; 14 May 2011',
        facts=[('Winner', 'Manchester City'), ('Final', '1&#8211;0 v Stoke City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '14 May 2011'), ('Matches', '150')],
        final_meta='Wembley Stadium, London &#183; 14 May 2011',
        lede='Manchester City won the 2011 FA Cup 1&#8211;0 against Stoke City at Wembley, Yaya Tour&#233; scoring on 74 minutes. It was their first major trophy since 1976.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2010/11 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2011.json', out='league-cup-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='League Cup 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='93 matches &#183; first round to the final &#183; 9 August 2010 &#8212; 27 February 2011',
        facts=[('Winner', 'Birmingham City'), ('Final', '2&#8211;1 v Arsenal'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '27 February 2011'), ('Matches', '93')],
        final_meta='Wembley Stadium, London &#183; 27 February 2011',
        lede='Birmingham City won the 2011 League Cup 2&#8211;1 against Arsenal at Wembley, Obafemi Martins scoring the winner in the 89th minute after Robin van Persie had equalised Nikola Zigic&#8217;s opener.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2010/11 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2010-11.json', out='copa-del-rey-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='Copa del Rey 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 21 August 2010 &#8212; 20 April 2011',
        facts=[('Winner', 'Real Madrid'), ('Final', '1&#8211;0 after extra time v Barcelona'),
               ('Venue', 'Estadio Mestalla, Valencia'), ('Date', '20 April 2011')],
        final_meta='Estadio Mestalla, Valencia &#183; 20 April 2011',
        lede='Real Madrid won the 2011 Copa del Rey 1&#8211;0 against Barcelona after extra time at Mestalla, Cristiano Ronaldo heading the only goal on 102 minutes.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with scorers where the source gives them and extra time and penalties as recorded. Not carried: lineups except the final, attendances and video.',
        src='Every result, date and scorer from the RSSSF archive of the 2010/11 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2011.json', out='champions-league-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='Champions League 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 29 June 2010 &#8212; 28 May 2011',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;1 v Manchester United'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '28 May 2011')],
        final_meta='Wembley Stadium, London &#183; 28 May 2011',
        lede='Barcelona won the 2011 Champions League 3&#8211;1 against Manchester United at Wembley, Pedro, Lionel Messi and David Villa scoring after Wayne Rooney had equalised.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2010/11 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2011.json', out='europa-league-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='Europa League 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 1 July 2010 &#8212; 18 May 2011',
        facts=[('Winner', 'FC Porto'), ('Final', '1&#8211;0 v SC Braga'),
               ('Venue', 'Aviva Stadium, Dublin'), ('Date', '18 May 2011')],
        final_meta='Aviva Stadium, Dublin &#183; 18 May 2011',
        lede='FC Porto won the 2011 Europa League 1&#8211;0 against SC Braga in Dublin, Radamel Falcao heading the only goal on 44 minutes.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2010/11 European competitions. Single source.'))


build_season_2011(); build_pages_2011()

SEASON12_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 380 results", "open", "c/premier-league-2011-12.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2011-12.html"),
  ("La Liga", "Spain", "20 clubs &#183; 380 results", "open", "c/la-liga-2011-12.html"),
  ("Egyptian Premier League", "Egypt", "Season abandoned in February 2012", "open", "c/egyptian-premier-league-2011-12.html"),
  ("FA Cup", "England", "151 matches &#183; first round to the final", "open", "c/fa-cup-2011-12.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2011-12.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2011-12.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2011-12.html"),
  ("CAF Champions League 2012", "Africa", "Al-Ahly (Cairo) &#183; every tie", "open", "c/caf-champions-league-2011-12.html"),
  ("Africa Cup of Nations 2012 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2012():
    d2_season_page(dict(
        out='season-2011-12.html', page_title='Season 2011/12 — Anno Zero',
        season_label='2011/12', season_num='2011<em>/12</em>',
        sub='The twelfth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 89 pts'),
               ('Opened', '13 August 2011'), ('Final day', '13 May 2012')],
        comps=SEASON12_COMPS, table_file='', club_prefix='pl2012-',
        stand='Eight of the ten competitions are open. The Egyptian league of this season was abandoned in February 2012 after the Port Said disaster, so its page carries the table as it stood at abandonment and says so. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2011/12'), foot_src=d2_src('2011/12')))


def build_pages_2012():
    d2_pl_grid(dict(
        file='pl2012.json', out='premier-league-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='Premier League 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        sub='20 clubs &#183; 380 matches &#183; 13 August 2011 &#8212; 13 May 2012',
        facts=[('Clubs', '20'), ('Matches', '380, all present'), ('Champions', 'Manchester City &#183; 89 pts'),
               ('Opened', '13 August 2011'), ('Final day', '13 May 2012')],
        note='All 380 results and the final table, recomputed here from those results and equal to the RSSSF table. The RSSSF file for this season carries the table and the cups but no Premier League match list, so the results come from the football-data.co.uk season file; the two agree on the table. Match dates are in that file and are not carried here; scorers are not in it either. Not carried: attendances and watch links.',
        src='Final table from the RSSSF archive of the 2011/12 English season; results from the football-data.co.uk 2011/12 file. Two sources, and the table recomputed from the results matches the RSSSF table.'))
    d2_pl_grid(dict(
        file='es2011-12.json', out='la-liga-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='La Liga 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='Domestic &#183; Spain', title='La<br>Liga',
        sub='20 clubs &#183; 380 matches &#183; 21 August 2011 &#8212; 13 May 2012',
        facts=[('Clubs', '20'), ('Matches', '380, all present'), ('Champions', 'Real Madrid &#183; 100 pts'),
               ('Opened', '21 August 2011'), ('Final day', '13 May 2012')],
        note='All 380 results and the final table, recomputed here from those results and equal to the RSSSF table. The RSSSF file for this season carries the table and the Copa del Rey but no La Liga match list, so the results come from the football-data.co.uk season file; the two agree on the table. Scorers are not in that file. Not carried: attendances and watch links.',
        src='Final table from the RSSSF archive of the 2011/12 Spanish season; results from the football-data.co.uk 2011/12 file. Two sources, and the table recomputed from the results matches the RSSSF table.'))
    d2_table_only(dict(
        file='eg2011-12.json', out='egyptian-premier-league-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='Egyptian Premier League 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Season abandoned in February 2012 &#183; table at abandonment',
        facts=[('Clubs', '19'), ('Status', 'Abandoned'), ('Leader', 'Haras al-Hodoud &#183; 37 pts'),
               ('Games played', '14 to 17, uneven')],
        table_head='The table at abandonment',
        table_meta='As the source prints it &#183; clubs had played between 14 and 17 matches',
        note='The 2011/12 Egyptian Premier League was abandoned in February 2012 after the Port Said stadium disaster, with the season barely half played. The source carries only this table, no match results, and the clubs had played an unequal number of games, so no champion is recorded and no result list is claimed. Nothing here is reconstructed.',
        src='The table at abandonment from the RSSSF archive of the 2011/12 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2012.json', out='fa-cup-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='FA Cup 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='151 matches &#183; first round to the final &#183; 11 November 2011 &#8212; 5 May 2012',
        facts=[('Winner', 'Chelsea'), ('Final', '2&#8211;1 v Liverpool'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '5 May 2012'), ('Matches', '151')],
        final_meta='Wembley Stadium, London &#183; 5 May 2012',
        lede='Chelsea won the 2012 FA Cup 2&#8211;1 against Liverpool at Wembley, Ramires and Didier Drogba scoring before Andy Carroll pulled one back.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2011/12 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2012.json', out='league-cup-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='League Cup 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='93 matches &#183; first round to the final &#183; 9 August 2011 &#8212; 26 February 2012',
        facts=[('Winner', 'Liverpool'), ('Final', '2&#8211;2 after extra time, 3&#8211;2 on penalties v Cardiff City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '26 February 2012'), ('Matches', '93')],
        final_meta='Wembley Stadium, London &#183; 26 February 2012',
        lede='Liverpool won the 2012 League Cup on penalties after a 2&#8211;2 draw with Cardiff City at Wembley, the shoot-out finishing 3&#8211;2.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2011/12 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2011-12.json', out='copa-del-rey-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='Copa del Rey 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 31 August 2011 &#8212; 25 May 2012',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;0 v Athletic Bilbao'),
               ('Venue', 'Estadio Vicente Calder&#243;n, Madrid'), ('Date', '25 May 2012')],
        final_meta='Estadio Vicente Calder&#243;n, Madrid &#183; 25 May 2012',
        lede='Barcelona won the 2012 Copa del Rey 3&#8211;0 against Athletic Bilbao in Madrid, Pedro scoring twice and Lionel Messi once.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2011/12 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2012.json', out='champions-league-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='Champions League 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 28 June 2011 &#8212; 19 May 2012',
        facts=[('Winner', 'Chelsea'), ('Final', '1&#8211;1 after extra time, 4&#8211;3 on penalties v Bayern M&#252;nchen'),
               ('Venue', 'Allianz Arena, M&#252;nchen'), ('Date', '19 May 2012')],
        final_meta='Allianz Arena, M&#252;nchen &#183; 19 May 2012',
        lede='Chelsea won the 2012 Champions League on penalties after a 1&#8211;1 draw with Bayern M&#252;nchen in Munich, Didier Drogba equalising in the 89th minute and scoring the decisive penalty.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2011/12 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2012.json', out='europa-league-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='Europa League 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 30 June 2011 &#8212; 9 May 2012',
        facts=[('Winner', 'Atl&#233;tico Madrid'), ('Final', '3&#8211;0 v Athletic Bilbao'),
               ('Venue', 'Arena Na&#539;ional&#259;, Bucure&#537;ti'), ('Date', '9 May 2012')],
        final_meta='Arena Na&#539;ional&#259;, Bucure&#537;ti &#183; 9 May 2012',
        lede='Atl&#233;tico Madrid won the 2012 Europa League 3&#8211;0 against Athletic Bilbao in Bucharest, Radamel Falcao scoring twice and Diego once.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2011/12 European competitions. Single source.'))


build_season_2012(); build_pages_2012()

SEASON13_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2012-13.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2012-13.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2012-13.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2012-13.html"),
  ("FA Cup", "England", "156 matches &#183; first round to the final", "open", "c/fa-cup-2012-13.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2012-13.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2012-13.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2012-13.html"),
  ("CAF Champions League 2013", "Africa", "Al-Ahly (Cairo) &#183; every tie", "open", "c/caf-champions-league-2012-13.html"),
  ("Africa Cup of Nations 2013 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2013():
    d2_season_page(dict(
        out='season-2012-13.html', page_title='Season 2012/13 — Anno Zero',
        season_label='2012/13', season_num='2012<em>/13</em>',
        sub='The thirteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester United &#183; 89 pts'),
               ('Opened', '18 August 2012'), ('Final day', '19 May 2013')],
        comps=SEASON13_COMPS, table_file='', club_prefix='pl2013-',
        stand='Eight of the ten competitions are open, with the full round-by-round record for the Premier League and La Liga. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2012/13'), foot_src=d2_src('2012/13')))


def build_pages_2013():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2013.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2013_rounds.json'), 'w'), indent=1)
    build_pl_season('2012/13', 'pl2013_rounds.json', 'pl2013_table.json', 'premier-league-2012-13',
                    'season-2012-13.html', '18 August 2012', '19 May 2013', 'Manchester United')
    build_la_liga_season('2012/13', 'es2012-13.json', 'la-liga-2012-13', 'season-2012-13.html',
                         'Barcelona &#183; 100 pts', '18 August 2012 &#8212; 1 June 2013')
    d2_gap_page(dict(
        out='egyptian-premier-league-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='Egyptian Premier League 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Season abandoned in July 2013 &#183; two group tables in the source',
        facts=[('Status', 'Abandoned'), ('Reason', 'Political unrest, July 2013'), ('Format', 'Two groups')],
        note='The 2012/13 Egyptian Premier League was abandoned in July 2013 after political unrest, with the clubs split into two groups and no champion declared. The source prints a table for each group and a partial match list; because the two groups played different numbers of games and the season has no final standings, this page carries no table rather than one that would misrepresent the season. The source page holds both group tables.',
        src='RSSSF archive of the 2012/13 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2013.json', out='fa-cup-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='FA Cup 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='156 matches &#183; first round to the final &#183; 2 November 2012 &#8212; 11 May 2013',
        facts=[('Winner', 'Wigan Athletic'), ('Final', '1&#8211;0 v Manchester City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '11 May 2013'), ('Matches', '156')],
        final_meta='Wembley Stadium, London &#183; 11 May 2013',
        lede='Wigan Athletic won the 2013 FA Cup 1&#8211;0 against Manchester City at Wembley, Ben Watson heading the winner in the 91st minute, days before the club was relegated.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2012/13 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2013.json', out='league-cup-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='League Cup 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='93 matches &#183; first round to the final &#183; 11 August 2012 &#8212; 24 February 2013',
        facts=[('Winner', 'Swansea City'), ('Final', '5&#8211;0 v Bradford City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '24 February 2013'), ('Matches', '93')],
        final_meta='Wembley Stadium, London &#183; 24 February 2013',
        lede='Swansea City won the 2013 League Cup 5&#8211;0 against Bradford City at Wembley, the biggest final win in the competition&#8217;s history.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2012/13 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2012-13.json', out='copa-del-rey-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='Copa del Rey 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 29 August 2012 &#8212; 17 May 2013',
        facts=[('Winner', 'Atl&#233;tico Madrid'), ('Final', '2&#8211;1 after extra time v Real Madrid'),
               ('Venue', 'Estadio Santiago Bernab&#233;u, Madrid'), ('Date', '17 May 2013')],
        final_meta='Estadio Santiago Bernab&#233;u, Madrid &#183; 17 May 2013',
        lede='Atl&#233;tico Madrid won the 2013 Copa del Rey 2&#8211;1 against Real Madrid after extra time at the Bernab&#233;u, Miranda scoring the winner in the 99th minute.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2012/13 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2013.json', out='champions-league-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='Champions League 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 3 July 2012 &#8212; 25 May 2013',
        facts=[('Winner', 'Bayern M&#252;nchen'), ('Final', '2&#8211;1 v Borussia Dortmund'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '25 May 2013')],
        final_meta='Wembley Stadium, London &#183; 25 May 2013',
        lede='Bayern M&#252;nchen won the 2013 Champions League 2&#8211;1 against Borussia Dortmund at Wembley, Arjen Robben scoring the winner in the 89th minute.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2012/13 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2013.json', out='europa-league-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='Europa League 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 3 July 2012 &#8212; 15 May 2013',
        facts=[('Winner', 'Chelsea'), ('Final', '2&#8211;1 v SL Benfica'),
               ('Venue', 'Amsterdam ArenA, Amsterdam'), ('Date', '15 May 2013')],
        final_meta='Amsterdam ArenA, Amsterdam &#183; 15 May 2013',
        lede='Chelsea won the 2013 Europa League 2&#8211;1 against Benfica in Amsterdam, Branislav Ivanovic heading the winner in the third minute of stoppage time.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2012/13 European competitions. Single source.'))


build_season_2013(); build_pages_2013()

SEASON14_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2013-14.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2013-14.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2013-14.html"),
  ("Egyptian Premier League", "Egypt", "Partial source", "open", "c/egyptian-premier-league-2013-14.html"),
  ("FA Cup", "England", "149 matches &#183; first round to the final", "open", "c/fa-cup-2013-14.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2013-14.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2013-14.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2013-14.html"),
  ("CAF Champions League 2014", "Africa", "ES S&#233;tif &#183; every tie", "open", "c/caf-champions-league-2013-14.html"),
  ("Africa Cup of Nations 2015 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2014():
    d2_season_page(dict(
        out='season-2013-14.html', page_title='Season 2013/14 — Anno Zero',
        season_label='2013/14', season_num='2013<em>/14</em>',
        sub='The fourteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 86 pts'),
               ('Opened', '17 August 2013'), ('Final day', '11 May 2014')],
        comps=SEASON14_COMPS, table_file='', club_prefix='pl2014-',
        stand='Eight of the ten competitions are open, with the full round-by-round record for the Premier League and La Liga. The Egyptian file for this season carries only part of the match list, so that page says what it holds rather than printing an incomplete table.',
        src=d2_src('2013/14'), foot_src=d2_src('2013/14')))


def build_pages_2014():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2014.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2014_rounds.json'), 'w'), indent=1)
    build_pl_season('2013/14', 'pl2014_rounds.json', 'pl2014_table.json', 'premier-league-2013-14',
                    'season-2013-14.html', '17 August 2013', '11 May 2014', 'Manchester City')
    build_la_liga_season('2013/14', 'es2013-14.json', 'la-liga-2013-14', 'season-2013-14.html',
                         'Atl&#233;tico Madrid &#183; 90 pts', '17 August 2013 &#8212; 18 May 2014')
    d2_gap_page(dict(
        out='egyptian-premier-league-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='Egyptian Premier League 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Partial source &#183; the file carries part of the match list and an incomplete table',
        facts=[('Status', 'Partial source'), ('Matches in the source', '226'), ('Table', 'Not printed')],
        note='The RSSSF file for the 2013/14 Egyptian season carries part of the match list and a table with only two rows in it, so this page prints no table rather than an incomplete one. The results that are in the source are on the source page; a fuller Egyptian source is needed before this season can be shown properly.',
        src='RSSSF archive of the 2013/14 Egyptian season. Single source, and incomplete for this season.'))
    d2_cup(dict(
        file='facup2014.json', out='fa-cup-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='FA Cup 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='149 matches &#183; first round to the final &#183; 8 November 2013 &#8212; 17 May 2014',
        facts=[('Winner', 'Arsenal'), ('Final', '3&#8211;2 after extra time v Hull City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '17 May 2014'), ('Matches', '149')],
        final_meta='Wembley Stadium, London &#183; 17 May 2014',
        lede='Arsenal won the 2014 FA Cup 3&#8211;2 after extra time against Hull City at Wembley, coming back from two goals down inside the first nine minutes, Aaron Ramsey scoring the winner in the 109th minute.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2013/14 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2014.json', out='league-cup-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='League Cup 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='93 matches &#183; first round to the final &#183; 5 August 2013 &#8212; 2 March 2014',
        facts=[('Winner', 'Manchester City'), ('Final', '3&#8211;1 v Sunderland'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '2 March 2014'), ('Matches', '93')],
        final_meta='Wembley Stadium, London &#183; 2 March 2014',
        lede='Manchester City won the 2014 League Cup 3&#8211;1 against Sunderland at Wembley, coming from behind with goals from Yaya Toure, Aleksandar Kolarov and Jesus Navas.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2013/14 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2013-14.json', out='copa-del-rey-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='Copa del Rey 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 4 September 2013 &#8212; 16 April 2014',
        facts=[('Winner', 'Real Madrid'), ('Final', '2&#8211;1 v Barcelona'),
               ('Venue', 'Estadio Mestalla, Valencia'), ('Date', '16 April 2014')],
        final_meta='Estadio Mestalla, Valencia &#183; 16 April 2014',
        lede='Real Madrid won the 2014 Copa del Rey 2&#8211;1 against Barcelona at Mestalla, Gareth Bale scoring the winner on 85 minutes.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2013/14 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2014.json', out='champions-league-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='Champions League 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 2 July 2013 &#8212; 24 May 2014',
        facts=[('Winner', 'Real Madrid'), ('Final', '4&#8211;1 after extra time v Atl&#233;tico Madrid'),
               ('Venue', 'Est&#225;dio da Luz, Lisboa'), ('Date', '24 May 2014')],
        final_meta='Est&#225;dio da Luz, Lisboa &#183; 24 May 2014',
        lede='Real Madrid won the 2014 Champions League 4&#8211;1 after extra time against Atl&#233;tico Madrid in Lisbon, Sergio Ramos equalising in stoppage time before Bale, Marcelo and Ronaldo settled it.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2013/14 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2014.json', out='europa-league-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='Europa League 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 2 July 2013 &#8212; 14 May 2014',
        facts=[('Winner', 'Sevilla FC'), ('Final', '0&#8211;0, 4&#8211;2 on penalties v SL Benfica'),
               ('Venue', 'Juventus Stadium, Torino'), ('Date', '14 May 2014')],
        final_meta='Juventus Stadium, Torino &#183; 14 May 2014',
        lede='Sevilla won the 2014 Europa League on penalties after a goalless final with Benfica in Turin, the shoot-out finishing 4&#8211;2.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2013/14 European competitions. Single source.'))


build_season_2014(); build_pages_2014()

SEASON15_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2014-15.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2014-15.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2014-15.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2014-15.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2014-15.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2014-15.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2014-15.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2014-15.html"),
  ("CAF Champions League 2015", "Africa", "TP Mazembe &#183; every tie", "open", "c/caf-champions-league-2014-15.html"),
  ("Africa Cup of Nations 2015 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2015():
    d2_season_page(dict(
        out='season-2014-15.html', page_title='Season 2014/15 — Anno Zero',
        season_label='2014/15', season_num='2014<em>/15</em>',
        sub='The fifteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Chelsea &#183; 87 pts'),
               ('Opened', '16 August 2014'), ('Final day', '24 May 2015')],
        comps=SEASON15_COMPS, table_file='', club_prefix='pl2015-',
        stand='Eight of the ten competitions are open, with the full round-by-round record for the Premier League and La Liga. The Egyptian page carries the source&#8217;s final table with a note on its match list.',
        src=d2_src('2014/15'), foot_src=d2_src('2014/15')))


def build_pages_2015():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2015.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2015_rounds.json'), 'w'), indent=1)
    build_pl_season('2014/15', 'pl2015_rounds.json', 'pl2015_table.json', 'premier-league-2014-15',
                    'season-2014-15.html', '16 August 2014', '24 May 2015', 'Chelsea')
    build_la_liga_season('2014/15', 'es2014-15.json', 'la-liga-2014-15', 'season-2014-15.html',
                         'Barcelona &#183; 94 pts', '23 August 2014 &#8212; 23 May 2015')
    d2_table_only(dict(
        file='eg2014-15.json', out='egyptian-premier-league-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='Egyptian Premier League 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; 20 clubs &#183; the source&#8217;s match list is incomplete',
        facts=[('Clubs', '20'), ('Champion', 'Zamalek'), ('Season', '2014/15')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2014/15 Egyptian season prints it. That file&#8217;s match list is incomplete, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2014/15 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2015.json', out='fa-cup-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='FA Cup 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 7 November 2014 &#8212; 30 May 2015',
        facts=[('Winner', 'Arsenal'), ('Final', '4&#8211;0 v Aston Villa'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '30 May 2015')],
        final_meta='Wembley Stadium, London &#183; 30 May 2015',
        lede='Arsenal won the 2015 FA Cup 4&#8211;0 against Aston Villa at Wembley, Theo Walcott, Alexis Sanchez, Per Mertesacker and Olivier Giroud scoring.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2014/15 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2015.json', out='league-cup-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='League Cup 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 11 August 2014 &#8212; 1 March 2015',
        facts=[('Winner', 'Chelsea'), ('Final', '2&#8211;0 v Tottenham Hotspur'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '1 March 2015')],
        final_meta='Wembley Stadium, London &#183; 1 March 2015',
        lede='Chelsea won the 2015 League Cup 2&#8211;0 against Tottenham Hotspur at Wembley, John Terry and Diego Costa scoring.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2014/15 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2014-15.json', out='copa-del-rey-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='Copa del Rey 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 3 September 2014 &#8212; 30 May 2015',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;1 v Athletic Bilbao'),
               ('Venue', 'Camp Nou, Barcelona'), ('Date', '30 May 2015')],
        final_meta='Camp Nou, Barcelona &#183; 30 May 2015',
        lede='Barcelona won the 2015 Copa del Rey 3&#8211;1 against Athletic Bilbao at the Camp Nou, Lionel Messi scoring twice and Neymar once.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2014/15 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2015.json', out='champions-league-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='Champions League 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 1 July 2014 &#8212; 6 June 2015',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;1 v Juventus'),
               ('Venue', 'Olympiastadion, Berlin'), ('Date', '6 June 2015')],
        final_meta='Olympiastadion, Berlin &#183; 6 June 2015',
        lede='Barcelona won the 2015 Champions League 3&#8211;1 against Juventus in Berlin, Rakitic, Suarez and Neymar scoring.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2014/15 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2015.json', out='europa-league-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='Europa League 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 1 July 2014 &#8212; 27 May 2015',
        facts=[('Winner', 'Sevilla FC'), ('Final', '3&#8211;2 v Dnipro Dnipropetrovsk'),
               ('Venue', 'Stadion Narodowy, Warszawa'), ('Date', '27 May 2015')],
        final_meta='Stadion Narodowy, Warszawa &#183; 27 May 2015',
        lede='Sevilla won the 2015 Europa League 3&#8211;2 against Dnipro Dnipropetrovsk in Warsaw, Carlos Bacca scoring twice.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2014/15 European competitions. Single source.'))


build_season_2015(); build_pages_2015()

SEASON16_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2015-16.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2015-16.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2015-16.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2015-16.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2015-16.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2015-16.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2015-16.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2015-16.html"),
  ("CAF Champions League 2016", "Africa", "Mamelodi Sundowns &#183; every tie", "open", "c/caf-champions-league-2015-16.html"),
  ("Africa Cup of Nations 2017 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2016():
    d2_season_page(dict(
        out='season-2015-16.html', page_title='Season 2015/16 — Anno Zero',
        season_label='2015/16', season_num='2015<em>/16</em>',
        sub='The sixteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Leicester City &#183; 81 pts'),
               ('Opened', '8 August 2015'), ('Final day', '15 May 2016')],
        comps=SEASON16_COMPS, table_file='', club_prefix='pl2016-',
        stand='Eight of the ten competitions are open, with the full round-by-round record for the Premier League and La Liga. The Egyptian page carries the source&#8217;s final table with a note on its match list.',
        src=d2_src('2015/16'), foot_src=d2_src('2015/16')))


def build_pages_2016():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2016.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2016_rounds.json'), 'w'), indent=1)
    build_pl_season('2015/16', 'pl2016_rounds.json', 'pl2016_table.json', 'premier-league-2015-16',
                    'season-2015-16.html', '8 August 2015', '15 May 2016', 'Leicester City')
    build_la_liga_season('2015/16', 'es2015-16.json', 'la-liga-2015-16', 'season-2015-16.html',
                         'Barcelona &#183; 91 pts', '21 August 2015 &#8212; 15 May 2016')
    d2_table_only(dict(
        file='eg2015-16.json', out='egyptian-premier-league-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='Egyptian Premier League 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is one round short',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2015/16')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2015/16 Egyptian season prints it. The match list in that file is one round short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2015/16 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2016.json', out='fa-cup-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='FA Cup 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 6 November 2015 &#8212; 21 May 2016',
        facts=[('Winner', 'Manchester United'), ('Final', '2&#8211;1 after extra time v Crystal Palace'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '21 May 2016')],
        final_meta='Wembley Stadium, London &#183; 21 May 2016',
        lede='Manchester United won the 2016 FA Cup 2&#8211;1 after extra time against Crystal Palace at Wembley, Jesse Lingard scoring the winner in the 110th minute.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2015/16 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2016.json', out='league-cup-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='League Cup 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 11 August 2015 &#8212; 28 February 2016',
        facts=[('Winner', 'Manchester City'), ('Final', '1&#8211;1 after extra time, 3&#8211;1 on penalties v Liverpool'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '28 February 2016')],
        final_meta='Wembley Stadium, London &#183; 28 February 2016',
        lede='Manchester City won the 2016 League Cup on penalties after a 1&#8211;1 draw with Liverpool at Wembley, the shoot-out finishing 3&#8211;1.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2015/16 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2015-16.json', out='copa-del-rey-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='Copa del Rey 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 2 September 2015 &#8212; 22 May 2016',
        facts=[('Winner', 'Barcelona'), ('Final', '2&#8211;0 after extra time v Sevilla FC'),
               ('Venue', 'Estadio Vicente Calder&#243;n, Madrid'), ('Date', '22 May 2016')],
        final_meta='Estadio Vicente Calder&#243;n, Madrid &#183; 22 May 2016',
        lede='Barcelona won the 2016 Copa del Rey 2&#8211;0 after extra time against Sevilla in Madrid, Jordi Alba and Neymar scoring in the second period of extra time.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2015/16 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2016.json', out='champions-league-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='Champions League 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 30 June 2015 &#8212; 28 May 2016',
        facts=[('Winner', 'Real Madrid'), ('Final', '1&#8211;1 after extra time, 5&#8211;3 on penalties v Atl&#233;tico Madrid'),
               ('Venue', 'San Siro, Milano'), ('Date', '28 May 2016')],
        final_meta='San Siro, Milano &#183; 28 May 2016',
        lede='Real Madrid won the 2016 Champions League on penalties after a 1&#8211;1 draw with Atl&#233;tico Madrid in Milan, Cristiano Ronaldo scoring the decisive penalty.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. Where the source&#8217;s own table disagrees with its results, the page says so on the group phase heading rather than quietly correcting it. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2015/16 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2016.json', out='europa-league-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='Europa League 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 30 June 2015 &#8212; 18 May 2016',
        facts=[('Winner', 'Sevilla FC'), ('Final', '3&#8211;1 v Liverpool'),
               ('Venue', 'Sankt Jakob Park, Basel'), ('Date', '18 May 2016')],
        final_meta='Sankt Jakob Park, Basel &#183; 18 May 2016',
        lede='Sevilla won the 2016 Europa League 3&#8211;1 against Liverpool in Basel, coming from behind with goals from Kevin Gameiro and two from Coke.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2015/16 European competitions. Single source.'))


build_season_2016(); build_pages_2016()

SEASON17_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2016-17.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2016-17.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2016-17.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2016-17.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2016-17.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2016-17.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2016-17.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2016-17.html"),
  ("CAF Champions League 2017", "Africa", "WAC Casablanca &#183; every tie", "open", "c/caf-champions-league-2016-17.html"),
  ("Africa Cup of Nations 2017 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2017():
    d2_season_page(dict(
        out='season-2016-17.html', page_title='Season 2016/17 — Anno Zero',
        season_label='2016/17', season_num='2016<em>/17</em>',
        sub='The seventeenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Chelsea &#183; 93 pts'),
               ('Opened', '13 August 2016'), ('Final day', '21 May 2017')],
        comps=SEASON17_COMPS, table_file='', club_prefix='pl2017-',
        stand='Eight of the ten competitions are open, with the full round-by-round record for the Premier League and La Liga. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2016/17'), foot_src=d2_src('2016/17')))


def build_pages_2017():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2017.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2017_rounds.json'), 'w'), indent=1)
    build_pl_season('2016/17', 'pl2017_rounds.json', 'pl2017_table.json', 'premier-league-2016-17',
                    'season-2016-17.html', '13 August 2016', '21 May 2017', 'Chelsea')
    build_la_liga_season('2016/17', 'es2016-17.json', 'la-liga-2016-17', 'season-2016-17.html',
                         'Real Madrid &#183; 93 pts', '19 August 2016 &#8212; 21 May 2017')
    d2_table_only(dict(
        file='eg2016-17.json', out='egyptian-premier-league-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='Egyptian Premier League 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is one round short',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2016/17')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2016/17 Egyptian season prints it. The match list in that file is short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2016/17 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2017.json', out='fa-cup-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='FA Cup 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 4 November 2016 &#8212; 27 May 2017',
        facts=[('Winner', 'Arsenal'), ('Final', '2&#8211;1 v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '27 May 2017')],
        final_meta='Wembley Stadium, London &#183; 27 May 2017',
        lede='Arsenal won the 2017 FA Cup 2&#8211;1 against Chelsea at Wembley, Aaron Ramsey scoring the winner on 79 minutes.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2016/17 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2017.json', out='league-cup-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='League Cup 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 9 August 2016 &#8212; 26 February 2017',
        facts=[('Winner', 'Manchester United'), ('Final', '3&#8211;2 v Southampton'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '26 February 2017')],
        final_meta='Wembley Stadium, London &#183; 26 February 2017',
        lede='Manchester United won the 2017 League Cup 3&#8211;2 against Southampton at Wembley, Zlatan Ibrahimovic scoring the winner in the 87th minute.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2016/17 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2016-17.json', out='copa-del-rey-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='Copa del Rey 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 31 August 2016 &#8212; 27 May 2017',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;1 v Deportivo Alav&#233;s'),
               ('Venue', 'Estadio Vicente Calder&#243;n, Madrid'), ('Date', '27 May 2017')],
        final_meta='Estadio Vicente Calder&#243;n, Madrid &#183; 27 May 2017',
        lede='Barcelona won the 2017 Copa del Rey 3&#8211;1 against Alav&#233;s in Madrid, Lionel Messi, Neymar and Paco Alcacer scoring.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2016/17 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2017.json', out='champions-league-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='Champions League 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 28 June 2016 &#8212; 3 June 2017',
        facts=[('Winner', 'Real Madrid'), ('Final', '4&#8211;1 v Juventus'),
               ('Venue', 'Millennium Stadium, Cardiff'), ('Date', '3 June 2017')],
        final_meta='Millennium Stadium, Cardiff &#183; 3 June 2017',
        lede='Real Madrid won the 2017 Champions League 4&#8211;1 against Juventus in Cardiff, Cristiano Ronaldo scoring twice.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2016/17 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2017.json', out='europa-league-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='Europa League 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 30 June 2016 &#8212; 24 May 2017',
        facts=[('Winner', 'Manchester United'), ('Final', '2&#8211;0 v Ajax'),
               ('Venue', 'Friends Arena, Solna'), ('Date', '24 May 2017')],
        final_meta='Friends Arena, Solna &#183; 24 May 2017',
        lede='Manchester United won the 2017 Europa League 2&#8211;0 against Ajax in Stockholm, Paul Pogba and Henrikh Mkhitaryan scoring.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2016/17 European competitions. Single source.'))


build_season_2017(); build_pages_2017()

SEASON18_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2017-18.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2017-18.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2017-18.html"),
  ("Egyptian Premier League", "Egypt", "18 clubs &#183; 306 matches &#183; every result", "open", "c/egyptian-premier-league-2017-18.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2017-18.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2017-18.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2017-18.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2017-18.html"),
  ("CAF Champions League 2018", "Africa", "Esp&#233;rance (Tunis) &#183; every tie", "open", "c/caf-champions-league-2017-18.html"),
  ("Africa Cup of Nations 2019 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2018():
    d2_season_page(dict(
        out='season-2017-18.html', page_title='Season 2017/18 — Anno Zero',
        season_label='2017/18', season_num='2017<em>/18</em>',
        sub='The eighteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 100 pts'),
               ('Opened', '11 August 2017'), ('Final day', '13 May 2018')],
        comps=SEASON18_COMPS, table_file='', club_prefix='pl2018-',
        stand='Eight of the ten competitions are open. The Egyptian league is open with all 306 results and its table recomputed from them. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2017/18'), foot_src=d2_src('2017/18')))


def build_pages_2018():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2018.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2018_rounds.json'), 'w'), indent=1)
    build_pl_season('2017/18', 'pl2018_rounds.json', 'pl2018_table.json', 'premier-league-2017-18',
                    'season-2017-18.html', '11 August 2017', '13 May 2018', 'Manchester City')
    build_la_liga_season('2017/18', 'es2017-18.json', 'la-liga-2017-18', 'season-2017-18.html',
                         'Barcelona &#183; 93 pts', '18 August 2017 &#8212; 20 May 2018')
    _eg = _j.load(open(os.path.join(OUT, 'data', 'eg2017-18.json')))
    for _r2 in _eg['rounds']:
        for _m in _r2['matches']:
            _m['hg'] = _m.get('hg', _m.get('hs'))
            _m['ag'] = _m.get('ag', _m.get('as_'))
    _j.dump(_eg, open(os.path.join(OUT, 'data', 'eg2017-18b.json'), 'w'), indent=1, ensure_ascii=False)
    _ch = f"{_eg['table'][0]['team']} &#183; {_eg['table'][0]['pts']} pts"
    build_league_season('Egyptian<br>Premier League', 'Domestic &#183; Egypt', 'eg2017-18b.json',
                        'egyptian-premier-league-2017-18', 'season-2017-18.html', '2017/18',
                        _ch, 'September 2017 &#8212; May 2018',
                        'All 306 results, their dates and the final table from the RSSSF archive of the 2017/18 Egyptian season. The table here reconciles exactly with those results. Single source for this season.')
    d2_cup(dict(
        file='facup2018.json', out='fa-cup-2017-18.html', season_page='season-2017-18.html',
        season_label='2017/18', page_title='FA Cup 2017/18 — Anno Zero', foot_src=d2_src('2017/18'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 3 November 2017 &#8212; 19 May 2018',
        facts=[('Winner', 'Chelsea'), ('Final', '1&#8211;0 v Manchester United'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '19 May 2018')],
        final_meta='Wembley Stadium, London &#183; 19 May 2018',
        lede='Chelsea won the 2018 FA Cup 1&#8211;0 against Manchester United at Wembley, Eden Hazard scoring from the penalty spot on 22 minutes.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2017/18 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2018.json', out='league-cup-2017-18.html', season_page='season-2017-18.html',
        season_label='2017/18', page_title='League Cup 2017/18 — Anno Zero', foot_src=d2_src('2017/18'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 8 August 2017 &#8212; 25 February 2018',
        facts=[('Winner', 'Manchester City'), ('Final', '3&#8211;0 v Arsenal'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '25 February 2018')],
        final_meta='Wembley Stadium, London &#183; 25 February 2018',
        lede='Manchester City won the 2018 League Cup 3&#8211;0 against Arsenal at Wembley, Sergio Aguero, Vincent Kompany and David Silva scoring.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2017/18 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2017-18.json', out='copa-del-rey-2017-18.html', season_page='season-2017-18.html',
        season_label='2017/18', page_title='Copa del Rey 2017/18 — Anno Zero', foot_src=d2_src('2017/18'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 30 August 2017 &#8212; 21 April 2018',
        facts=[('Winner', 'Barcelona'), ('Final', '5&#8211;0 v Sevilla FC'),
               ('Venue', 'Estadio Metropolitano, Madrid'), ('Date', '21 April 2018')],
        final_meta='Estadio Metropolitano, Madrid &#183; 21 April 2018',
        lede='Barcelona won the 2018 Copa del Rey 5&#8211;0 against Sevilla in Madrid, Luis Suarez scoring twice and Lionel Messi, Andres Iniesta and Philippe Coutinho once each.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2017/18 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2018.json', out='champions-league-2017-18.html', season_page='season-2017-18.html',
        season_label='2017/18', page_title='Champions League 2017/18 — Anno Zero', foot_src=d2_src('2017/18'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 27 June 2017 &#8212; 26 May 2018',
        facts=[('Winner', 'Real Madrid'), ('Final', '3&#8211;1 v Liverpool'),
               ('Venue', 'Olimpiyskiy Stadium, Kyiv'), ('Date', '26 May 2018')],
        final_meta='Olimpiyskiy Stadium, Kyiv &#183; 26 May 2018',
        lede='Real Madrid won the 2018 Champions League 3&#8211;1 against Liverpool in Kyiv, Gareth Bale scoring twice after coming on as a substitute.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2017/18 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2018.json', out='europa-league-2017-18.html', season_page='season-2017-18.html',
        season_label='2017/18', page_title='Europa League 2017/18 — Anno Zero', foot_src=d2_src('2017/18'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 29 June 2017 &#8212; 16 May 2018',
        facts=[('Winner', 'Atl&#233;tico Madrid'), ('Final', '3&#8211;0 v Olympique Marseille'),
               ('Venue', 'Parc Olympique Lyonnais, Lyon'), ('Date', '16 May 2018')],
        final_meta='Parc Olympique Lyonnais, Lyon &#183; 16 May 2018',
        lede='Atl&#233;tico Madrid won the 2018 Europa League 3&#8211;0 against Marseille in Lyon, Antoine Griezmann scoring twice and Gabi once.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2017/18 European competitions. Single source.'))


build_season_2018(); build_pages_2018()

SEASON19_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2018-19.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2018-19.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2018-19.html"),
  ("Egyptian Premier League", "Egypt", "18 clubs &#183; 306 matches", "open", "c/egyptian-premier-league-2018-19.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2018-19.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2018-19.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2018-19.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2018-19.html"),
  ("CAF Champions League 2018/19", "Africa", "Esp&#233;rance (Tunis) &#183; every tie", "open", "c/caf-champions-league-2018-19.html"),
  ("Africa Cup of Nations 2019 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2019():
    d2_season_page(dict(
        out='season-2018-19.html', page_title='Season 2018/19 — Anno Zero',
        season_label='2018/19', season_num='2018<em>/19</em>',
        sub='The nineteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 98 pts'),
               ('Opened', '10 August 2018'), ('Final day', '12 May 2019')],
        comps=SEASON19_COMPS, table_file='', club_prefix='pl2019-',
        stand='Eight of the ten competitions are open. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2018/19'), foot_src=d2_src('2018/19')))


def build_pages_2019():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2019.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2019_rounds.json'), 'w'), indent=1)
    build_pl_season('2018/19', 'pl2019_rounds.json', 'pl2019_table.json', 'premier-league-2018-19',
                    'season-2018-19.html', '10 August 2018', '12 May 2019', 'Manchester City')
    build_la_liga_season('2018/19', 'es2018-19.json', 'la-liga-2018-19', 'season-2018-19.html',
                         'Barcelona &#183; 87 pts', '17 August 2018 &#8212; 19 May 2019')
    _eg = _j.load(open(os.path.join(OUT, 'data', 'eg2018-19.json')))
    for _r2 in _eg['rounds']:
        for _m in _r2['matches']:
            _m['hg'] = _m.get('hg', _m.get('hs'))
            _m['ag'] = _m.get('ag', _m.get('as_'))
    _j.dump(_eg, open(os.path.join(OUT, 'data', 'eg2018-19b.json'), 'w'), indent=1, ensure_ascii=False)
    _ch = f"{_eg['table'][0]['team']} &#183; {_eg['table'][0]['pts']} pts"
    build_league_season('Egyptian<br>Premier League', 'Domestic &#183; Egypt', 'eg2018-19b.json',
                        'egyptian-premier-league-2018-19', 'season-2018-19.html', '2018/19',
                        _ch, 'August 2018 &#8212; May 2019',
                        'All 306 results and the final table from the RSSSF archive of the 2018/19 Egyptian season. One club in the source table, Nogoom al-Mostaqbal, has no matches in that file&#8217;s match list, so its row comes from the source table alone and the page says so. Single source for this season.')
    d2_cup(dict(
        file='facup2019.json', out='fa-cup-2018-19.html', season_page='season-2018-19.html',
        season_label='2018/19', page_title='FA Cup 2018/19 — Anno Zero', foot_src=d2_src('2018/19'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 9 November 2018 &#8212; 18 May 2019',
        facts=[('Winner', 'Manchester City'), ('Final', '6&#8211;0 v Watford'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '18 May 2019')],
        final_meta='Wembley Stadium, London &#183; 18 May 2019',
        lede='Manchester City won the 2019 FA Cup 6&#8211;0 against Watford at Wembley, the joint biggest winning margin in a final, with two goals each from Raheem Sterling and Gabriel Jesus.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2018/19 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2019.json', out='league-cup-2018-19.html', season_page='season-2018-19.html',
        season_label='2018/19', page_title='League Cup 2018/19 — Anno Zero', foot_src=d2_src('2018/19'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 14 August 2018 &#8212; 24 February 2019',
        facts=[('Winner', 'Manchester City'), ('Final', '0&#8211;0, won on penalties v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '24 February 2019')],
        final_meta='Wembley Stadium, London &#183; 24 February 2019',
        lede='Manchester City won the 2019 League Cup on penalties after a goalless final with Chelsea at Wembley.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2018/19 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2018-19.json', out='copa-del-rey-2018-19.html', season_page='season-2018-19.html',
        season_label='2018/19', page_title='Copa del Rey 2018/19 — Anno Zero', foot_src=d2_src('2018/19'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 5 September 2018 &#8212; 25 May 2019',
        facts=[('Winner', 'Valencia CF'), ('Final', '2&#8211;1 v Barcelona'),
               ('Venue', 'Estadio Benito Villamar&#237;n, Sevilla'), ('Date', '25 May 2019')],
        final_meta='Estadio Benito Villamar&#237;n, Sevilla &#183; 25 May 2019',
        lede='Valencia won the 2019 Copa del Rey 2&#8211;1 against Barcelona in Seville, goals from Kevin Gameiro and Rodrigo.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2018/19 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2019.json', out='champions-league-2018-19.html', season_page='season-2018-19.html',
        season_label='2018/19', page_title='Champions League 2018/19 — Anno Zero', foot_src=d2_src('2018/19'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 26 June 2018 &#8212; 1 June 2019',
        facts=[('Winner', 'Liverpool'), ('Final', '2&#8211;0 v Tottenham Hotspur'),
               ('Venue', 'Estadio Metropolitano, Madrid'), ('Date', '1 June 2019')],
        final_meta='Estadio Metropolitano, Madrid &#183; 1 June 2019',
        lede='Liverpool won the 2019 Champions League 2&#8211;0 against Tottenham Hotspur in Madrid, Mohamed Salah scoring a second-minute penalty and Divock Origi the second.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2018/19 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2019.json', out='europa-league-2018-19.html', season_page='season-2018-19.html',
        season_label='2018/19', page_title='Europa League 2018/19 — Anno Zero', foot_src=d2_src('2018/19'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 26 June 2018 &#8212; 29 May 2019',
        facts=[('Winner', 'Chelsea'), ('Final', '4&#8211;1 v Arsenal'),
               ('Venue', 'Baku Olympic Stadium, Baku'), ('Date', '29 May 2019')],
        final_meta='Baku Olympic Stadium, Baku &#183; 29 May 2019',
        lede='Chelsea won the 2019 Europa League 4&#8211;1 against Arsenal in Baku, Eden Hazard scoring twice.',
        titles={'Preliminary Round': 'Preliminary round', 'First Qualifying Phase': 'First qualifying round',
                'Second Qualifying Phase': 'Second qualifying round', 'Third Qualifying Phase': 'Third qualifying round',
                'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase',
               'First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2018/19 European competitions. Single source.'))


build_season_2019(); build_pages_2019()

SEASON20_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2019-20.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2019-20.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2019-20.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2019-20.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2019-20.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2019-20.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2019-20.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2019-20.html"),
  ("CAF Champions League 2019/20", "Africa", "Al-Ahly (Cairo) &#183; every tie", "open", "c/caf-champions-league-2019-20.html"),
  ("Africa Cup of Nations", "Africa", "No edition fell inside this season", "mapped", ""),
]


def build_season_2020():
    d2_season_page(dict(
        out='season-2019-20.html', page_title='Season 2019/20 — Anno Zero',
        season_label='2019/20', season_num='2019<em>/20</em>',
        sub='The twentieth season &#183; the season the pandemic interrupted',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Liverpool &#183; 99 pts'),
               ('Opened', '9 August 2019'), ('Final day', '26 July 2020')],
        comps=SEASON20_COMPS, table_file='', club_prefix='pl2020-',
        stand='Eight of the ten competitions are open. The season was suspended in March 2020 and finished behind closed doors in the summer, which the source dates reflect. No Africa Cup of Nations fell inside it: the 2019 edition had finished before it began and the 2021 edition was pushed to 2022.',
        src=d2_src('2019/20'), foot_src=d2_src('2019/20')))


def build_pages_2020():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2020.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2020_rounds.json'), 'w'), indent=1)
    build_pl_season('2019/20', 'pl2020_rounds.json', 'pl2020_table.json', 'premier-league-2019-20',
                    'season-2019-20.html', '9 August 2019', '26 July 2020', 'Liverpool')
    build_la_liga_season('2019/20', 'es2019-20.json', 'la-liga-2019-20', 'season-2019-20.html',
                         'Real Madrid &#183; 87 pts', '16 August 2019 &#8212; 19 July 2020')
    d2_table_only(dict(
        file='eg2019-20.json', out='egyptian-premier-league-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='Egyptian Premier League 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is one round short',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2019/20')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2019/20 Egyptian season prints it. The match list in that file is one round short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2019/20 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2020.json', out='fa-cup-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='FA Cup 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 8 November 2019 &#8212; 1 August 2020',
        facts=[('Winner', 'Arsenal'), ('Final', '2&#8211;1 v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '1 August 2020')],
        final_meta='Wembley Stadium, London &#183; 1 August 2020',
        lede='Arsenal won the 2020 FA Cup 2&#8211;1 against Chelsea behind closed doors at Wembley, Pierre-Emerick Aubameyang scoring twice.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The competition was suspended in March 2020 and finished in the summer. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2019/20 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2020.json', out='league-cup-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='League Cup 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 6 August 2019 &#8212; 1 March 2020',
        facts=[('Winner', 'Manchester City'), ('Final', '2&#8211;1 v Aston Villa'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '1 March 2020')],
        final_meta='Wembley Stadium, London &#183; 1 March 2020',
        lede='Manchester City won the 2020 League Cup 2&#8211;1 against Aston Villa at Wembley, the last major English final played with a full crowd before the pandemic.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2019/20 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2019-20.json', out='copa-del-rey-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='Copa del Rey 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 13 November 2019 &#8212; 3 April 2021',
        facts=[('Winner', 'Real Sociedad'), ('Final', '1&#8211;0 v Athletic Bilbao'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '3 April 2021')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 3 April 2021',
        lede='Real Sociedad won the delayed 2020 Copa del Rey 1&#8211;0 against Athletic Bilbao in Seville, Mikel Oyarzabal scoring the only goal from the penalty spot.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The final was postponed by the pandemic and played in April 2021. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2019/20 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2020.json', out='champions-league-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='Champions League 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and a knockout finished in Lisbon &#183; 25 June 2019 &#8212; 23 August 2020',
        facts=[('Winner', 'Bayern M&#252;nchen'), ('Final', '1&#8211;0 v Paris Saint-Germain'),
               ('Venue', 'Est&#225;dio da Luz, Lisboa'), ('Date', '23 August 2020')],
        final_meta='Est&#225;dio da Luz, Lisboa &#183; 23 August 2020',
        lede='Bayern M&#252;nchen won the 2020 Champions League 1&#8211;0 against Paris Saint-Germain in Lisbon, Kingsley Coman scoring on 59 minutes. The last eight were played as a single-venue knockout after the pandemic stopped the competition in March.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. From the quarter-finals on the ties were single matches in Lisbon, which the source records as one leg. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2019/20 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2020.json', out='europa-league-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='Europa League 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and a knockout finished in Germany &#183; 27 June 2019 &#8212; 21 August 2020',
        facts=[('Winner', 'Sevilla FC'), ('Final', '3&#8211;2 v Internazionale'),
               ('Venue', 'RheinEnergieStadion, K&#246;ln'), ('Date', '21 August 2020')],
        final_meta='RheinEnergieStadion, K&#246;ln &#183; 21 August 2020',
        lede='Sevilla won the 2020 Europa League 3&#8211;2 against Internazionale in Cologne, Romelu Lukaku scoring the decisive own goal. The last eight were played as single matches in Germany.',
        titles={'Preliminary Round': 'Preliminary round', 'First Qualifying Phase': 'First qualifying round',
                'Second Qualifying Phase': 'Second qualifying round', 'Third Qualifying Phase': 'Third qualifying round',
                'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase',
               'First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. From the quarter-finals on the ties were single matches in Germany, which the source records as one leg. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2019/20 European competitions. Single source.'))


build_season_2020(); build_pages_2020()

SEASON21_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2020-21.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2020-21.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2020-21.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2020-21.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2020-21.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2020-21.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2020-21.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2020-21.html"),
  ("CAF Champions League 2020/21", "Africa", "Al-Ahly (Cairo) &#183; every tie", "open", "c/caf-champions-league-2020-21.html"),
  ("Africa Cup of Nations 2021 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2021():
    d2_season_page(dict(
        out='season-2020-21.html', page_title='Season 2020/21 — Anno Zero',
        season_label='2020/21', season_num='2020<em>/21</em>',
        sub='The twenty-first season &#183; almost all of it behind closed doors',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 86 pts'),
               ('Opened', '12 September 2020'), ('Final day', '23 May 2021')],
        comps=SEASON21_COMPS, table_file='', club_prefix='pl2021-',
        stand='Eight of the ten competitions are open. Most of this season was played without crowds, and the European qualifying rounds were single matches rather than two legs, which the European pages show as the source records them.',
        src=d2_src('2020/21'), foot_src=d2_src('2020/21')))


def build_pages_2021():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2021.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2021_rounds.json'), 'w'), indent=1)
    build_pl_season('2020/21', 'pl2021_rounds.json', 'pl2021_table.json', 'premier-league-2020-21',
                    'season-2020-21.html', '12 September 2020', '23 May 2021', 'Manchester City')
    build_la_liga_season('2020/21', 'es2020-21.json', 'la-liga-2020-21', 'season-2020-21.html',
                         'Atl&#233;tico Madrid &#183; 86 pts', '12 September 2020 &#8212; 23 May 2021')
    d2_table_only(dict(
        file='eg2020-21.json', out='egyptian-premier-league-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='Egyptian Premier League 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is short of a full season',
        facts=[('Clubs', '18'), ('Champion', 'Zamalek'), ('Season', '2020/21')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2020/21 Egyptian season prints it. The match list in that file is short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2020/21 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2021.json', out='fa-cup-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='FA Cup 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='123 matches &#183; first round to the final &#183; 6 November 2020 &#8212; 15 May 2021',
        facts=[('Winner', 'Leicester City'), ('Final', '1&#8211;0 v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '15 May 2021'), ('Matches', '123')],
        final_meta='Wembley Stadium, London &#183; 15 May 2021',
        lede='Leicester City won the 2021 FA Cup 1&#8211;0 against Chelsea at Wembley, Youri Tielemans scoring on 63 minutes in front of a reduced crowd.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2020/21 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2021.json', out='league-cup-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='League Cup 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='90 matches &#183; first round to the final &#183; 29 August 2020 &#8212; 25 April 2021',
        facts=[('Winner', 'Manchester City'), ('Final', '1&#8211;0 v Tottenham Hotspur'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '25 April 2021'), ('Matches', '90')],
        final_meta='Wembley Stadium, London &#183; 25 April 2021',
        lede='Manchester City won the 2021 League Cup 1&#8211;0 against Tottenham Hotspur at Wembley, Aymeric Laporte heading the only goal on 82 minutes.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2020/21 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2020-21.json', out='copa-del-rey-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='Copa del Rey 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 11 November 2020 &#8212; 17 April 2021',
        facts=[('Winner', 'Barcelona'), ('Final', '4&#8211;0 v Athletic Bilbao'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '17 April 2021')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 17 April 2021',
        lede='Barcelona won the 2021 Copa del Rey 4&#8211;0 against Athletic Bilbao in Seville, Lionel Messi scoring twice.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2020/21 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2021.json', out='champions-league-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='Champions League 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 8 August 2020 &#8212; 29 May 2021',
        facts=[('Winner', 'Chelsea'), ('Final', '1&#8211;0 v Manchester City'),
               ('Venue', 'Est&#225;dio do Drag&#227;o, Porto'), ('Date', '29 May 2021')],
        final_meta='Est&#225;dio do Drag&#227;o, Porto &#183; 29 May 2021',
        lede='Chelsea won the 2021 Champions League 1&#8211;0 against Manchester City in Porto, Kai Havertz scoring on 42 minutes.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The qualifying rounds in this season were single matches, which the source records as one leg. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2020/21 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2021.json', out='europa-league-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='Europa League 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 18 August 2020 &#8212; 26 May 2021',
        facts=[('Winner', 'Villarreal CF'), ('Final', '1&#8211;1 after extra time, 11&#8211;10 on penalties v Manchester United'),
               ('Venue', 'Stadion Energa, Gda&#324;sk'), ('Date', '26 May 2021')],
        final_meta='Stadion Energa, Gda&#324;sk &#183; 26 May 2021',
        lede='Villarreal won the 2021 Europa League on penalties after a 1&#8211;1 draw with Manchester United in Gdansk, the shoot-out finishing 11&#8211;10.',
        titles={'Preliminary Round': 'Preliminary round', 'First Qualifying Phase': 'First qualifying round',
                'Second Qualifying Phase': 'Second qualifying round', 'Third Qualifying Phase': 'Third qualifying round',
                'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase',
               'First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The qualifying rounds in this season were single matches, which the source records as one leg. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2020/21 European competitions. Single source.'))


build_season_2021(); build_pages_2021()

SEASON22_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2021-22.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2021-22.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2021-22.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2021-22.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2021-22.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2021-22.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2021-22.html"),
  ("Europa League", "Europe", "12 groups &#183; play-off round to the final", "open", "c/europa-league-2021-22.html"),
  ("CAF Champions League 2021/22", "Africa", "WAC Casablanca &#183; every tie", "open", "c/caf-champions-league-2021-22.html"),
  ("Africa Cup of Nations 2021 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2022():
    d2_season_page(dict(
        out='season-2021-22.html', page_title='Season 2021/22 — Anno Zero',
        season_label='2021/22', season_num='2021<em>/22</em>',
        sub='The twenty-second season &#183; the season the Conference League began',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 93 pts'),
               ('Opened', '13 August 2021'), ('Final day', '22 May 2022')],
        comps=SEASON22_COMPS, table_file='', club_prefix='pl2022-',
        stand='Eight of the ten competitions are open. UEFA added the Conference League this season, which changed how the Europa League qualifying rounds are laid out in the source; the Europa League page says where its record starts.',
        src=d2_src('2021/22'), foot_src=d2_src('2021/22')))


def build_pages_2022():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2022.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2022_rounds.json'), 'w'), indent=1)
    build_pl_season('2021/22', 'pl2022_rounds.json', 'pl2022_table.json', 'premier-league-2021-22',
                    'season-2021-22.html', '13 August 2021', '22 May 2022', 'Manchester City')
    build_la_liga_season('2021/22', 'es2021-22.json', 'la-liga-2021-22', 'season-2021-22.html',
                         'Real Madrid &#183; 86 pts', '13 August 2021 &#8212; 22 May 2022')
    d2_table_only(dict(
        file='eg2021-22.json', out='egyptian-premier-league-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='Egyptian Premier League 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is short of a full season',
        facts=[('Clubs', '18'), ('Champion', 'Zamalek'), ('Season', '2021/22')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2021/22 Egyptian season prints it. The match list in that file is short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2021/22 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2022.json', out='fa-cup-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='FA Cup 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 5 November 2021 &#8212; 14 May 2022',
        facts=[('Winner', 'Liverpool'), ('Final', '0&#8211;0 after extra time, won on penalties v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '14 May 2022')],
        final_meta='Wembley Stadium, London &#183; 14 May 2022',
        lede='Liverpool won the 2022 FA Cup on penalties after a goalless final with Chelsea at Wembley.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2021/22 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2022.json', out='league-cup-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='League Cup 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 31 July 2021 &#8212; 27 February 2022',
        facts=[('Winner', 'Liverpool'), ('Final', '0&#8211;0 after extra time, won on penalties v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '27 February 2022')],
        final_meta='Wembley Stadium, London &#183; 27 February 2022',
        lede='Liverpool won the 2022 League Cup on penalties after a goalless final with Chelsea at Wembley, the shoot-out finishing 11&#8211;10.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2021/22 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2021-22.json', out='copa-del-rey-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='Copa del Rey 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 17 November 2021 &#8212; 23 April 2022',
        facts=[('Winner', 'Real Betis'), ('Final', '1&#8211;1 after extra time, won on penalties v Valencia CF'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '23 April 2022')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 23 April 2022',
        lede='Real Betis won the 2022 Copa del Rey on penalties after a 1&#8211;1 draw with Valencia in Seville.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2021/22 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2022.json', out='champions-league-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='Champions League 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 22 June 2021 &#8212; 28 May 2022',
        facts=[('Winner', 'Real Madrid'), ('Final', '1&#8211;0 v Liverpool'),
               ('Venue', 'Stade de France, Saint-Denis'), ('Date', '28 May 2022')],
        final_meta='Stade de France, Saint-Denis &#183; 28 May 2022',
        lede='Real Madrid won the 2022 Champions League 1&#8211;0 against Liverpool in Paris, Vinicius Junior scoring on 59 minutes.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2021/22 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2022.json', out='europa-league-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='Europa League 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Play-off round, twelve groups and the knockout &#183; 19 August 2021 &#8212; 18 May 2022',
        facts=[('Winner', 'Eintracht Frankfurt'), ('Final', '1&#8211;1 after extra time, 5&#8211;4 on penalties v Rangers'),
               ('Venue', 'Estadio Ram&#243;n S&#225;nchez-Pizju&#225;n, Sevilla'), ('Date', '18 May 2022')],
        final_meta='Estadio Ram&#243;n S&#225;nchez-Pizju&#225;n, Sevilla &#183; 18 May 2022',
        lede='Eintracht Frankfurt won the 2022 Europa League on penalties after a 1&#8211;1 draw with Rangers in Seville, the shoot-out finishing 5&#8211;4.',
        titles={'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie the source carries for this season&#8217;s Europa League, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. From this season UEFA moved the earliest qualifying rounds into the new Conference League, and the source&#8217;s Europa League section starts at the play-off round; the earlier rounds are not in this file and are not claimed here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2021/22 European competitions. Single source.'))


build_season_2022(); build_pages_2022()

SEASON23_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2022-23.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2022-23.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2022-23.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2022-23.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2022-23.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2022-23.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2022-23.html"),
  ("Europa League", "Europe", "Play-off round to the final", "open", "c/europa-league-2022-23.html"),
  ("CAF Champions League 2022/23", "Africa", "Al-Ahly (Cairo) &#183; every tie", "open", "c/caf-champions-league-2022-23.html"),
  ("Africa Cup of Nations", "Africa", "No edition fell inside this season", "mapped", ""),
]


def build_season_2023():
    d2_season_page(dict(
        out='season-2022-23.html', page_title='Season 2022/23 — Anno Zero',
        season_label='2022/23', season_num='2022<em>/23</em>',
        sub='The twenty-third season &#183; a World Cup in the middle of it',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 89 pts'),
               ('Opened', '5 August 2022'), ('Final day', '28 May 2023')],
        comps=SEASON23_COMPS, table_file='', club_prefix='pl2023-',
        stand='Eight of the ten competitions are open. The league season broke for the World Cup in Qatar in November and December, which the source dates show. No Africa Cup of Nations fell inside this season: the 2021 edition had been played in early 2022 and the next is in early 2024.',
        src=d2_src('2022/23'), foot_src=d2_src('2022/23')))


def build_pages_2023():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2023.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2023_rounds.json'), 'w'), indent=1)
    build_pl_season('2022/23', 'pl2023_rounds.json', 'pl2023_table.json', 'premier-league-2022-23',
                    'season-2022-23.html', '5 August 2022', '28 May 2023', 'Manchester City')
    build_la_liga_season('2022/23', 'es2022-23.json', 'la-liga-2022-23', 'season-2022-23.html',
                         'Barcelona &#183; 88 pts', '12 August 2022 &#8212; 4 June 2023')
    d2_table_only(dict(
        file='eg2022-23.json', out='egyptian-premier-league-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='Egyptian Premier League 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is short of a full season',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2022/23')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2022/23 Egyptian season prints it. The match list in that file is short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2022/23 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2023.json', out='fa-cup-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='FA Cup 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 4 November 2022 &#8212; 3 June 2023',
        facts=[('Winner', 'Manchester City'), ('Final', '2&#8211;1 v Manchester United'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '3 June 2023')],
        final_meta='Wembley Stadium, London &#183; 3 June 2023',
        lede='Manchester City won the 2023 FA Cup 2&#8211;1 against Manchester United at Wembley, Ilkay Gundogan scoring after 12 seconds and again on 51 minutes.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2022/23 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2023.json', out='league-cup-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='League Cup 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 2 August 2022 &#8212; 26 February 2023',
        facts=[('Winner', 'Manchester United'), ('Final', '2&#8211;0 v Newcastle United'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '26 February 2023')],
        final_meta='Wembley Stadium, London &#183; 26 February 2023',
        lede='Manchester United won the 2023 League Cup 2&#8211;0 against Newcastle United at Wembley, Casemiro and Marcus Rashford scoring.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2022/23 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2022-23.json', out='copa-del-rey-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='Copa del Rey 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 19 October 2022 &#8212; 6 May 2023',
        facts=[('Winner', 'Real Madrid'), ('Final', '2&#8211;1 v CA Osasuna'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '6 May 2023')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 6 May 2023',
        lede='Real Madrid won the 2023 Copa del Rey 2&#8211;1 against Osasuna in Seville, Rodrygo scoring twice.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2022/23 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2023.json', out='champions-league-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='Champions League 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 21 June 2022 &#8212; 10 June 2023',
        facts=[('Winner', 'Manchester City'), ('Final', '1&#8211;0 v Internazionale'),
               ('Venue', 'Atat&#252;rk Olympic Stadium, Istanbul'), ('Date', '10 June 2023')],
        final_meta='Atat&#252;rk Olympic Stadium, Istanbul &#183; 10 June 2023',
        lede='Manchester City won the 2023 Champions League 1&#8211;0 against Internazionale in Istanbul, Rodri scoring on 68 minutes.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2022/23 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2023.json', out='europa-league-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='Europa League 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Play-off round, eight groups and the knockout &#183; 18 August 2022 &#8212; 31 May 2023',
        facts=[('Winner', 'Sevilla FC'), ('Final', '1&#8211;1 after extra time, 4&#8211;1 on penalties v AS Roma'),
               ('Venue', 'Pusk&#225;s Ar&#233;na, Budapest'), ('Date', '31 May 2023')],
        final_meta='Pusk&#225;s Ar&#233;na, Budapest &#183; 31 May 2023',
        lede='Sevilla won the 2023 Europa League on penalties after a 1&#8211;1 draw with Roma in Budapest, the shoot-out finishing 4&#8211;1.',
        titles={'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie the source carries for this season&#8217;s Europa League, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. As in 2021/22 the earliest qualifying rounds sit in the Conference League, and the source&#8217;s Europa League section starts at the play-off round; those earlier rounds are not claimed here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2022/23 European competitions. Single source.'))


build_season_2023(); build_pages_2023()

SEASON24_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2023-24.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2023-24.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2023-24.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2023-24.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2023-24.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2023-24.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2023-24.html"),
  ("Europa League", "Europe", "Play-off round to the final", "open", "c/europa-league-2023-24.html"),
  ("CAF Champions League 2024", "Africa", "Source not yet found", "mapped", ""),
  ("Africa Cup of Nations 2023 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2024():
    d2_season_page(dict(
        out='season-2023-24.html', page_title='Season 2023/24 — Anno Zero',
        season_label='2023/24', season_num='2023<em>/24</em>',
        sub='The twenty-fourth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 91 pts'),
               ('Opened', '11 August 2023'), ('Final day', '19 May 2024')],
        comps=SEASON24_COMPS, table_file='', club_prefix='pl2024-',
        stand='Eight of the ten competitions are open. The Premier League table carries two points deductions this season, which the page states. The Africa Cup of Nations for this season was played in early 2024 and is queued, and no RSSSF file was found for the 2024 CAF Champions League.',
        src=d2_src('2023/24'), foot_src=d2_src('2023/24')))


def build_pages_2024():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2024.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2024_rounds.json'), 'w'), indent=1)
    build_pl_season('2023/24', 'pl2024_rounds.json', 'pl2024_table.json', 'premier-league-2023-24',
                    'season-2023-24.html', '11 August 2023', '19 May 2024', 'Manchester City',
                    extra_note=' Everton&#8217;s row carries an eight-point deduction and Nottingham Forest&#8217;s a four-point deduction: their results give 48 and 36 points, and the table prints 40 and 32.')
    build_la_liga_season('2023/24', 'es2023-24.json', 'la-liga-2023-24', 'season-2023-24.html',
                         'Real Madrid &#183; 95 pts', '11 August 2023 &#8212; 26 May 2024')
    d2_table_only(dict(
        file='eg2023-24.json', out='egyptian-premier-league-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='Egyptian Premier League 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is short of a full season',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2023/24')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2023/24 Egyptian season prints it. The match list in that file is short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2023/24 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2024.json', out='fa-cup-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='FA Cup 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 3 November 2023 &#8212; 25 May 2024',
        facts=[('Winner', 'Manchester United'), ('Final', '2&#8211;1 v Manchester City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '25 May 2024')],
        final_meta='Wembley Stadium, London &#183; 25 May 2024',
        lede='Manchester United won the 2024 FA Cup 2&#8211;1 against Manchester City at Wembley, Alejandro Garnacho and Kobbie Mainoo scoring in the first half.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2023/24 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2024.json', out='league-cup-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='League Cup 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 8 August 2023 &#8212; 25 February 2024',
        facts=[('Winner', 'Liverpool'), ('Final', '1&#8211;0 v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '25 February 2024')],
        final_meta='Wembley Stadium, London &#183; 25 February 2024',
        lede='Liverpool won the 2024 League Cup 1&#8211;0 against Chelsea at Wembley, Virgil van Dijk heading the winner in extra time.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2023/24 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2023-24.json', out='copa-del-rey-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='Copa del Rey 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 11 October 2023 &#8212; 6 April 2024',
        facts=[('Winner', 'Athletic Bilbao'), ('Final', '1&#8211;1 after extra time, won on penalties v RCD Mallorca'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '6 April 2024')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 6 April 2024',
        lede='Athletic Bilbao won the 2024 Copa del Rey on penalties after a 1&#8211;1 draw with Mallorca in Seville.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2023/24 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2024.json', out='champions-league-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='Champions League 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 27 June 2023 &#8212; 1 June 2024',
        facts=[('Winner', 'Real Madrid'), ('Final', '2&#8211;0 v Borussia Dortmund'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '1 June 2024')],
        final_meta='Wembley Stadium, London &#183; 1 June 2024',
        lede='Real Madrid won the 2024 Champions League 2&#8211;0 against Borussia Dortmund at Wembley, Dani Carvajal and Vinicius Junior scoring late.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. This was the last season before UEFA replaced the group phase with a single league table. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2023/24 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2024.json', out='europa-league-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='Europa League 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Play-off round, eight groups and the knockout &#183; 24 August 2023 &#8212; 22 May 2024',
        facts=[('Winner', 'Atalanta'), ('Final', '3&#8211;0 v Bayer 04 Leverkusen'),
               ('Venue', 'Aviva Stadium, Dublin'), ('Date', '22 May 2024')],
        final_meta='Aviva Stadium, Dublin &#183; 22 May 2024',
        lede='Atalanta won the 2024 Europa League 3&#8211;0 against Bayer Leverkusen in Dublin, Ademola Lookman scoring all three.',
        titles={'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie the source carries for this season&#8217;s Europa League, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. Where a group table disagrees with its own results, the page says so on the group phase heading. The earliest qualifying rounds sit in the Conference League and are not claimed here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2023/24 European competitions. Single source.'))


build_season_2024(); build_pages_2024()

SEASON25_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2024-25.html"),
  ("Champions League", "Europe", "League phase &#183; knockout from the play-off round", "open", "c/champions-league-2024-25.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2024-25.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2024-25.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2024-25.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2024-25.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2024-25.html"),
  ("Europa League", "Europe", "League phase &#183; knockout from the play-off round", "open", "c/europa-league-2024-25.html"),
  ("CAF Champions League 2025", "Africa", "Source not yet found", "mapped", ""),
  ("Africa Cup of Nations", "Africa", "No edition fell inside this season", "mapped", ""),
]


def build_season_2025():
    d2_season_page(dict(
        out='season-2024-25.html', page_title='Season 2024/25 — Anno Zero',
        season_label='2024/25', season_num='2024<em>/25</em>',
        sub='The twenty-fifth season &#183; the first with UEFA&#8217;s league phase',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Liverpool &#183; 84 pts'),
               ('Opened', '16 August 2024'), ('Final day', '25 May 2025')],
        comps=SEASON25_COMPS, table_file='', club_prefix='pl2025-',
        stand='Eight of the ten competitions are open. UEFA replaced the Champions League and Europa League group phases with a single league table this season; the source lays the competition out round by round from the qualifying rounds to the final, and the European pages here follow it and say where the league phase sits.',
        src=d2_src('2024/25'), foot_src=d2_src('2024/25')))


def build_pages_2025():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2025.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2025_rounds.json'), 'w'), indent=1)
    build_pl_season('2024/25', 'pl2025_rounds.json', 'pl2025_table.json', 'premier-league-2024-25',
                    'season-2024-25.html', '16 August 2024', '25 May 2025', 'Liverpool')
    build_la_liga_season('2024/25', 'es2024-25.json', 'la-liga-2024-25', 'season-2024-25.html',
                         'Barcelona &#183; 88 pts', '15 August 2024 &#8212; 25 May 2025')
    d2_table_only(dict(
        file='eg2024-25.json', out='egyptian-premier-league-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='Egyptian Premier League 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is short of a full season',
        facts=[('Clubs', '18'), ('Champion', 'Pyramids FC'), ('Season', '2024/25')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2024/25 Egyptian season prints it. The match list in that file covers only part of the season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2024/25 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2025.json', out='fa-cup-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='FA Cup 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 1 November 2024 &#8212; 17 May 2025',
        facts=[('Winner', 'Crystal Palace'), ('Final', '1&#8211;0 v Manchester City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '17 May 2025')],
        final_meta='Wembley Stadium, London &#183; 17 May 2025',
        lede='Crystal Palace won the 2025 FA Cup 1&#8211;0 against Manchester City at Wembley, Eberechi Eze scoring on 16 minutes for the club&#8217;s first major trophy.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2024/25 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2025.json', out='league-cup-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='League Cup 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 13 August 2024 &#8212; 16 March 2025',
        facts=[('Winner', 'Newcastle United'), ('Final', '2&#8211;1 v Liverpool'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '16 March 2025')],
        final_meta='Wembley Stadium, London &#183; 16 March 2025',
        lede='Newcastle United won the 2025 League Cup 2&#8211;1 against Liverpool at Wembley, Dan Burn and Alexander Isak scoring.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2024/25 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2024-25.json', out='copa-del-rey-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='Copa del Rey 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 9 October 2024 &#8212; 26 April 2025',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;2 v Real Madrid'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '26 April 2025')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 26 April 2025',
        lede='Barcelona won the 2025 Copa del Rey 3&#8211;2 against Real Madrid in Seville, Jules Kounde scoring the winner in extra time.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2024/25 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2025.json', out='champions-league-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='Champions League 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds and the knockout, the first season of the league phase &#183; 9 July 2024 &#8212; 31 May 2025',
        facts=[('Winner', 'Paris Saint-Germain'), ('Final', '5&#8211;0 v Internazionale'),
               ('Venue', 'Allianz Arena, M&#252;nchen'), ('Date', '31 May 2025')],
        final_meta='Allianz Arena, M&#252;nchen &#183; 31 May 2025',
        lede='Paris Saint-Germain won the 2025 Champions League 5&#8211;0 against Internazionale in Munich, the biggest winning margin in a final.',
        titles={'Qualifying Phase 1': 'First qualifying round', 'Qualifying Phase 2': 'Second qualifying round',
                'Qualifying Phase 3': 'Third qualifying round', 'Qualifying Phase 4': 'Play-off round',
                'Intermediate Round': 'Knockout play-off round', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, as the source records them. UEFA replaced the group phase with a single 36-club league table this season: the source does not print that table as a set of groups, so the page carries no group phase and does not invent one. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2024/25 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2025.json', out='europa-league-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='Europa League 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds and the knockout, the first season of the league phase &#183; 11 July 2024 &#8212; 21 May 2025',
        facts=[('Winner', 'Tottenham Hotspur'), ('Final', '1&#8211;0 v Manchester United'),
               ('Venue', 'San Mam&#233;s, Bilbao'), ('Date', '21 May 2025')],
        final_meta='San Mam&#233;s, Bilbao &#183; 21 May 2025',
        lede='Tottenham Hotspur won the 2025 Europa League 1&#8211;0 against Manchester United in Bilbao, Brennan Johnson scoring on 42 minutes.',
        titles={'Qualifying Phase 1': 'First qualifying round', 'Qualifying Phase 2': 'Second qualifying round',
                'Qualifying Phase 3': 'Third qualifying round', 'Qualifying Phase 4': 'Play-off round',
                'Intermediate Round': 'Knockout play-off round', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, as the source records them. As in the Champions League, the group phase became a single league table this season and the source does not print it as groups, so the page carries none and does not invent one. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2024/25 European competitions. Single source.'))


build_season_2025(); build_pages_2025()

# CAF_BLOCK
import json as _cafj
_CAF_CFGS = _cafj.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripts', '_caf_cfgs.json')))
for _c in _CAF_CFGS:
    d2_caf(_c)

if __name__ == "__main__":
    build_home(); build_season(); build_comps(); build_premier_league(); build_champions_league(); build_la_liga(); build_egypt_pl(); build_club_pages(); build_es_club_pages(); build_cl_club_pages(); build_eg_club_pages(); build_egypt_cup(); build_caf(); build_uefa_cup(); build_fa_cup(); build_league_cup(); build_africa_cups(); build_caf_super_cup(); build_copa_del_rey(); build_supercopa(); build_olympics(); build_intertoto(); build_afcon_qual(); build_arab_cup(); build_caf_2002(); build_cl_2002(); build_fa_cup_2002(); build_copa_2002(); build_league_cup_2002(); build_uefa_2002(); build_wc_2002(); build_afcon_2002(); build_pl_club_pages_2002(); build_pl_club_pages_2002("pl2002.json", "pl2002_table.json", "pl2002_personnel.json", "pl2002-", "2002/03", "premier-league-2002-03.html", SRC_2002); build_cl_2003(); build_season_2005(); build_pl_season("2004/05", "pl2005.json", "pl2005_table.json", "premier-league-2004-05", "season-2004-05.html", "14 August 2004", "15 May 2005", "Chelsea"); build_pl_club_pages_2002("pl2005.json", "pl2005_table.json", "pl2005_personnel.json", "pl2005-", "2004/05", "premier-league-2004-05.html", SRC_2004); build_la_liga_season("2004/05", "es2004-05.json", "la-liga-2004-05", "season-2004-05.html", "Barcelona &#183; 84 pts", "28 August 2004 &#8212; 29 May 2005"); build_league_club_pages_2002("La Liga", "es2004-05.json", "es2004-05.json", "la-liga-2004-05.html", "La Liga", None, "es2004-", "2004/05", SRC_2004, "RSSSF archive of the 2004/05 Spanish season"); build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2004-05.json", "egyptian-premier-league-2004-05", "season-2004-05.html", "2004/05", "Al Ahly &#183; 74 pts", "September 2004 &#8212; May 2005", "All results, dates, scorers and the final table from the RSSSF archive of the 2004/05 Egyptian season. Single source for this season."); build_league_club_pages_2002("Egyptian Premier League", "eg2004-05.json", "eg2004-05.json", "egyptian-premier-league-2004-05.html", "Egyptian Premier League", None, "eg2004-", "2004/05", SRC_2004, "RSSSF archive of the 2004/05 Egyptian season"); build_caf_2004(); build_caf_2005(); build_caf_2006(); build_caf_2007(); build_afcon_2004(); build_uefa_2004(); build_uefa_2005(); build_uefa_2006(); build_uefa_2007(); build_copa_2004(); build_copa_2005(); build_copa_2006(); build_copa_2007(); build_league_cup_2004(); build_league_cup_2005(); build_league_cup_2006(); build_league_cup_2007(); build_fa_cup_2004(); build_fa_cup_2005(); build_fa_cup_2006(); build_fa_cup_2007(); build_cl_2004(); build_cl_2005(); build_cl_club_pages_2002("cl2005.json", "cl2004-", "2004/05", "champions-league-2004-05.html", SRC_2004); build_cl_club_pages_2002("cl2004.json", "cl2003-", "2003/04", "champions-league-2003-04.html", SRC_2003); build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2003-04.json", "egyptian-premier-league-2003-04", "season-2003-04.html", "2003/04", "Zamalek &#183; 68 pts", "August 2003 &#8212; July 2004", "All results, dates, scorers and the final table from the RSSSF archive of the 2003/04 Egyptian season. Single source for this season. The table here reconciles exactly with the 182 results."); build_league_club_pages_2002("Egyptian Premier League", "eg2003-04.json", "eg2003-04.json", "egyptian-premier-league-2003-04.html", "Egyptian Premier League", None, "eg2003-", "2003/04", SRC_2003, "RSSSF archive of the 2003/04 Egyptian season"); build_la_liga_season("2003/04", "es2003-04.json", "la-liga-2003-04", "season-2003-04.html", "Valencia &#183; 77 pts", "30 August 2003 &#8212; 23 May 2004"); build_league_club_pages_2002("La Liga", "es2003-04.json", "es2003-04.json", "la-liga-2003-04.html", "La Liga", None, "es2003-", "2003/04", SRC_2003, "RSSSF archive of the 2003/04 Spanish season"); build_season_2006(); build_season_2007(); build_season_2008(); build_uefa_2010(); build_caf_2010(); build_league_cup_2010(); build_copa_2010(); build_fa_cup_2010(); build_cl_2010(); build_cl_club_pages_2002("cl2010.json", "cl2009-", "2009/10", "champions-league-2009-10.html", SRC_2009); build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2009-10.json", "egyptian-premier-league-2009-10", "season-2009-10.html", "2009/10", "Al Ahly &#183; 65 pts", "6 August 2009 &#8212; 17 May 2010", "All 240 results, their dates and the final table from the RSSSF archive of the 2009/10 Egyptian season. Single source for this season, and it carries no goalscorers, so the match rows show scores only. The table reconciles exactly with the 240 results, with one match the source records as awarded: Al-Gouna against Ghazl Al-Mehalla in round 11 was originally 1&#8211;0 but awarded 0&#8211;2 because Gouna fielded a suspended player."); build_league_club_pages_2002("Egyptian Premier League", "eg2009-10.json", "eg2009-10.json", "egyptian-premier-league-2009-10.html", "Egyptian Premier League", None, "eg2009-", "2009/10", SRC_2009, "RSSSF archive of the 2009/10 Egyptian season"); build_la_liga_season("2009/10", "es2009-10.json", "la-liga-2009-10", "season-2009-10.html", "Barcelona &#183; 99 pts", "29 August 2009 &#8212; 16 May 2010"); build_league_club_pages_2002("La Liga", "es2009-10.json", "es2009-10.json", "la-liga-2009-10.html", "La Liga", None, "es2009-", "2009/10", SRC_2009, "RSSSF archive of the 2009/10 Spanish season"); build_season_2010(); build_pl_season("2009/10", "pl2010.json", "pl2010_table.json", "premier-league-2009-10", "season-2009-10.html", "15 August 2009", "9 May 2010", "Chelsea", extra_note=" Portsmouth’s row carries a nine-point deduction: their results give 28 points and the table prints 19."); build_pl_club_pages_2002("pl2010.json", "pl2010_table.json", "pl2010_personnel.json", "pl2010-", "2009/10", "premier-league-2009-10.html", SRC_2009); build_afcon_2010(); build_caf_2009(); build_uefa_2009(); build_copa_2009(); build_league_cup_2009(); build_fa_cup_2009(); build_cl_2009(); build_cl_club_pages_2002("cl2009.json", "cl2008-", "2008/09", "champions-league-2008-09.html", SRC_2008); build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2008-09.json", "egyptian-premier-league-2008-09", "season-2008-09.html", "2008/09", "Al Ahly &#183; 63 pts, then 1&#8211;0 in the play-off", "8 August 2008 &#8212; 24 May 2009", "All 240 results, their dates and the final table from the RSSSF archive of the 2008/09 Egyptian season. Single source for this season, and it carries no goalscorers beyond the play-off, so the match rows show scores only. The table reconciles exactly with the 240 results. Al Ahly and Ismaily finished level on 63 points and the title was settled by a championship play-off on 24 May 2009, which Al Ahly won 1&#8211;0 with a fifth-minute goal from Fl&#225;vio Amado; the source prints that match after the final table rather than inside the 30 rounds, so it is not part of the 240."); build_league_club_pages_2002("Egyptian Premier League", "eg2008-09.json", "eg2008-09.json", "egyptian-premier-league-2008-09.html", "Egyptian Premier League", None, "eg2008-", "2008/09", SRC_2008, "RSSSF archive of the 2008/09 Egyptian season"); build_la_liga_season("2008/09", "es2008-09.json", "la-liga-2008-09", "season-2008-09.html", "Barcelona &#183; 87 pts", "30 August 2008 &#8212; 31 May 2009"); build_league_club_pages_2002("La Liga", "es2008-09.json", "es2008-09.json", "la-liga-2008-09.html", "La Liga", None, "es2008-", "2008/09", SRC_2008, "RSSSF archive of the 2008/09 Spanish season"); build_season_2009(); build_pl_season("2008/09", "pl2009.json", "pl2009_table.json", "premier-league-2008-09", "season-2008-09.html", "16 August 2008", "24 May 2009", "Manchester United"); build_pl_club_pages_2002("pl2009.json", "pl2009_table.json", "pl2009_personnel.json", "pl2009-", "2008/09", "premier-league-2008-09.html", SRC_2008); build_caf_2008(); build_uefa_2008(); build_copa_2008(); build_league_cup_2008(); build_fa_cup_2008(); build_cl_2008(); build_cl_club_pages_2002("cl2008.json", "cl2007-", "2007/08", "champions-league-2007-08.html", SRC_2007); build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2007-08.json", "egyptian-premier-league-2007-08", "season-2007-08.html", "2007/08", "Al Ahly &#183; 70 pts", "13 August 2007 &#8212; 22 May 2008", "All 240 results, their dates and the final table from the RSSSF archive of the 2007/08 Egyptian season. Single source for this season, and it carries no goalscorers for this season, so the match rows show scores only. The table here reconciles exactly with the 240 results, including one match the source records as awarded: Al-Masry against Zamalek in round 8 was abandoned at 0-1 in the 85th minute and awarded 0-2 to Zamalek."); build_league_club_pages_2002("Egyptian Premier League", "eg2007-08.json", "eg2007-08.json", "egyptian-premier-league-2007-08.html", "Egyptian Premier League", None, "eg2007-", "2007/08", SRC_2007, "RSSSF archive of the 2007/08 Egyptian season"); build_la_liga_season("2007/08", "es2007-08.json", "la-liga-2007-08", "season-2007-08.html", "Real Madrid &#183; 85 pts", "25 August 2007 &#8212; 18 May 2008"); build_league_club_pages_2002("La Liga", "es2007-08.json", "es2007-08.json", "la-liga-2007-08.html", "La Liga", None, "es2007-", "2007/08", SRC_2007, "RSSSF archive of the 2007/08 Spanish season"); build_pl_season("2007/08", "pl2008.json", "pl2008_table.json", "premier-league-2007-08", "season-2007-08.html", "11 August 2007", "11 May 2008", "Manchester United"); build_pl_club_pages_2002("pl2008.json", "pl2008_table.json", "pl2008_personnel.json", "pl2008-", "2007/08", "premier-league-2007-08.html", SRC_2007); build_cl_2007(); build_cl_club_pages_2002("cl2007.json", "cl2006-", "2006/07", "champions-league-2006-07.html", SRC_2006); build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2006-07.json", "egyptian-premier-league-2006-07", "season-2006-07.html", "2006/07", "Al Ahly &#183; 73 pts", "August 2006 &#8212; May 2007", "All results, dates, scorers and the final table from the RSSSF archive of the 2006/07 Egyptian season. Single source for this season. The table here reconciles exactly with the 240 results."); build_league_club_pages_2002("Egyptian Premier League", "eg2006-07.json", "eg2006-07.json", "egyptian-premier-league-2006-07.html", "Egyptian Premier League", None, "eg2006-", "2006/07", SRC_2006, "RSSSF archive of the 2006/07 Egyptian season"); build_la_liga_season("2006/07", "es2006-07.json", "la-liga-2006-07", "season-2006-07.html", "Real Madrid &#183; 76 pts", "26 August 2006 &#8212; 17 June 2007"); build_league_club_pages_2002("La Liga", "es2006-07.json", "es2006-07.json", "la-liga-2006-07.html", "La Liga", None, "es2006-", "2006/07", SRC_2006, "RSSSF archive of the 2006/07 Spanish season"); build_pl_season("2006/07", "pl2007.json", "pl2007_table.json", "premier-league-2006-07", "season-2006-07.html", "19 August 2006", "13 May 2007", "Manchester United"); build_pl_club_pages_2002("pl2007.json", "pl2007_table.json", "pl2007_personnel.json", "pl2007-", "2006/07", "premier-league-2006-07.html", SRC_2006); build_cl_2006(); build_cl_club_pages_2002("cl2006.json", "cl2005-", "2005/06", "champions-league-2005-06.html", SRC_2005); build_la_liga_season("2005/06", "es2005-06.json", "la-liga-2005-06", "season-2005-06.html", "Barcelona &#183; 82 pts", "27 August 2005 &#8212; 20 May 2006"); build_league_club_pages_2002("La Liga", "es2005-06.json", "es2005-06.json", "la-liga-2005-06.html", "La Liga", None, "es2005-", "2005/06", SRC_2005, "RSSSF archive of the 2005/06 Spanish season"); build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2005-06.json", "egyptian-premier-league-2005-06", "season-2005-06.html", "2005/06", "Al Ahly &#183; 72 pts", "September 2005 &#8212; May 2006", "All results, dates, scorers and the final table from the RSSSF archive of the 2005/06 Egyptian season. Single source for this season. The table here reconciles exactly with the 182 results."); build_league_club_pages_2002("Egyptian Premier League", "eg2005-06.json", "eg2005-06.json", "egyptian-premier-league-2005-06.html", "Egyptian Premier League", None, "eg2005-", "2005/06", SRC_2005, "RSSSF archive of the 2005/06 Egyptian season"); build_pl_season("2005/06", "pl2006.json", "pl2006_table.json", "premier-league-2005-06", "season-2005-06.html", "13 August 2005", "7 May 2006", "Chelsea"); build_pl_club_pages_2002("pl2006.json", "pl2006_table.json", "pl2006_personnel.json", "pl2006-", "2005/06", "premier-league-2005-06.html", SRC_2005); build_season_2004(); build_pl_season("2003/04", "pl2003.json", "pl2003_table.json", "premier-league-2003-04", "season-2003-04.html", "16 August 2003", "15 May 2004", "Arsenal"); build_pl_club_pages_2002("pl2003.json", "pl2003_table.json", "pl2003_personnel.json", "pl2003-", "2003/04", "premier-league-2003-04.html", SRC_2003); build_afcon_qual_2004(); build_afcon_qual_2006(); build_afcon_qual_2008(); build_afcon_2008(); build_caf_2003(); build_uefa_2003(); build_copa_2003(); build_league_cup_2003(); build_fa_cup_2003(); build_cl_club_pages_2002(); build_cl_club_pages_2002("cl2003.json", "cl2002-", "2002/03", "champions-league-2002-03.html", SRC_2002); build_league_club_pages_2002("La Liga", "es2001-02.json", "es2001-02_table.json", "la-liga-2001-02.html", "La Liga", None, "es2001-"); build_league_club_pages_2002("Egyptian Premier League", "eg2002-03.json", "eg2002-03.json", "egyptian-premier-league-2002-03.html", "Egyptian Premier League", None, "eg2002-", "2002/03", SRC_2002, "RSSSF archive of the 2002/03 Egyptian season"); build_league_club_pages_2002("Egyptian Premier League", "eg2001-02.json", "eg2001-02.json", "egyptian-premier-league-2001-02.html", "Egyptian Premier League", None, "eg2001-"); build_pl_season("2001/02", "pl2001.json", "pl2001_table.json", "premier-league-2001-02", "season-2001-02.html", "18 August 2001", "11 May 2002", "Arsenal"); build_season_2002(); build_season_2003(); build_pl_season("2002/03", "pl2002.json", "pl2002_table.json", "premier-league-2002-03", "season-2002-03.html", "17 August 2002", "11 May 2003", "Manchester United"); build_la_liga_season("2002/03", "es2002-03.json", "la-liga-2002-03", "season-2002-03.html", "Real Madrid &#183; 78 pts", "31 August 2002 &#8212; 22 June 2003"); build_league_club_pages_2002("La Liga", "es2002-03.json", "es2002-03.json", "la-liga-2002-03.html", "La Liga", None, "es2002-", "2002/03", SRC_2002, "RSSSF archive of the 2002/03 Spanish season"); build_la_liga_season("2001/02", "es2001-02.json", "la-liga-2001-02", "season-2001-02.html", "Valencia &#183; 75 pts", "25 August 2001 &#8212; 12 May 2002"); build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2002-03.json", "egyptian-premier-league-2002-03", "season-2002-03.html", "2002/03", "Zamalek &#183; 67 pts", "September 2002 &#8212; May 2003", "All results, dates, scorers and the final table from the RSSSF archive of the 2002/03 Egyptian season. Single source so far for this season. The table here reconciles exactly with the 182 results."); build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2001-02.json", "egyptian-premier-league-2001-02", "season-2001-02.html", "2001/02", "Ismaily &#183; 66 pts", "21 September 2001 &#8212; May 2002", "All results, dates, scorers and the final table from the RSSSF archive of the 2001/02 Egyptian season. Single source so far for this season. The table here reconciles exactly with the 182 results."); build_cup_season("egcup2002.json", "egypt-cup-2001-02", "season-2001-02.html", "2001/02", "Egypt<br>Cup", "Domestic &#183; Egypt", "Zamalek won the cup in Cairo", "Cairo Stadium &#183; 16 June 2002", "Abdulhalim Ali 61&#8242;", "Zamalek won the 2002 final 1&#8211;0 against Baladia Mahala, Abdulhalim Ali scoring just after the hour. They had come through a 3&#8211;3 aggregate with Sohag in the second round and beaten Ghazl Mahala over two legs in the semi-final, a goalless first leg then 2&#8211;1 away.", "Every tie from the first round to the final, both legs and the aggregate, with scorers where the source gives them. Not carried: lineups, attendances except the final, and video.", "Every result and date from the RSSSF archive of the 2001/02 Egyptian season. Single source.")
    print("built:", sorted(os.listdir(OUT)))
