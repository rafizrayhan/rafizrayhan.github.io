---
title: Bad shooting, or great goalkeeping?
short: When a team scores fewer goals than its chances deserve, it's either poor shooting or good goalkeeping by the opposition. Splitting the two shows Nottingham Forest's problem is their shooting, while Bournemouth have mostly been unlucky.
card: Splitting each team's missing goals into poor shot placement and great goalkeeping.
section: models
image: finishing/teams.png
data: FotMob shot maps with Opta xG and xGOT: the first 100 matches of 2026/27, 2,733 shots, 854 on target
tools: Python
links: Code on GitHub|https://github.com/rafizrayhan/epl-finishing-2026-27
---

[My expected points project](../xpts-2026-27/index.html) showed which teams have fewer points than their chances deserve ten games into the 2026/27 Premier League season. Nottingham Forest, Sunderland and Bournemouth were creating enough to be well up the table, and weren't getting the results.

This project asks the obvious next question: why? **When a team scores fewer goals than its chances are worth, is it bad shooting, great goalkeeping by the other side, or both?**

It matters, because the answer tells you whether things are likely to change. If a team keeps getting into good positions and then smashing the ball at the goalkeeper, that's a problem the coaching staff need to fix. If a team keeps hitting the corners and opposing keepers keep pulling off brilliant saves, that's much more likely to be bad luck that will turn.

## Three numbers behind every goal

To separate the two, you need three numbers for every shot.

| Number | What it measures |
|---|---|
| **Expected goals (xG)** | **The chance.** How often an average player scores from that spot and in that situation, before the shot is struck. |
| **Expected goals on target (xGOT)** | **The shot.** Re-rates the attempt after it's struck, based on where it ends up in the goal. A shot into the top corner is worth more than one straight at the keeper. Shots that miss the target or are blocked are worth zero. |
| **Goal** | **The outcome.** Did it go in? |

Here's an example. A striker gets a chance from 12 yards, central, with only the goalkeeper to beat. That's worth perhaps 0.35 xG. If he places it low into the corner, the xGOT might rise to 0.7: a very hard shot to save. If he hits it straight at the keeper, the xGOT might drop to 0.1. And if he misses the target altogether, it's zero.

With those three numbers, a team's finishing splits neatly in two:

- **Shooting** = xGOT minus xG. Did their shots end up better or worse placed than their chances deserved?
- **Against keepers** = goals minus xGOT. Did those shots go in as often as their placement deserved, or did goalkeepers make big saves?

Add the two together and you get the team's overall finishing: goals minus xG.

## The data

I used every shot from the first ten matchdays of the season: **2,733 shots in 100 matches**, of which 854 were on target and 260 went in. The xG and xGOT values come from Opta, through the football app FotMob, along with the goalkeeper who faced each shot.

## The teams

![Each team's goals against xG after 10 games, split into shooting and the goalkeepers they faced.](finishing/teams.png)

| Team | Goals | xG | Overall finishing | Shooting | Against keepers |
|---|---|---|---|---|---|
| Chelsea | 19 | 14.1 | +4.9 | +0.4 | +4.5 |
| Brighton | 23 | 19.8 | +3.2 | +1.2 | +2.0 |
| Bournemouth | 14 | 18.2 | −4.2 | +1.7 | −5.9 |
| Manchester United | 13 | 18.0 | −5.0 | −3.7 | −1.2 |
| Nottingham Forest | 9 | 15.4 | −6.4 | −6.3 | −0.1 |
| Fulham | 8 | 14.6 | −6.6 | −4.3 | −2.3 |
| Sunderland | 8 | 15.6 | −7.6 | −5.1 | −2.5 |

One thing to keep in mind: **shots have been poorly placed across the whole league this season**, about 1.3 goals per team below what the chances deserved. So a team's shooting number is best compared with −1.3, not with zero.

### Forest's problem is their shooting

**Of Forest's 6.4 goals below their xG, 6.3 is shot placement.** Goalkeepers have done nothing unusual against them. Forest are getting into good positions and then not hitting the target well enough. And it's not one player: the weakness is spread across the squad, including Morgan Gibbs-White, Murillo, James McAtee and Liam Delap. That's a coaching problem, and it's less likely to fix itself.

### Bournemouth have been unlucky

Bournemouth are the opposite. **Their shots are well placed**, better than the league average. But **goalkeepers have saved about 6 more goals than expected against them**. On top of that, their own goalkeeper has conceded about 2.8 more than expected at the other end.

That's the strongest case in the league for results to turn. Bournemouth are doing the right things in attack, and the ball just isn't going in.

### Sunderland and Fulham have both problems

Sunderland and Fulham have the worst of both worlds: poorly placed shots, and good goalkeeping against them. At Fulham, the placement problem is mostly one player: **Gonzalo García has scored once from chances worth 4.1 goals, with only 4 of his 24 shots on target.**

### Chelsea are riding their luck

**Chelsea have scored 4.9 more goals than their chances were worth**, more than any other team. But almost none of that comes from better shooting. Their shots are placed about as well as you'd expect; they're just going in more often than their placement deserves. That's the part of finishing least likely to last. It fits with [the expected points table](../xpts-2026-27/index.html), where Chelsea were 5th in the real table but 13th on chances.

## The goalkeepers

The same numbers can rate goalkeepers. For a keeper, the xGOT of the shots he faced is the number of goals an average keeper would have conceded. Compare that with how many he actually let in, and you get **goals prevented**.

![Goalkeepers ranked by goals prevented: the shots they faced, minus the goals they let in.](finishing/keepers.png)

- **Bart Verbruggen at Brighton, James Trafford at Leeds and Lukáš Horníček at Newcastle have each prevented about 4.4 goals.** Verbruggen's saves explain a large part of Brighton's strong start, 2nd in the table but 4th on chances.
- **Carl Rushworth at Coventry has let in about 5.2 more than expected**, the biggest gap in the other direction.

These numbers come with a warning. After ten games, luck alone moves a regular starter's goals prevented by about 2 either way, and by more for keepers who face a lot of shots. Measured against their own range, only Verbruggen and Rushworth stand clearly outside it, and with 22 goalkeepers tested, one or two that far out is roughly what chance alone would produce. xGOT also can't see deflections, shots through crowded penalty areas or where the keeper was standing, so a low number isn't proof of poor goalkeeping.

## The players

![Players with 15 or more shots: non-penalty goals against expected goals. Above the line means scoring more than their chances were worth.](finishing/players.png)

The chart shows every player with at least 15 shots, comparing non-penalty goals with xG. Players above the line are scoring more than their chances were worth.

- **Erling Haaland leads the league for chances**, and is scoring slightly above them. That's what elite strikers tend to do: get into the best positions most often, then finish at or a bit above the average rate.
- **Rayan Cherki** is scoring furthest above his chances, about 3 goals more than expected.
- At the other end, **Morgan Gibbs-White has scored from none of his chances**, which were worth about 1.8 goals.

As with goalkeepers, most individual numbers after ten games are within the range luck can explain.

## What it means

Not all missed chances are the same.

A team whose shots are well placed but keep getting saved, like Bournemouth, is likely to see its luck turn. The manager's message should be: keep doing what you're doing.

A team that keeps shooting poorly, like Forest, has a real problem to fix, and it's one that will keep costing points until someone fixes it.

And a team whose shots are going in more often than their placement deserves, like Chelsea, should enjoy it while it lasts.

## Limits

- **Only 10 games.** Shooting and goalkeeping numbers swing a lot over small samples. The team-level splits are on firmer ground than individual players or keepers.
- **League-wide shift.** Shots have been poorly placed across the whole league this season, so each team is best compared with the league average, not with zero.
- **Goalkeeping and luck mix together.** A team's "against keepers" number can't separate brilliant saves from bad luck.
- **One model.** xG and xGOT both come from Opta through FotMob.
