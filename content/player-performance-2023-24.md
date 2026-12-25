---
title: Which Premier League players beat their numbers in 2023/24?
short: Attackers, midfielders and defenders compared on the measure that matters most for each. Diogo Jota scored well above his expected goals; Youri Tielemans turned chances into assists better than anyone; Oleksandr Zinchenko was the most progressive defender.
card: Attackers, midfielders and defenders, each compared on what matters for their role.
section: archive
image: player-performance/attackers.jpg
data: FBref Premier League 2023/24 player statistics (via Kaggle): 337 players with 900+ minutes
tools: Python, pandas, Matplotlib
links: Code on GitHub|https://github.com/rafizrayhan/EPL_Player_Performance_Analysis
---

Different positions do different jobs, so they should be judged on different things. Nobody would rate a centre-back on how many goals he scores, or a striker on how many tackles he makes. Yet when fans argue about players, they often reach for the same few numbers whatever the position: goals and assists.

For this project, I split the Premier League's regular players in **2023/24** into three groups and judged each on what matters most for its role:

- **Attackers:** did they score more or fewer goals than their chances deserved?
- **Midfielders:** did their passes turn into more or fewer assists than expected?
- **Defenders:** how much did they move the ball forward?

I used FBref's season statistics for every player with **900+ league minutes**, about ten full matches, and judged everything **per 90 minutes**, so that regular starters and rotation players could be compared fairly. That gave **81 attackers, 102 midfielders and 129 defenders**.

## Attackers: goals against expected goals

**Expected goals (xG)** measures the quality of a player's chances. Each shot is given a value between 0 and 1 for how likely it was to go in, based on where and how it was taken. A player's xG is the number of goals an average finisher would have scored from his chances. Compare that with his actual goals, and you have a measure of his finishing.

![Attackers' goals per 90 minus expected goals per 90.](player-performance/attackers.jpg)

**The most clinical finishers:**

| Player | Club | Goals per 90 | xG per 90 | Difference |
|---|---|---|---|---|
| Diogo Jota | Liverpool | 0.79 | 0.42 | +0.37 |
| Michael Olise | Crystal Palace | 0.71 | 0.39 | +0.32 |
| Phil Foden | Manchester City | 0.60 | 0.33 | +0.27 |
| Elijah Adebayo | Luton Town | 0.63 | 0.37 | +0.26 |
| Callum Hudson-Odoi | Nottingham Forest | 0.39 | 0.13 | +0.26 |

**Diogo Jota** scored 10 league goals in only 1,145 minutes, from chances worth 5.3. He was one of the most efficient finishers in the league whenever he was fit. **Phil Foden** is perhaps the most impressive name on the list, because he did it over a whole season: 19 goals from 10.3 xG in more than 2,800 minutes, in the season he was named the Premier League's Player of the Season and City won a fourth title in a row.

**The most wasteful:**

| Player | Club | Goals per 90 | xG per 90 | Difference |
|---|---|---|---|---|
| Beto | Everton | 0.28 | 0.64 | −0.36 |
| Dominic Calvert-Lewin | Everton | 0.29 | 0.54 | −0.25 |
| Darwin Núñez | Liverpool | 0.48 | 0.72 | −0.24 |
| Brennan Johnson | Tottenham | 0.22 | 0.44 | −0.22 |
| Keane Lewis-Potter | Brentford | 0.19 | 0.39 | −0.20 |

**Beto** had the biggest gap: 3 goals from chances worth 6.8. He was getting into good positions often, but not converting them. Everton's two strikers were both on this list.

**Darwin Núñez** is the most interesting case. He had the **highest xG per 90 of the group (0.72)**, meaning he got into excellent positions more often than almost any striker in the league. He still scored 11 goals, but from chances worth 16.3. Liverpool fans spent much of the season frustrated with his finishing, and the numbers back them up.

A surprising footnote: **Erling Haaland**, the league's top scorer with 27 goals, actually scored slightly fewer than his xG of 29.2. Like most elite strikers, his goals came from getting the best chances, not from finishing far above average.

## Midfielders: assists against expected assists

For creative players, the equivalent measure is **expected assisted goals (xAG)**: the xG of the shots a player's passes set up. A pass that leads to a tap-in earns a lot of xAG, whatever the shooter does next. Comparing assists with xAG shows whose passes turned into goals more, or less, often than you'd expect.

![Midfielders' assists per 90 minus expected assisted goals per 90.](player-performance/midfielders.jpg)

**Above expected:**

- **Youri Tielemans (Aston Villa):** 6 assists from passes worth 2.6. Quietly one of the most efficient assisters in the league, despite starting only 17 games.
- **Harvey Elliott (Liverpool):** 6 assists from 3.5.
- **Rodri (Manchester City):** 9 assists from 3.9, remarkable for a holding midfielder.

**Below expected:**

- **Dominik Szoboszlai (Liverpool):** only 2 assists from passes worth 5.8. He created chances; his teammates didn't finish them.
- **Joelinton (Newcastle)**, **Bruno Fernandes (Manchester United)** and **Kevin De Bruyne (Manchester City)** were also below their expected assists.

There's an important caveat here. An assist depends on the finisher as much as the passer. Szoboszlai's low number may partly reflect his teammates' missed chances, and Tielemans's high one the finishing of the players he was passing to. So the gap between assists and xAG tells you as much about a player's teammates as about him. The xAG itself, the quality of chances created, is the better measure of the passer.

## Defenders: moving the ball forward

Modern defenders are expected to do more than defend. Many teams build their attacks from the back, so a defender's ability to move the ball forward, with a pass or by running with it, is a big part of his value.

I measured this as **progressive passes plus progressive carries per 90 minutes**: actions that move the ball significantly towards the opponent's goal.

![Defenders' progressive passes and carries per 90.](player-performance/defenders.jpg)

**The most progressive defenders:**

| Player | Club | Progressive actions per 90 |
|---|---|---|
| Oleksandr Zinchenko | Arsenal | 14.1 |
| Andrew Robertson | Liverpool | 10.8 |
| Trent Alexander-Arnold | Liverpool | 10.5 |
| Pervis Estupiñán | Brighton | 9.4 |
| Destiny Udogie | Tottenham | 8.9 |

**Oleksandr Zinchenko was in a league of his own**, with about three times as many progressive actions as the typical defender (4.7 per 90). That reflects his role at Arsenal: a left-back who moved into midfield when Arsenal had the ball, acting almost as an extra central midfielder.

The rest of the top five are mostly attacking full-backs, which is what you'd expect: full-backs have more space to carry the ball and more chances to pass forward. **Ibrahima Konaté** of Liverpool was the highest-ranked centre-back, in 7th.

At the other end were traditional centre-backs who mostly pass sideways or clear the ball, such as Auston Trusty, Chris Richards and Kurt Zouma, with fewer than 2 progressive actions per 90.

## What it means

A goal or an assist depends partly on luck and on teammates. Comparing players with their expected numbers separates what they controlled (the chances they got or made) from what happened next.

That's a useful lesson for anyone judging players. Núñez wasn't a bad striker; he was a striker who got great chances and had a poor finishing season. Szoboszlai wasn't a poor creator; his passes deserved more assists than they got. Over the following seasons, players like these usually move back towards their expected numbers, while players far above them usually come back down.

## Limits

- **One season**, and gaps between goals and xG rarely last.
- **Assists depend on the finisher**, so a creator's assist gap says as much about his teammates as about him.
- **Broad positions.** Players are grouped by the first position listed for them, so some wingers appear as midfielders and some wing-backs as defenders.
- **Progressive actions favour full-backs**, who have more space. Centre-backs should really be compared with other centre-backs.
