---
title: Is Bangladesh football really getting worse?
short: Not in a straight line. Bangladesh rose to become South Asia's second-best team for 15 years, fell sharply in the late 2010s, and have since won back much of the lost ground.
card: Every international since 1973, rated by the strength of the opponent. Rise, fall and recovery.
section: bangladesh
image: bangladesh/elo_history.png
thumb: thumbs/bangladesh-football.jpg
data: Every full international since 1973 (international results dataset, checked against RSSSF, 11v11 and news reports)
tools: Python, own Elo ratings, HTML, CSS, JavaScript
links: Open the dashboard|https://rafizrayhan.github.io/bangladesh-football/
links: Code on GitHub|https://github.com/rafizrayhan/bangladesh-football
---

Ask Bangladesh fans about the national team and many will tell you it used to be better. They'll talk about the packed stadiums of the 1980s and 1990s, the Dhaka derbies between Abahani and Mohammedan that stopped the city, and the night in January 2003 when Bangladesh beat the Maldives on penalties to win the SAFF Cup in front of their own fans. Then they'll point to the present, and shake their heads.

After the 0-1 defeat to Pakistan in the semi-final of the 2026 SAFF Championship, at home in Dhaka, that feeling is stronger than ever. But is it true? Has Bangladesh football really been in decline, or does it just feel that way?

Results alone can't answer that. A 1-1 draw with India means something very different from a 1-1 draw with Bhutan. A defeat to Australia isn't the same as a defeat to Nepal. To judge five decades fairly, you need to know how strong every opponent was. So I rated every match Bangladesh have played since their first, a 2-2 draw with Thailand in Kuala Lumpur in July 1973: **322 matches, 87 wins, 66 draws and 169 defeats**.

## A fairer way to rate a team

The ratings use the **Elo method**, the same idea used to rank chess players. Every team has a rating. Before each match, the gap between the two ratings gives each side an expected result. Do better than expected and your rating goes up. Do worse and it goes down. Beating a strong team earns more than beating a weak one, and losing to a weak team costs more than losing to a strong one. Big wins count a little more than narrow ones, home teams get a head start, and World Cup matches count more than friendlies.

The beauty of Elo is that it only needs results, which is all the data that exists for most of Bangladesh's history. There are no public records of shots, passes or chances for these matches.

To get fair starting points for everyone, I rated **every international played since 1872**, not just Bangladesh's. Then I checked the ratings against the published World Football Elo Ratings for South Asia's eight teams from 1973 to 2023. They agree closely, with a correlation of 0.97, and both put Bangladesh third in South Asia at the end of 2023.

I also checked the match list itself. The open dataset I started from was missing some games, so I compared it year by year with two other football archives and added a match only when two independent sources agreed on the date, the opponent and the score. That added nine Bangladesh matches, including the three games at the 2026 SAFF Championship.

## Rise, fall and recovery

![Bangladesh's Elo rating after every match since 1973.](bangladesh/elo_history.png)

The rating tells a clear story in three parts.

**1. The rise.** Bangladesh started low, as most new football nations do, and jumped up in the mid-1980s. They reached their **highest rating, 1,070, in October 1989**. They stayed close to that level for much of the 1990s and early 2000s. This was the era of the South Asian Games gold in 1999 and the SAFF Cup title in 2003, plus finals in 1999 and 2005.

**2. The fall.** After 2006 the rating slipped, slowly at first. In the mid-2010s it dropped sharply, to its **lowest point, 811, in September 2018**. That same year, Bangladesh fell to 197th in the FIFA ranking, their lowest ever.

**3. The recovery.** Since then it has climbed back steadily, to **942 after the 2026 SAFF Championship**. That's well above the low of 2018, though still well below the peak.

So "getting worse" was true for one period, roughly 2006 to 2018. It isn't the story of the last eight years.

## Decade by decade

Another way to see this is to compare the points Bangladesh actually won in each decade with the points the ratings expected them to win, counting a win as 1 point and a draw as half.

| Decade | Matches | Points won | Points expected |
|---|---|---|---|
| 1970s | 23 | 5.0 | 3.6 |
| 1980s | 57 | 19.5 | 16.8 |
| 1990s | 50 | 20.5 | 20.2 |
| 2000s | 60 | 24.0 | 26.9 |
| 2010s | 65 | 25.5 | 27.1 |
| 2020s | 67 | 25.5 | 23.7 |

The 1980s and the 2020s are the decades where Bangladesh did better than expected. The 2000s and 2010s are where they fell short. Across all 322 matches, Bangladesh won **120 points against 118.4 expected**: almost exactly what their strength predicted, over more than 50 years.

## Where Bangladesh stand in South Asia

![Where Bangladesh ranked among South Asia's eight teams at the end of each year.](bangladesh/south_asia_rank.png)

For Bangladesh fans, the comparison that matters most is with the neighbours. Comparing ratings shows how Bangladesh did against South Asia over time, not just in head-to-head games.

- Through the 1980s they were **third**, behind India and Pakistan.
- Then, **for 15 years from 1992 to 2006, they were the second-best team in South Asia**, behind only India.
- From 2007 they slipped, and for most years from 2016 to 2022 they were **sixth of eight**, below the Maldives, Nepal and Afghanistan as well.
- Since 2023 they've been back in **third or fourth**.

That fall to sixth is probably where the feeling of decline comes from. For a generation of fans who grew up with Bangladesh as South Asia's second force, watching the team lose to sides it used to beat was a shock.

## Against weaker, similar and stronger teams

Splitting matches by the opponent's strength shows where Bangladesh's results come from.

| Opponent | Matches | Won | Drawn | Lost |
|---|---|---|---|---|
| Weaker | 79 | 48 | 19 | 12 |
| Similar | 52 | 17 | 12 | 23 |
| Stronger | 191 | 22 | 35 | 134 |

Most of Bangladesh's matches, 191 of 322, have been against stronger teams, and most of those have been lost. That's the reality of being a lower-ranked side in Asia: World Cup and Asian Cup qualifiers mean playing teams like Australia, Lebanon and Palestine. Against teams of similar strength, Bangladesh have lost a few more than they've won.

## The best nights and the worst

The ratings also pick out the biggest surprises, the results the pre-match chances said were least likely.

The **biggest upset wins** include:

- **Singapore 0-1 Bangladesh** (August 1973, away), a 5% chance before kick-off, in only their seventh international.
- **Bangladesh 2-1 Malaysia** at the 1982 Asian Games in New Delhi.
- **Pakistan 1-3 Bangladesh** in Peshawar in 1985.
- **Bangladesh 2-1 Tajikistan** at the 2010 AFC Challenge Cup.
- **Myanmar 1-2 Bangladesh** in Yangon in 1995, the final of the Burma Tournament and the first trophy Bangladesh won abroad.

More recently, **Bangladesh 1-0 India** in an Asian Cup qualifier in November 2025 was a win the ratings gave only about a 25% chance.

The **biggest shock defeats** include a 0-1 home loss to Nepal at the 1993 South Asian Games, when Bangladesh had an 80% chance of winning, and a 0-1 home defeat to Sri Lanka in a 2018 friendly, at the very bottom of the slump.

## Unlucky, or just weaker?

After a night like the Pakistan semi-final, it's easy to feel Bangladesh are simply unlucky. Before that match, the ratings saw the two teams as almost exactly even: Bangladesh had about a 49% chance of winning in normal time at home. A single goal decided it.

The fairest place to test the "unlucky" feeling is close matches. Games decided by one goal are where luck matters most: a deflection, a missed chance, a late goal.

Bangladesh have won 48 one-goal matches and lost 59, so they've won 45% of them. Going by each match's pre-match chances, a team of their strength would have won about 41%. **In close games, they've done slightly better than their strength predicted, not worse.**

Home advantage tells a similar story. At home, Bangladesh have won 47.5 points against 46.5 expected. Away, they've won 24.5 against 21.5. There's no hidden curse. The problem has been strength, not luck.

## What it means

Bangladesh football isn't in endless decline. It had a real golden period, when the team was second only to India in South Asia for 15 years. It had a real collapse, which bottomed out in 2018. And it has had a real recovery since.

The 2026 SAFF Championship showed both sides of that. Bangladesh beat Bhutan 1-0 and Sri Lanka 4-0, then lost a semi-final to a team of almost exactly their own level. That's what a team in third or fourth place in South Asia looks like.

The question now is whether the recovery can go further, back towards the level of the 1990s. For that, Bangladesh need to start winning more of the matches against similar teams, the 50-50 games that decide where a team finishes in the region.

## Explore it yourself

The full dashboard has six pages: the overall record with records and streaks, the rating history, the record against every opponent, the South Asia rankings, every competition and every head coach's spell measured against what was expected, and the full list of all 322 matches with the pre-match chances for each.

## Limits

- **Results only.** There's no public event data for Bangladesh matches (shots, chances, passing), so this measures strength, not tactics.
- **My own ratings.** They follow the World Football Elo method but are my own calculation, so they differ slightly from published Elo sites. They are not the FIFA ranking.
- **Few named scorers.** The open data names the scorer for only 43 of 290 goals, so player analysis is limited to the all-time record holders.
- **Some gaps remain.** Seven years still differ from the main Elo archive by a match or two, with no second source to settle them.

*Independent analysis, not affiliated with or endorsed by the Bangladesh Football Federation.*
