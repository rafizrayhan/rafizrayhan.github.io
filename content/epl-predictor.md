---
title: Can a simple model predict Premier League results?
short: A live predictor that gives win, draw and loss chances for every Premier League match, updates every day, and keeps a public record of how it did. It beats simple averages comfortably. It doesn't beat the bookmakers.
card: Win, draw and loss chances for every match, updated daily, with an honest record against the bookmakers.
section: models
data: football-data.co.uk results, shots and bookmaker odds; openfootball fixture list
tools: Python, GitHub Actions, HTML, CSS, JavaScript
links: Open the predictor|https://rafizrayhan.github.io/epl-predictor
links: Code on GitHub|https://github.com/rafizrayhan/epl-predictor
---

Every weekend, dozens of websites, newspapers and social media accounts publish predictions for Premier League matches. Some come from pundits, some from computer models, some from people selling betting tips. Almost none of them tell you how often they were wrong.

That bothered me. A prediction without a track record is just an opinion. So I set out to build something different: **a predictor for every Premier League match, updated every day, with its whole track record out in the open**, including the parts that don't flatter it.

## Why football is hard to predict

Before getting into the model, it's worth saying why this is difficult.

Football is a low-scoring sport. Most matches are decided by one goal or less, and a single deflection, penalty or goalkeeping error can change the result. Draws happen in roughly a quarter of matches. And the better team often doesn't win: a side can dominate for 90 minutes and lose to one counter-attack.

So any honest predictor will be wrong a lot. The question isn't whether it gets every match right. It's whether its probabilities are sensible: when it says a team has a 70% chance of winning, do teams in that position actually win about 70% of the time?

## How it works

The model is based on a well-known approach from football statistics, first published by two statisticians, Mark Dixon and Stuart Coles, in the 1990s. It works in three steps.

**1. Rate every team.** Each team gets an attack rating (how many goals it tends to score) and a defence rating (how many it tends to concede), worked out from its past results. A home team also gets a small boost.

**2. Predict the score.** For any match, the two teams' ratings give an expected number of goals for each side. From that, the model works out the chance of every possible score: 0-0, 1-0, 1-1, 2-1, and so on. It also makes a small correction for low scores like 0-0 and 1-1, which happen a bit more often than simple maths predicts.

**3. Add them up.** Add together all the scores where the home team wins, and you get the chance of a home win. Do the same for draws and away wins.

A few details make it fairer:

- **It looks at shots as well as goals.** Goals are rare and noisy. A team can play well and not score, or play badly and win. Shots on target are much more common, so they show a team's level faster. The ratings use **70% goals and 30% shots on target**.
- **Recent matches count more.** A match loses half its weight after a year, so the ratings follow a team's current level rather than its reputation.
- **It updates every day by itself.** An automatic job downloads the latest results, refits the model and rebuilds the website, with no one touching it.

## Predictions you can't change

This is the part I care about most. It's easy for a predictor to look good if it can quietly change its predictions after the match.

So every day, the model saves a prediction for every remaining match. **The one saved before match day is the one that gets scored.** Every saved prediction goes into a public history that shows exactly when it was made, and an automatic test checks that no prediction can change after match day. Nothing can be edited afterwards.

## The rest of the season

The site also predicts the final table. It simulates every remaining match of the season **10,000 times**, using the model's probabilities and allowing for uncertainty in each team's rating. Count up where each team finishes across those 10,000 seasons, and you get each team's chances of winning the title, finishing in the top four or being relegated.

## How good is it?

To test the model fairly, I ran it on five past seasons, predicting each match using only the matches played before it, exactly as it would have worked live. I compared it with two benchmarks:

- **Bookmakers:** the average betting odds, with the bookmakers' profit margin removed. This is the toughest benchmark there is, because the betting market includes huge amounts of money and information.
- **Average rates:** the simplest possible prediction, using how often home wins, draws and away wins happened in general.

The first measure is **accuracy**: how often the model's most likely result was the actual result.

| Season | Model | Bookmakers |
|---|---|---|
| 2021/22 | 55.0% | 57.9% |
| 2022/23 | 53.2% | 56.1% |
| 2023/24 | 58.7% | 58.9% |
| 2024/25 | 52.4% | 54.2% |
| 2025/26 | 48.7% | 49.5% |

The second is the **Brier score**, which measures how good the probabilities are, not just the pick. It punishes a model for being confidently wrong. Lower is better.

| Season | Model | Bookmakers | Average rates |
|---|---|---|---|
| 2021/22 | 0.564 | 0.554 | 0.648 |
| 2022/23 | 0.596 | 0.574 | 0.639 |
| 2023/24 | 0.544 | 0.533 | 0.638 |
| 2024/25 | 0.590 | 0.579 | 0.657 |
| 2025/26 | 0.614 | 0.610 | 0.656 |

**The bookmakers were better in all five seasons**, on both measures. That's the honest result.

But look at the gaps. The model is a long way ahead of simple averages, and close to the bookmakers. In 2023/24 its accuracy was within 0.2 percentage points of the market. In 2025/26 it was within 0.8.

## Why the bookmakers win

The bookmakers have information the model doesn't. They know about injuries and suspensions. They see team news an hour before kick-off. They know when a manager is about to be sacked, when a team is resting players for a cup match, or when a club has nothing left to play for. The model knows none of that. It sees only results and shots.

So the gap between the model and the bookmakers is, roughly, **what team news and inside information are worth**. And the fact that the gap is small says something interesting: most of what decides a football match is already in the results and shots.

## Why it almost never picks a draw

One quirk worth explaining: the model almost never predicts a draw. That isn't a bug. In most matches, a draw is about a 25% chance, while one of the two teams usually has a better chance of winning. So a draw is rarely the single most likely result, even though draws happen a lot. Bookmakers have exactly the same issue.

## What it means

Getting about half of football results right sounds poor, but football is hard to predict: draws are common, and one goal changes everything. A model built only from results and shots gets close to the bookmakers. The gap that's left is what team news is worth.

The bigger point is about trust. Any predictor can claim to be good. This one shows every prediction it made, when it made it, and how it did. That's the standard I think all football predictions should meet.

## Limits

- **No team news.** It doesn't know about injuries, suspensions, transfers, new managers or line-ups.
- **It almost never picks a draw**, because a draw is rarely the single most likely result.
- **The test isn't fully untouched.** The settings were chosen on earlier seasons, and one tweak, a lower starting rating for promoted teams, was dropped after it didn't help on the test seasons.
- **It's not betting advice.**
