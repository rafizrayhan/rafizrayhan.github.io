---
title: How strict will the referee be?
short: A model that predicts whether a Premier League match will be lenient, average or strict for cards, trained on 25 seasons. Its clearest finding isn't a prediction: Premier League matches have become much more card-heavy since 2022/23.
card: 25 seasons of matches show the Premier League has become far more card-heavy since 2022/23.
section: models
image: cards/trend.png
data: Premier League match data from 2001/02 to 2025/26: 9,380 matches
tools: Python, ordered logistic regression
links: Code on GitHub|https://github.com/rafizrayhan/EPL-Match-Card-Strictness-Predictor
---

Some Premier League matches pass with barely a yellow card. Others turn into a booking every ten minutes, with players surrounding the referee, managers in the technical area and a fourth official holding up a board that seems to have more names on it than the team sheet.

Anyone who has watched English football for a while will have noticed that the second kind of match seems to have become more common. Players complain about it, pundits debate it and fantasy football managers curse it. I wanted to look at it properly. **What makes a Premier League match a card-heavy one, can you predict it, and has the league really become stricter?**

## Three kinds of match

I took every Premier League match from 2001/02 to 2025/26, **25 seasons and more than 9,000 games**, and sorted them into three groups by the total number of yellow and red cards shown:

| Group | Total cards | Matches |
|---|---|---|
| **Lenient** | 0 to 2 | 3,265 |
| **Average** | 3 or 4 | 3,493 |
| **Strict** | 5 or more | 2,622 |

I used fixed numbers of cards for the groups, rather than, say, splitting every season into thirds. That's important. If each season were split into thirds, a third of matches would be "strict" every year by definition, and you could never see whether the league was changing. With fixed boundaries, the share of strict matches is free to rise or fall.

## The game has changed

![The share of lenient, average and strict matches in every season since 2001/02.](cards/trend.png)

The clearest finding isn't a prediction at all. It's a trend.

Through most of the 2010s, the Premier League averaged about **3.0 to 3.2 yellow cards per match**. Then, from 2022/23, it jumped. **Yellow cards per match hit a 25-season high in 2023/24, at 4.17 a match.**

The share of strict matches tells the same story. In the early 2010s, about a quarter of matches had 5 or more cards. **In 2023/24 and 2024/25, it was over 40%.** In other words, a card-heavy match went from being something that happened once every four games to something that happened almost every other game.

![Yellow and red cards per match, by season.](cards/line.png)

Red cards are much rarer and bounce around a lot from season to season, so they don't show the same clear pattern.

What caused the jump? The data can't say for certain. The timing fits with new instructions to referees from 2023/24, which asked them to clamp down on dissent, time-wasting and players surrounding officials. VAR may also play a part. But this project measures what happened, not why.

## What predicts a strict match?

Next, I built a model to see which features of a match push it towards more cards. Because the three groups have a natural order (lenient, then average, then strict), I used a type of model designed for ordered outcomes. It places every match on a single "strictness" scale and learns where the boundaries between the groups fall.

The model used six features of each match:

- **Total fouls.** How many fouls both teams committed.
- **One-sided fouling.** Whether one team committed far more fouls than the other.
- **Half-time score.** How far apart the teams were at half-time.
- **Time of season.** Early (August to November), middle (December to February) or late (March to May).
- **Team history.** How many yellow cards both teams averaged per game the season before.
- **Big match.** Whether it was a game between two of the traditional top six.

![What pushes a match towards more or fewer cards, according to the model.](cards/coef.png)

All six turned out to matter, and the results tell a story:

- **Fouls, by far.** The number of fouls was about three times more important than anything else. That's not surprising: you can't get a card without fouling.
- **Big matches.** Games between two top-six teams get more cards, **even with the same number of fouls**. The intensity of those matches seems to change how referees, and players, behave beyond what the foul count alone would predict.
- **Team history.** Teams that picked up lots of cards last season tend to do it again. Discipline, or the lack of it, is a lasting characteristic of a team, not just random noise.
- **One-sided fouling.** When one team commits far more fouls than the other, cards rise. Referees seem to respond to a pattern of fouling by the same side.

## Two surprises

The two most interesting findings were the ones that pushed cards down.

**When a match is already decided at half-time, there are fewer cards.** If one team is comfortably ahead, the second half tends to be calmer, and referees seem to let more go. There's less at stake, and less reason for anyone to make cynical fouls.

**In the final weeks of the season, there are fewer cards.** That's less obvious. You might expect tension to rise as titles and relegation are decided. But many late-season matches have little riding on them, and referees appear to be a little more lenient.

Both effects are small, but both are statistically solid.

## How good is the model?

To test the model fairly, I trained it on the seasons up to 2022/23 and tested it on the three seasons after, so it was always predicting matches it hadn't seen.

It picked the right group **41.3% of the time**, against **35.9%** for simply always guessing "average", the most common group. That's a real improvement, but a modest one. **The model is more wrong than right.**

There's an even bigger caveat. Most of the model's power comes from fouls, and you only know how many fouls there were once the match has been played. So this model is better described as explaining why a match ended up with lots of cards than as predicting it in advance. A stricter test would use only what's known before kick-off.

That's an honest result. Card counts in a single match carry a lot of genuine randomness: one mistimed tackle, one moment of dissent, one referee's mood. A ceiling of around 45% to 50% accuracy is probably realistic for any model built only from match-level features.

## What it means

For fans, players and fantasy managers, three things stand out:

1. **The league really has got stricter.** The jump since 2022/23 isn't your imagination. Card-heavy matches have become far more common.
2. **Big games and card-prone teams are where the cards are.** If two top-six sides meet and one of them was booked a lot last season, expect a busy afternoon for the referee.
3. **Calm matches stay calm.** When a game is decided early, or the season is winding down, expect fewer cards.

## Limits

- **Fouls do most of the work**, and they happen during the match. A stricter test would use only what's known before kick-off.
- **No referee names.** Some referees are much stricter than others, and the data doesn't say who refereed each match. That's probably the biggest missing piece.
- **Fixed thresholds.** The groups use fixed card counts so that the share of strict matches can change over time. The downside is that, as card rates rose, a model trained on earlier seasons had to predict a league that was booking players more often than the one it learned from.
