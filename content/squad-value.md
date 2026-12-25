---
title: Does money predict the Premier League table?
short: A model that predicts the 2025/26 table from pre-season squad values and last season's form. It gets the broad shape right, but last season's form matters more than money, and promoted Sunderland broke it completely.
card: Squad value and last season's form get the table's shape right. Sunderland broke the model.
section: models
image: squad-value/pred_actual.png
data: Premier League results 2019/20 to 2025/26, Transfermarkt squad values on 1 September each season
tools: Python, ordered logistic regression
links: Code on GitHub|https://github.com/rafizrayhan/EPL-2526-Squad-Value-Season-Predictor
---

Football fans often say money buys success. And in the Premier League, the evidence is everywhere: the clubs with the biggest budgets win most of the titles, and promoted clubs with the smallest squads usually go straight back down. But "usually" is doing a lot of work in that sentence. Leicester won the league in 2016 with a squad that cost a fraction of their rivals'. Chelsea have spent more than a billion euros on players in recent years and spent much of that time outside the top four.

So I wanted to put a number on it. **How much of the Premier League table can you predict from squad values alone, before a ball is kicked?** And which teams do the money and the table disagree about?

## Two simple ingredients

The model is deliberately simple. For every match, it uses just two things:

**1. The difference in squad value** between the two teams. I added up the Transfermarkt valuations of every player at each Premier League club on **1 September**, the day after the summer transfer window closes. That captures the squad each team actually takes into the season.

**2. The difference in last season's points per game.** Money tells you about a squad's quality on paper. Last season's results tell you how well that kind of squad, and that club, actually performed.

Promoted teams need special handling, because they have no Premier League results from last season, and Championship results aren't comparable. So they get the average points per game of promoted teams in their first season back, which over the training seasons was **0.83 points per game**, about 32 points over a season.

## A fair test

I trained the model on **six seasons, 2019/20 to 2024/25** (2,250 matches), then tested it on **2025/26**, a season it had never seen. For every match, the model gives a chance of a home win, a draw and an away win. Turn those into expected points (3 for a win, 1 for a draw) and add them up over 38 games, and you get a predicted final table, built entirely from information available before the season started.

## Form matters more than money

Both ingredients mattered, and both were statistically solid. But one stood out: **last season's form carried more weight in the model than squad value did**.

That's interesting. It suggests that what a club did last season captures things money doesn't: the manager, the system, how well the squad fits together, how good the club is at turning spending into points. Two clubs with the same squad value can be very different teams.

Money still matters a lot. On its own, a team's squad value lined up with its final points with a correlation of 0.66. The two most valuable squads, Manchester City and Arsenal, finished first and second. But the next two, Chelsea and Liverpool, finished 10th and 5th, while Manchester United and Aston Villa reached the top four with squads worth around two-thirds as much. So the link is real, but far from perfect.

## Predicted against actual

![Each team's predicted finishing position against where it actually finished in 2025/26.](squad-value/pred_actual.png)

| Team | Predicted | Actual |
|---|---|---|
| Arsenal | 2 | 1 |
| Manchester City | 3 | 2 |
| Manchester United | 11 | 3 |
| Aston Villa | 6 | 4 |
| Liverpool | 1 | 5 |
| Bournemouth | 9 | 6 |
| Sunderland | 20 | 7 |
| Brighton | 8 | 8 |
| Brentford | 12 | 9 |
| Chelsea | 4 | 10 |
| Tottenham | 10 | 17 |
| Wolves | 15 | 20 |

The predicted table matched the real one reasonably well, with a **rank correlation of 0.53**, which is statistically significant. It got the broad structure right: Arsenal and Manchester City near the top, as predicted. But it missed plenty of individual teams, some by a long way.

## The biggest misses

![Squad value against points won in 2025/26.](squad-value/value_points.png)

**Sunderland** were predicted 20th and finished 7th. Their squad value was around **€90m, the smallest in the league**. Everything the model knows said they'd go straight back down. Instead, they had one of the great promoted seasons. A newly promoted team with good recruitment, a clear way of playing and real momentum is invisible to a model built on money.

**Manchester United** were predicted 11th, based on a poor previous season, and finished 3rd. That's the flip side of form mattering so much: when a club turns things around quickly, a model built on last season is slow to notice.

**Liverpool** were predicted 1st, as defending champions with a hugely valuable squad, and finished 5th.

**Chelsea** were predicted 4th and finished 10th, with a squad valued at around **€1bn**. If there's one team that shows money isn't enough on its own, it's Chelsea.

**Tottenham** were predicted 10th and finished 17th, uncomfortably close to relegation.

## How good is it match by match?

At the level of individual matches, the model is modest. It picked the right result **44.5% of the time** in the test season, against **43.6%** for simply always picking a home win. Like every football model I've built, and like [the bookmakers' odds](../betting-odds/index.html), it couldn't predict draws at all.

That's a reminder that predicting a whole table is easier than predicting individual matches. Over 38 games, a lot of the randomness in single matches averages out.

## What it means

Money and form set the broad shape of the table. The best-funded teams usually finish near the top, and the weakest near the bottom. If you had to bet on the final table in August with only these two numbers, you'd get a lot right.

But the most interesting stories of a season are exactly the ones a money model can't see: Sunderland's rise, Chelsea's struggles, United's recovery. Those are made by managers, recruitment, team spirit and luck. That's what makes football worth watching, and it's also why squad value alone will never tell you the whole story.

## Limits

- **Promoted teams are always underrated** by a model like this. It can't tell a strong promoted side from a weak one.
- **Squad values are estimates** from Transfermarkt, added up from individual player valuations, not real wages or fees.
- **No managers, injuries or tactics.** The model only knows money and last season.
- **One test season.** Any single season contains a lot of variation that no model can explain.
