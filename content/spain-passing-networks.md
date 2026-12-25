---
title: Who did Spain's passing really run through?
short: Not the famous midfielders. At four tournaments from 2018 to 2024, the player most involved in Spain's passing was always a centre-back. Sergio Busquets was never the hub, and the width moved from the full-backs to the wingers.
card: At four tournaments, Spain's passing always ran through a centre-back, never the midfield pivot.
section: analysis
image: spain-passing/part1.png
data: StatsBomb open data: Spain's 21 matches at World Cup 2018, Euro 2020, World Cup 2022 and Euro 2024, plus all 112 team-tournaments for comparison
tools: Python, network analysis
links: Read it on Medium|https://medium.com/@rafiz.hridoy/the-passing-machine-that-learned-to-run-f37407ce1ad7
links: Code on GitHub|https://github.com/rafizrayhan/statsbomb-spain-passing-networks
---

When people talk about Spain's passing game, they usually talk about midfielders. Xavi and Iniesta in the golden era. Then Sergio Busquets, the calm pivot at the base of midfield. Then Rodri and Pedri. The assumption is that Spain's football flows through the middle of the pitch, and that the team is only as good as its central midfielders.

But is that what the data shows? Spain played 21 matches across their last four tournaments in StatsBomb's free event data: the 2018 World Cup, Euro 2020, the 2022 World Cup and Euro 2024, which they won. That's enough to build a picture of how the team actually passed the ball, and to ask: **who was Spain's passing really built around?**

## What a passing network shows

A passing network is a simple picture of how a team plays. Each player becomes a dot, placed at his average position when he passed or received the ball. The bigger the dot, the more involved he was in the passing. The thicker the line between two players, the more often they passed to each other.

At a glance, you can see a team's shape, who links up with whom, and where the ball tends to go. I built one for each of Spain's four tournaments, using every minute of the first 90 in every match and only open-play passes, so corners, free kicks and throw-ins don't distort the picture.

![Spain's passing networks at four tournaments. Bigger dots are players more involved in the passing; thicker lines mean more passes between two players.](spain-passing/part1.png)

| Tournament | Matches | Result | Usual shape |
|---|---|---|---|
| World Cup 2018 | 4 | Round of 16, lost on penalties to Russia | 4-3-3 |
| Euro 2020 | 6 | Semi-final, lost on penalties to Italy | 4-3-3 |
| World Cup 2022 | 4 | Round of 16, lost on penalties to Morocco | 4-3-3 |
| Euro 2024 | 7 | Champions, 7 wins from 7 | 4-2-3-1 |

Three tournaments ending in penalty shootouts, then a trophy. What, if anything, changed underneath?

## The hub was always a centre-back

![Each player's share of Spain's passing at each tournament.](spain-passing/part2.png)

To find the "hub", I measured each player's share of all the passes Spain made while he was on the pitch, counting both the passes he made and the passes he received. That makes it fair to compare players who played different numbers of minutes.

The answer was the same every time. The player most involved in Spain's passing was:

| Tournament | Top three by share of passes |
|---|---|
| 2018 | Sergio Ramos 14.5%, Isco 14.3%, Koke 13.2% |
| Euro 2020 | Aymeric Laporte 13.4%, Pau Torres 12.3%, Koke 11.5% |
| 2022 | Rodri 17.3%, Laporte 15.6%, Jordi Alba 13.4% |
| Euro 2024 | Laporte 14.0%, Rodri 13.5%, Fabián Ruiz 13.0% |

**A centre-back, at all four tournaments.** In 2022 that was Rodri, a midfielder by trade, who was playing in central defence.

This makes sense once you think about how Spain play. When a team keeps the ball for long spells, the opponent often sits back and lets the centre-backs have it. The centre-backs then become the players who start almost every move, recycling the ball and waiting for a gap.

## Is that unusual?

Partly. To check, I ran the same calculation for every team at all four tournaments, 112 team-tournaments in total. **The hub was a centre-back for 42% of teams**, and for 47% of the best passing sides. So it's common, but Spain had one every single time.

Germany, the other great passing team of the period, were different. They mostly ran through a midfielder: **Toni Kroos was their hub at three of the four tournaments**.

Spain also had more of the passing than anyone else. They had the largest share of the passing in their matches of any team at three of these four tournaments, and the third largest at Euro 2024, when their possession dropped.

## Busquets was never the hub

This was the finding that surprised me most. Sergio Busquets is often described as the brain of Spain's team, the player everything went through. But among the ten outfield players in each of his three tournaments, **he ranked 7th, 5th and 6th for share of passes**. He also made the fewest forward passes of the midfield three in 2018 and at Euro 2020.

That doesn't mean he wasn't important. What did stand out was his security. **He had the best pass completion under pressure in his team at all three tournaments**: 93% in 2018, 86% at Euro 2020 and 88% in 2022. When an opponent closed him down, he almost never gave the ball away. The margins over his teammates are small, though, and the samples are small too, so I'd treat this as a hint rather than proof.

His value, in other words, wasn't in how many passes he made. It was in how rarely the ball was lost when it reached him.

## 2022 ran through one man

At the 2022 World Cup, Spain's passing was more concentrated in one player than at any other tournament. Rodri, playing at centre-back, had **17.3% of all the passing**, the highest share of any player at any of the four tournaments. He made **36 forward passes per 90 minutes**; the next best in the squad that year was Pedri with 22. And he was involved in possessions that produced **89% of Spain's expected goals**.

That might sound like a strength. But it also made Spain predictable. If one player is starting almost every move, the opponent knows exactly where to press.

## The width moved to the wingers

![Spain's shape at each tournament: how high and wide the team played.](spain-passing/part3.png)

The second big change was in the team's shape, and especially who provided the width.

In 2018, the wide forwards, Isco and David Silva, were really playmakers. They drifted inside to get on the ball, and the full-backs pushed high up to give the team its width. From Euro 2020, the wide forwards stayed wide instead. Euro 2024 added height.

| | 2018 | Euro 2020 | 2022 | Euro 2024 |
|---|---|---|---|---|
| Wide forwards: yards from the centre line | 15 | 21 | 24 | 25 |
| Wide forwards: yards from their own goal | 77 | 80 | 82 | 85 |
| Full-backs: yards from their own goal | 72 | 65 | 64 | 69 |

**Lamine Yamal and Nico Williams were the highest wide pair of all four tournaments**, 85 yards from their own goal on average, against 77 in 2018. They stayed close to the touchline and close to the opponent's back line, stretching the defence in both directions. That opened up space in the middle for everyone else.

## 2022 was the slow one

![How quickly Spain reached their shots, and who fed the box.](spain-passing/part4.png)

The last question was about the route to goal: how quickly did Spain get from winning the ball to taking a shot?

| | 2018 | Euro 2020 | 2022 | Euro 2024 |
|---|---|---|---|---|
| Moves ending in a shot, per 90 | 13.3 | 11.6 | 9.1 | 14.9 |
| Passes before the shot (typical) | 5.5 | 6 | 14 | 6 |
| Seconds to the shot (typical) | 15 | 17 | 45 | 22 |
| Expected goals per 90 (no penalties) | 1.73 | 1.63 | 0.85 | 1.34 |

**The 2022 World Cup stands out.** Spain needed a typical 14 passes and 45 seconds to reach a shot, more than twice as long as at any other tournament. They also created the fewest shots and the lowest-quality chances. That held in three of their four matches, so it wasn't one strange game. It was the most extreme version of Spain's possession football, and it produced the least.

At Euro 2024, it took 6 passes and 22 seconds, much closer to 2018 and Euro 2020. And Spain created more shots than at any of the four tournaments.

The other change was who fed the box. At earlier tournaments, the passes into the penalty area mostly came from players in the middle: Isco in 2018, Jordi Alba and Pedri at Euro 2020, Pedri and Dani Olmo in 2022. At Euro 2024, **Nico Williams (14) and Lamine Yamal (12) made the most completed passes into the box**. The wingers weren't just stretching the play; they were creating the chances.

## What it means

Spain's possession game always started at the back. Their centre-backs were the most-used passers at every tournament, which freed the midfielders to receive the ball further forward, in more dangerous positions.

What changed over the four tournaments was everything built on top of that. In 2022, the team became too concentrated on one player and too slow to reach goal. By 2024, it had added two wingers who stayed wide and high, a much quicker route to goal, and a new source of chances from the flanks.

The foundation stayed the same. The house built on it was very different.

## Limits

- **Average positions are on the ball.** A dot shows where a player passed and received, not where he stood without the ball or how much he moved around.
- **Players who switched wings** are mirrored to their main side, which fixes the averages but hides that they switched.
- **Small samples.** Four to seven matches per tournament, and passing links into the box counted in single figures.
- **No opponent adjustment.** Each tournament had different opponents, and part of any change may come from who Spain played.
