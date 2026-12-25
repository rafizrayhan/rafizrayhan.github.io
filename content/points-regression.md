---
title: What really predicts a team's points?
short: Home advantage is real but small. Last season's points seem to predict this season's very well, until you account for which club it is. Most of the season-to-season pattern is simply that good clubs stay good.
card: Home advantage, last season's form, or just the club? Mostly the club.
section: archive
image: points-regression/chart.png
data: Premier League match results, five seasons from 2020/21 to 2024/25
tools: Python, statsmodels
links: Code on GitHub|https://github.com/rafizrayhan/EPL-Performance-Regression-Analysis
---

Ask fans why their team did well and you'll get a range of answers. "We were unbeatable at home." "We carried our momentum from last season." "We're a big club; we always finish near the top." Ask why their team did badly and you'll hear the reverse.

Each of those answers is really a claim about what drives results: **home advantage**, **form carried over from last season**, or **the club itself**: its money, its squad, its structure. I wanted to test them against each other. **Which of these actually predicts how many points a Premier League team will get?**

This was one of my earliest projects, and an introduction to regression: a statistical method for measuring how much one thing is linked to another.

## The data

I used every Premier League match result from **five seasons, 2020/21 to 2024/25**. With 380 matches a season and two teams in each, that's **3,800 team results**. Each team gets 3 points for a win, 1 for a draw and 0 for a loss.

I then built three simple models, each one testing a different explanation.

## Model 1: home advantage

The first model asks one question: **how many more points do home teams get?**

Over the five seasons, home teams earned on average **1.52 points per match**, and away teams 1.25. That's a difference of **0.28 points per match**, about 5 extra points over a 19-game home season. It's a real effect: far too consistent to be chance.

But here's the catch. Home advantage on its own explains only about **1% of the difference between results**. In statistical terms, that's what the model's **R²** measures: the share of the variation in results that the model explains, from 0% (nothing) to 100% (everything). An R² of 1% means that knowing whether a team was at home tells you almost nothing about whether it won.

That makes sense. A home game against Manchester City is still a very different prospect from an away game at a relegation side.

There's a striking footnote in the data. In **2020/21**, when matches were played in empty stadiums because of the pandemic, **away teams actually earned more points than home teams**: 1.43 per match against 1.36. In every season since, with fans back, home teams have come out ahead, by as much as 0.6 points per match in 2022/23. It's about as clear a sign as you'll get that a big part of home advantage is the crowd.

![How much of the difference between teams each model explains.](points-regression/chart.png)

## Model 2: last season's points

The second model looks at whole seasons. It asks: **if you know how many points a team got last season, how well can you predict this season?**

The answer looks impressive. Last season's points explain about **half of the difference between teams** this season (an R² of 50%). On average, **every point a team won last season was worth about 0.76 points this season**.

Taken at face value, that looks like strong evidence for momentum. A team that had a great season tends to have another one. Fans and pundits talk about it all the time: confidence, belief, a winning habit.

## Model 3: the club

But there's an obvious alternative explanation. Maybe teams that did well last season do well again not because of momentum, but because **they're the same good clubs**. Manchester City finished with 86, 93, 89 and 91 points over four of these seasons. That's not momentum carrying over from one year to the next. That's a club with an outstanding squad, coach and budget being consistently excellent.

To test this, the third model adds **which club each team is**. In statistics this is called adding **fixed effects**: it gives each club its own baseline level, so the model can separate "this club is always good" from "this club had a good season last year".

The result was striking. With the club taken into account:

- The model now explained **78% of the difference between teams**, much more than before.
- **The effect of last season's points almost disappeared**, from 0.76 to just 0.03. Once you know which club it is, last season's result tells you almost nothing extra.

## What it means

What looks like momentum from one season to the next is mostly **the same clubs being good year after year**. Their money, squads, managers and structures stay similar from season to season, so their results do too.

That has a practical lesson. When a big club has a bad season, as Manchester United and Tottenham did in 2024/25, fans often fear a long decline driven by lost confidence and bad habits. This analysis suggests the more important question is whether the club's underlying quality has changed. If the money, the squad and the structure are still there, a bounce back is more likely than the bad season suggests.

And the reverse is a warning for overachievers. A smaller club that has a brilliant season without changing its underlying resources shouldn't expect "momentum" to carry it to another one.

## What I learned

This was a first lesson in a trap that runs through all of data analysis: **a strong link between two things doesn't mean one causes the other**. Last season's points and this season's points are strongly linked, but mainly because both are caused by something else: the club. Adding the right control turned an apparently big effect into almost nothing.

## Limits

- **Five seasons** is a short window, and promoted teams have no previous Premier League season, so they drop out of models 2 and 3.
- **Club identity hides the reasons.** It tells you that big clubs stay good, not why: money, coaching, recruitment and history are all bundled together.
- **Simple models.** These are basic regressions. A fuller model would include squad value, wages or underlying performance like expected goals.
