---
title: Which Premier League forwards were clinical, and which were wasteful?
short: Goals against expected goals for 77 Premier League forwards in 2024/25. Most forwards scored close to what their chances deserved. A handful, including Bryan Mbeumo, Chris Wood and Rodrigo Muniz, scored well above it.
card: Goals against expected goals for 77 forwards. True outliers are rare.
section: archive
image: forwards-xg/scatter.png
data: FBref Premier League 2024/25 player statistics: 77 forwards with 900+ minutes
tools: Python, pandas, Matplotlib
links: Code on GitHub|https://github.com/rafizrayhan/EPL-Forwards-xG-Scatter-2024-25
---

Every season, some strikers seem to score from nothing while others miss chances a child would bury. Fans call the first kind "clinical" and the second "wasteful", and those labels can make or break a reputation, and a transfer fee.

But judging finishing by eye is hard. A striker who scores 15 goals might have been brilliant, or he might have been given 15 easy chances. A striker who scores 5 might have been terrible, or he might have played for a team that never got him the ball in the box. **So which Premier League forwards in 2024/25 genuinely scored more than their chances deserved, and which scored fewer?**

## Measuring finishing with expected goals

The tool for this is **expected goals (xG)**. Every shot is given a value between 0 and 1 for how likely it was to be scored, based on thousands of similar shots: where it was taken from, the angle, whether it was a header or a volley, and so on. A tap-in might be worth 0.8. A shot from 25 yards might be worth 0.04.

Add up all of a player's shots and you get the number of goals an average finisher would have scored from his chances. Compare that with how many he actually scored, and you have a simple measure of finishing.

To compare players fairly, I used **goals per 90 minutes and xG per 90 minutes**, so that a player who played 1,000 minutes can be compared with one who played 3,000. I included every forward with **900+ minutes** in the 2024/25 Premier League: **77 players**.

## The chart

![Goals per 90 against xG per 90 for 77 Premier League forwards. Above the line means scoring more than expected.](forwards-xg/scatter.png)

Each dot is a forward. Across the bottom is the quality of chances he got per game (xG per 90). Up the side is how many he actually scored per game. The dashed diagonal line is where goals exactly equal xG. **Above the line means scoring more than his chances were worth; below means scoring fewer.**

## Most forwards sit close to the line

The first thing the chart shows is that **most forwards finish about as well as you'd expect**. 53 of the 77 were within 0.1 goals per 90 minutes of their xG. Over a season, most strikers score roughly what their chances deserve.

That includes the league's best strikers. **Erling Haaland scored 22 goals from 22.0 xG**, almost exactly on the line. **Mohamed Salah (29 goals) and Alexander Isak (23)** sat a little above it. What made them the top scorers wasn't extraordinary finishing. It was getting more high-quality chances than anyone else, then taking them at a normal or slightly better rate.

## The clinical five

The five forwards furthest above the line:

| Player | Club | Goals per 90 | xG per 90 | Difference |
|---|---|---|---|---|
| Bryan Mbeumo | Brentford | 0.53 | 0.32 | +0.21 |
| Marcus Rashford | Manchester United | 0.37 | 0.16 | +0.21 |
| Rodrigo Muniz | Fulham | 0.75 | 0.54 | +0.21 |
| Chris Wood | Nottingham Forest | 0.61 | 0.41 | +0.20 |
| Cody Gakpo | Liverpool | 0.47 | 0.33 | +0.14 |

**Bryan Mbeumo** stands out most, because he did it over a full season. He played more than 3,400 minutes and scored **20 goals from chances worth 12.3 xG**. That's one of the best finishing seasons in the league, and it helped earn him a big move to Manchester United that summer.

**Chris Wood** did something similar over almost as many minutes: 20 goals from 13.4 xG, a big part of Nottingham Forest's surprise push for Europe.

**Rashford and Muniz** need more caution. Both played under 1,000 minutes in the league, so a couple of extra goals makes a big difference to their per-90 rates. They might be good finishers, or they might simply have had a good few months.

## The wasteful five

The five forwards furthest below the line:

| Player | Club | Goals per 90 | xG per 90 | Difference |
|---|---|---|---|---|
| Cameron Archer | Southampton | 0.12 | 0.36 | −0.24 |
| Eddie Nketiah | Crystal Palace | 0.26 | 0.50 | −0.24 |
| Sávio | Manchester City | 0.05 | 0.26 | −0.21 |
| Dominic Calvert-Lewin | Everton | 0.17 | 0.38 | −0.21 |
| Christopher Nkunku | Chelsea | 0.29 | 0.47 | −0.18 |

**Eddie Nketiah** and **Cameron Archer** were furthest below their chances. Nketiah's case is interesting: his xG per 90 of 0.50 was among the highest in the league, meaning he was getting into excellent positions. He just wasn't scoring from them, with only 3 goals from chances worth 5.8.

**Sávio** is a slightly different case. He's a winger more than a striker, and took fewer shots, but scored only once from chances worth 5.0. **Dominic Calvert-Lewin** had a similar season at Everton: 3 goals from 6.7 xG.

## Does it last?

Here's the important question for any club or fantasy manager: **will the clinical stay clinical, and the wasteful stay wasteful?**

Mostly, no. My later research on [how long stats take to become reliable](../metric-reliability/index.html) found that finishing (goals minus xG) is the least reliable attacking stat of all: it never settles, even over several seasons. And my [next-season goals project](../next-season-goals/index.html) found that players who beat their xG one season usually come back towards it the next.

So the honest reading of this chart is:

- Getting good chances (being far to the right on the chart) is a real, repeatable skill.
- Scoring more or fewer than those chances deserve (being far above or below the line) is mostly a one-season story.

Nketiah, getting into great positions, is probably a better bet for next season than his goal tally suggests. Some of the clinical five may come back down to earth.

## Limits

- **One season** is a small sample for finishing.
- **Per 90 rates** can be extreme for players near the 900-minute cut-off.
- **Penalties are included** in both goals and xG, which slightly favours penalty takers like Mbeumo.
- **One xG model**, FBref's (from Opta).
