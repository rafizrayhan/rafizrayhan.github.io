---
title: How many points do you need at halfway to stay up?
short: Thirty Premier League seasons show what the table at halfway really says about relegation. Sixteen points is a coin flip, 21 makes a team 90% safe, and a third of the teams in the bottom three at halfway stay up.
card: Thirty seasons of Premier League tables turned into real survival odds, from the halfway point to the final day.
section: models
image: survival/halfway_points.png
data: Every Premier League team-season from 1996/97 to 2025/26 (600 team-seasons), with points and goal difference after every game
tools: Python, logistic regression, leave-one-season-out testing
links: Code on GitHub|https://github.com/rafizrayhan/premier-league-survival
---

Around the turn of the year, every Premier League season reaches its halfway point. Each team has played the other 19 once, and the table starts to look like it means something.

It's also when the old sayings come out. Bottom at Christmas, down in May. Forty points and you're safe. A team that's in trouble at halfway is usually written off.

I wanted to know how much of that is true. So I took every Premier League season since 1996/97, worked out each team's points after every single game, and checked who actually went down.

## The data

That's 30 seasons, 600 team-seasons and 90 relegations. The results come from two free sources. Where both have the same seasons, every team's final points agree exactly.

A team counts as relegated if it wasn't in the Premier League the next season. That way, the points deductions some clubs have received, such as Everton's in 2023/24, are handled by what actually happened, not by recalculating the table. Exactly three teams went down in every season.

## What the halfway table says

Here is what happened to teams depending on their points after 19 games:

| Points at halfway | Teams | Went down |
|---|---|---|
| 10 to 11 | 11 | 82% |
| 12 to 13 | 18 | 72% |
| 14 to 15 | 32 | 66% |
| 16 to 17 | 41 | 34% |
| 18 to 19 | 44 | 30% |
| 20 to 21 | 53 | 13% |
| 22 to 23 | 58 | 7% |
| 24 to 25 | 44 | 2% |
| 26 or more | 291 | 0% |

The drop between 15 and 16 points is striking. Below that line, most teams went down. Above it, most survived. And not one team with 26 points or more at halfway has ever been relegated.

To turn that into odds, I used a logistic regression, a standard model for yes-or-no outcomes. It reads points at halfway as a chance of relegation.

![The chance of relegation by points after 19 games. Sixteen points is a coin flip, 21 points is 90% safe and 27 points is 99% safe.](survival/halfway_points.png)

- **16 points** at halfway is a coin flip: 50% stay up.
- **18 points**: 75% stay up.
- **21 points**: 90% stay up.
- **27 points**: 99% stay up.

Every extra point at halfway cuts a team's odds of going down by about 30%. That's why the gap between 15 and 18 points feels so big in practice.

## Great escapes and great collapses

The odds are not destiny. Some teams have beaten them spectacularly.

![Points after every game for West Brom 2004/05, Newcastle 2021/22 and Blackpool 2010/11, against the typical path of the team that finished 17th.](survival/escapes.png)

**West Brom in 2004/05** had 10 points at halfway, the lowest of any team that stayed up. They survived on the final day with 34 points, still the lowest total ever to avoid relegation in a 20-team Premier League.

**Newcastle in 2021/22** had 11 points at halfway. A takeover and a busy January later, they finished 11th with 49 points.

And it works the other way. **Blackpool in 2010/11** had 25 points at halfway, comfortably mid-table. They won only three more games and went down with 39.

## Bottom three at Christmas, down in May?

Only partly. Of the 90 teams in the bottom three at halfway, **60 went down and 30 stayed up**.

![The share of teams in the bottom three who went down, by games played: 56% after 10 games, 67% at halfway and 78% after 30 games.](survival/bottom_three.png)

The bottom three only become reliable late in the season. After 10 games, just over half of them go down. At halfway, two-thirds. Even after 30 games, more than one in five of the bottom three still escape.

## The 40-point myth

Managers often say 40 points is the target. It's a good rule of thumb, but it isn't the line.

Over these 30 seasons, the team that finished 17th, the last safe place, ended with a median of **38 points**, and never more than 44. Only 9 of the 30 needed 40 or more. Meanwhile, 43 teams have stayed up with fewer than 40.

Forty isn't completely safe either. Sunderland went down with 40 points in 1996/97, Bolton with 40 in 1997/98, and West Ham with 42 in 2002/03.

## Does last season matter?

Points tell most of the story, but not all of it. I tested what else helps predict relegation, again by predicting each season with a model that never saw it.

- **Goal difference** adds almost nothing once you know a team's points.
- **Last season's record** helps, especially early on. Newly promoted clubs, and teams that finished low the year before, are more likely to go down than their points alone suggest. A team that was good last season is more likely to recover.

That second effect fades as the season goes on. It improves the predictions up to about game 20 and makes no difference after game 25, by which point the table has said everything it is going to say.

How reliable is the final model? At halfway, when it gave teams around a 21% chance of going down, 21% of them did. Around 60%, 62% did. Over 90%, 95% did. And across all seasons, the chances it gives add up to an average of exactly three relegations a season.

## This season

![This season's relegation chances from points, goal difference and last season's record.](survival/this_season.png)

Applying the model to the 2026/27 table after 16 games (results up to 21 December), **Ipswich** look in the deepest trouble at 82%, followed by **Coventry** (58%) and **Crystal Palace** (50%).

The most interesting case is **Manchester United**. With 11 points after 16 games, a model based on points and goal difference alone gives them a 65% chance of going down. But they finished last season with 71 points, and teams that were good the year before tend to recover. Adding that brings their chance down to **25%**.

That is close to what my [Premier League predictor](../epl-predictor/) says (20%), even though it works in a completely different way, by simulating the rest of the season from each team's underlying strength. When two very different methods land in the same place, that's a good sign.

## What this can't tell you

The model only knows the table and last season. It can't see injuries, a new manager, January signings or whether a team is playing better than its results. That's why the predictor, which does look at underlying performance, is a useful second opinion.

Each team's chance is also worked out on its own, so in any one season the chances don't have to add up to exactly three. And while 600 team-seasons is a lot, 90 relegations is not, so the odds for very unusual situations are less certain.

## What it means

The halfway table is a strong signal, but not a verdict. Sixteen points is a coin flip, 21 is close to safe, and a third of the teams in the bottom three will still be in the league next season.

For the teams at the bottom right now, history is clear about what they need: around 20 points by halfway, and something closer to 38 than 40 by May. And it has a reminder for everyone else: West Brom, Newcastle and Blackpool all show that half a season is a long time.
