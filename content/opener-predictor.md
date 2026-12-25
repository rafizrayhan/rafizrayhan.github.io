---
title: Can you predict the opening weekend?
short: Predictions for every match of Gameweek 1 of 2026/27, made before a ball was kicked. The first weekend is the hardest to predict, with no current form, three promoted teams and new managers.
card: Gameweek 1 of 2026/27, predicted before kick-off from 25 seasons of matches.
section: models
image: opener/gw1.png
data: Premier League match data from 2000/01 to 2025/26, and the 2025/26 Championship for the promoted teams
tools: Python, multinomial logistic regression
links: Code on GitHub|https://github.com/rafizrayhan/EPL-2026-27-Opener-Predictor
---

The first weekend of a Premier League season is a strange time to predict football. Everyone has an opinion, and almost no one has any evidence. There's no form to go on. Squads have changed over the summer. New managers haven't played a competitive game. And every year, three promoted teams arrive with little or no recent Premier League history.

In 2026/27, the opening weekend was especially uncertain. **Coventry, Hull and Ipswich** came up from the Championship: Coventry's last top-flight season was 2000/01, and Hull's was nine years earlier. Liverpool and Chelsea both had new managers, Andoni Iraola and Xabi Alonso.

So it made a good stress test. **With no in-season information at all, can a model still say anything useful about the opening weekend?**

## How it works

The model learns from **25 seasons of Premier League matches**, about 9,000 games. For every team, it uses three measures of strength:

- **Points per game**: the simplest measure of how good a team was.
- **Goal difference per game**: a better guide to quality than points, because it's less affected by narrow wins and losses.
- **Shot dominance**: how many more shots a team took than it faced, per game. Shots are much more common than goals, so they show a team's level with less luck involved.

The model then learns how differences in those numbers between two teams translate into the chances of a home win, a draw or an away win.

## The most important rule: no peeking

There's one detail that matters more than any other. For every match in the training data, the model uses each team's strength from the **previous season** only, never from the season being predicted.

That might sound like a small technical choice, but it's the difference between an honest model and a useless one. If you predict a match in March using stats from the whole of that season, you're secretly using information from matches played after it. The model looks brilliant in testing, and then falls apart when you try to predict a real opening weekend, where you only have last season to go on.

## The promoted teams

The promoted teams were the hardest part. You can't just use their Championship numbers: winning lots of games in the second tier says little about how often you'll win in the first.

So I started from history. Across **75 promoted team-seasons**, newly promoted teams averaged **0.97 points per game** and a goal difference of **−0.63 per game** in their first Premier League season, about 0.41 points per game below the league average. That's roughly 37 points over a season: usually just enough, or just not enough, to stay up.

Then I adjusted each promoted team by its Championship form compared with the other two. **Coventry**, the champions, were nudged up. **Hull**, the weakest of the three in the Championship, were nudged down.

## How good is it?

I tested the model on the 2025/26 season, which it never saw during training.

| | Accuracy |
|---|---|
| The model | 46.3% |
| Always picking a home win | 42.6% |

The model beats the simplest guess, but only a little. And it **never predicted a draw**. Every draw in the test season was called as a home or away win.

That's not a bug in the code. A draw is rarely the single most likely result of a match: even between two evenly matched teams, it usually sits at around 25% to 30%. The model can tell which team is stronger, but it has nothing that tells it "these two teams are very close", which is when draws become more likely. Adding a measure of how close two teams are would be the obvious next step.

## The predictions

![The model's chances for every Gameweek 1 match of 2026/27.](opener/gw1.png)

| Match | Home | Draw | Away | Model's pick |
|---|---|---|---|---|
| Arsenal v Coventry | 76% | 17% | 7% | Arsenal |
| Man City v Bournemouth | 67% | 20% | 13% | Man City |
| Hull v Man United | 18% | 23% | 59% | Man United |
| Brentford v Tottenham | 49% | 26% | 26% | Brentford |
| Brighton v Aston Villa | 47% | 26% | 27% | Brighton |
| Nott'm Forest v Leeds | 46% | 27% | 27% | Forest |
| Crystal Palace v Everton | 46% | 28% | 26% | Palace |
| Fulham v Chelsea | 40% | 28% | 32% | Fulham |
| Ipswich v Sunderland | 39% | 29% | 32% | Ipswich |
| Newcastle v Liverpool | 37% | 27% | 36% | Newcastle (just) |

The model was most confident about **Arsenal at home to Coventry**, the biggest strength gap of the weekend, followed by Manchester City against Bournemouth. **Newcastle against Liverpool** was as close to a coin toss as the weekend got, which felt right for a big fixture with a new manager in the away dugout.

## What actually happened

Once the weekend was played, the model got **5 of its 10 picks right**: Arsenal (3-0 against Coventry), Manchester City (2-1 against Bournemouth), Brentford (3-0 against Tottenham), Brighton (4-0 against Aston Villa) and Ipswich (2-1 against Sunderland).

The misses were instructive:

- **Hull 2-0 Manchester United.** The model gave Hull just an 18% chance. It was the biggest upset of the weekend, and the start of [a difficult season for United](../man-utd-2026-27/index.html).
- **Newcastle 2-2 Liverpool.** The model's closest call ended in the one result it never picks: a draw.
- **Leeds won 1-0 at Forest, Chelsea won 3-2 at Fulham,** and **Everton beat Crystal Palace 2-0**. The model had that last fixture down as a Palace home game, but it was played at Everton, so the pick was wrong either way.

Five out of ten is about what you'd expect from a model that's right 46% of the time.

## What it means

Opening weekends are close to guesswork, even for a model with 25 seasons of data. The useful part is the chances, not the single pick. A 76% favourite like Arsenal should win most of the time. A 37% favourite like Newcastle is barely a favourite at all, and the model's "pick" in that match is almost meaningless.

That's true of football predictions in general. Anyone who tells you who will win a match without telling you how likely it is is leaving out the most important part.

## Limits

- **It never predicts draws.** The model can tell which team is stronger, but not how close two teams are.
- **No team news.** New signings, injuries and new managers aren't in the model.
- **Promoted teams are the weakest part**, since their strength is estimated from a different league with a simple adjustment.
- **Season averages only.** Recent form, such as the last five games of the previous season, isn't used.
