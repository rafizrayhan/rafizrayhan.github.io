---
title: Which Premier League attackers will be a goal threat next season?
short: A model that sorts Premier League attackers into four goal threat tiers for 2025/26, from their numbers in 2024/25, with the summer's transfers applied. It sorted last season's attackers correctly 88% of the time.
card: Sorting attackers into goal threat tiers for 2025/26, with the summer's transfers applied.
section: models
image: goal-threat/chart.png
data: FBref Premier League player data for 2023/24 and 2024/25 (via Kaggle): attackers with 900+ minutes
tools: Python, ordered logistic regression
links: Code on GitHub|https://github.com/rafizrayhan/EPL-2025-26-Attacker-Goal-Threat
---

Before every season starts, fans, pundits and fantasy football managers all ask the same question: who will be the dangerous forwards this year? Who's going to get the chances?

Last season's goals are the obvious guide, but they're a noisy one. A forward can score 15 goals one season from a handful of lucky finishes and 7 the next from better chances. What tends to last longer is **goal threat**: how often a player gets into good scoring positions in the first place.

So I asked: **can last season's numbers tell you which attackers will get the best chances next season?**

## Measuring goal threat

I measured goal threat with **non-penalty expected goals per 90 minutes (npxG/90)**. Expected goals gives every shot a value between 0 and 1 for how likely it was to be scored, based on where and how it was taken. Add up a player's shots, leave out penalties, and divide by the minutes he played, and you get a measure of how many good chances he gets per game, regardless of whether he scored them.

## Four tiers of goal threat

Rather than predict an exact number, which would be falsely precise, I sorted attackers into four tiers each season, by where they ranked among the Premier League's forwards with 900+ minutes:

| Tier | Share of attackers | Expected goals per 90 |
|---|---|---|
| **Elite** | Top 20% | 0.41 or more |
| **Strong** | Next 25% | 0.30 to 0.41 |
| **Moderate** | Next 30% | 0.16 to 0.30 |
| **Low** | Bottom 25% | Under 0.16 |

Because the tiers are set by ranking within each season, they stay fair even if the whole league scores more or less from one year to the next.

## The model

The model predicts a player's tier next season from his numbers this season. I chose measures that carry real information without simply repeating the thing being predicted:

- **Goals and assists per 90**: what he actually produced.
- **Expected assists per 90**: the quality of the chances he created for others.
- **Progressive carries and receptions**: how often he drives the ball forward and gets on the ball in dangerous areas.
- **Finishing**: goals compared with expected goals.
- **Age**: goal threat tends to rise into a player's mid-twenties and fall after.
- **Minutes per appearance**: a sign of how much his manager trusts him and how fit he is.

Because the four tiers have a natural order, from Low up to Elite, I used a type of model designed for ordered outcomes.

## Did it work?

To test it fairly, I trained the model on 2023/24 and tested it on 2024/25, so it was always predicting a season it hadn't seen.

It put **88% of attackers in the right tier**. Always guessing the most common tier would get 30%.

| | Predicted Low | Predicted Moderate | Predicted Strong | Predicted Elite |
|---|---|---|---|---|
| **Actually Low** | 26 | 0 | 0 | 0 |
| **Actually Moderate** | 8 | 23 | 0 | 0 |
| **Actually Strong** | 0 | 4 | 22 | 0 |
| **Actually Elite** | 0 | 0 | 0 | 20 |

**Every player it called Elite or Strong really was.** Most of its mistakes were at the bottom, between Moderate and Low, where small differences in a few shots can move a player across the line. And it never got a player wrong by more than one tier.

That's a strong result, and it says something about football as much as about the model: **goal threat is a lasting quality**. Players who get lots of good chances one season mostly get lots the next.

## Before predicting: the transfer window

A prediction for 2025/26 is only useful if players are at the right clubs. So before predicting, I applied every confirmed summer 2025 transfer:

- **Players who left the league were removed**, including Luis Díaz, Darwin Núñez, Son Heung-min, Kevin De Bruyne and Christopher Nkunku.
- **Players who moved between Premier League clubs were moved**, such as Bryan Mbeumo and Matheus Cunha to Manchester United, Alexander Isak to Liverpool, João Pedro and Liam Delap to Chelsea, and Eberechi Eze and Noni Madueke to Arsenal.
- **The three relegated clubs** (Southampton, Leicester and Ipswich) were left out.

## The 2025/26 predictions

![Each attacker's predicted goal threat tier for 2025/26.](goal-threat/chart.png)

The chart shows every attacker by club, placed by his goal threat in 2024/25 and coloured by his predicted tier for 2025/26.

A few things stand out:

- **Erling Haaland** had the highest goal threat in the league by a distance, and is a clear Elite prediction.
- **Liverpool's front line** looked fearsome: Alexander Isak and Mohamed Salah were both predicted Elite.
- **Some less famous names make the Elite tier**, such as Yoane Wissa, Rodrigo Muniz, Eddie Nketiah, Evanilson and Beto. They may not have the reputations of the biggest stars, but they got into good scoring positions very often.
- **Some big names don't.** Bryan Mbeumo, who scored plenty of goals in 2024/25, is predicted Moderate, because many of his goals came from chances worth less than they looked. Phil Foden and Bukayo Saka also sit outside the Elite tier.

## What it means

Goal threat carries over from one season to the next much better than goals do, because it's built from many chances, not a few finishes. A tier is a useful way to say it: not a precise number, but a sensible expectation. For a fantasy manager or a scout, an Elite-tier player with a disappointing goal tally is often a better bet than a Moderate-tier player who's just had a lucky season.

## Limits

- **It favours strikers.** Expected goals measure shots, so wide forwards and creative players, such as Jeremy Doku and Jadon Sancho, are underrated. A fairer version would judge wingers on chance creation and carrying instead.
- **New arrivals are invisible.** Players joining from abroad, like Viktor Gyökeres, Florian Wirtz, Hugo Ekitike and Benjamin Šeško, have no Premier League numbers, so they don't appear. Clubs that rebuilt with signings from abroad are underrated.
- **Promoted clubs and Wolves are left out**, because they had no representative attacker data from 2024/25.
- **Small data.** With only 212 player-seasons, the model's individual weights are unreliable, even though the test result is real. More seasons would make it sturdier.
