---
title: Do betting odds get it right?
short: I checked how well bookmakers' odds predicted every Premier League match of 2025/26. They're good at telling you who will win. On draws, they're no better than guessing the same 25.5% chance for every game.
card: Bookmakers are good at picking winners. On draws, they're no better than a flat guess.
section: models
image: odds/brier.png
data: Bet365 pre-match odds and results for all 380 Premier League matches of 2025/26
tools: Python, regression, Brier scores
links: Code on GitHub|https://github.com/rafizrayhan/EPL-2526-Betting-Odds-Brier-Scores
---

Bookmakers set odds for a living, and their money depends on getting them right. If their odds are too generous, sharp gamblers take advantage. If they're too stingy, customers go elsewhere. Behind every line on a betting site sits a mix of statistical models, team news, expert traders and millions of pounds of other people's bets, all pushing the price towards the truth.

That makes betting odds a natural benchmark for any football prediction. If you want to know whether a model is any good, the first question is usually: does it beat the bookmakers? (For [my own Premier League predictor](../epl-predictor/index.html), the honest answer was no, though it came close.)

But that raises an earlier question. **How good are the bookmakers' odds, really?** Which outcomes do they predict well, and which do they struggle with? I tested Bet365's odds for all 380 matches of the 2025/26 Premier League season.

## Turning odds into chances

Betting odds are really just probabilities written in a different way. Decimal odds of 2.0 mean the bookmaker thinks something has about a 50% chance of happening: you double your money if it does. Odds of 4.0 mean about 25%. Odds of 1.25 mean about 80%.

There's a catch. Bookmakers build in a profit margin, so if you turn the odds for a home win, a draw and an away win into chances and add them up, you get more than 100%. In 2025/26, Bet365's odds added up to about **105.5% on average**. That extra 5.5% is, roughly, the bookmaker's cut.

To get fair chances, I removed that margin from every match, scaling the three chances so they add up to exactly 100%.

## Two ways to judge the odds

I judged the odds in two ways: over a whole season, team by team, and one match at a time.

## Team by team

For each team, I averaged its chance of winning, drawing and losing across all 38 matches, then compared those averages with what actually happened. If the market is good, a team given a 60% chance of winning on average should win about 60% of its games.

![Each team's average chance from the odds against what actually happened, for wins, draws and losses.](odds/outcomes.png)

The results split sharply into two:

| Outcome | How much of the difference between teams the odds explain |
|---|---|
| Wins | 75% |
| Losses | 60% |
| Draws | 7% |

**For wins and losses, the market was very good.** Teams the market rated highly did win more, and teams it rated poorly lost more, very close to the rates the odds implied. There was no sign of the market being consistently too optimistic or too pessimistic.

**For draws, the dots are scattered almost at random.** Almost every team drew roughly a quarter of its games, regardless of what the odds said. The market's draw chances told you almost nothing about which teams would actually draw more.

## The surprises

Even a good market gets some teams wrong over a season.

**Teams that won more than the market expected:**

| Team | Win chance from the odds | Actual win rate |
|---|---|---|
| Sunderland | 25% | 37% |
| Aston Villa | 40% | 50% |
| Manchester United | 46% | 53% |
| Fulham | 33% | 40% |
| Arsenal | 62% | 68% |

**Teams that won less than the market expected:**

| Team | Win chance from the odds | Actual win rate |
|---|---|---|
| Wolves | 22% | 8% |
| Chelsea | 49% | 37% |
| Tottenham | 36% | 26% |
| Liverpool | 54% | 45% |
| Burnley | 18% | 11% |

And the strangest season of all belonged to **Bournemouth, who drew 47% of their games**, almost double the 25% the market expected.

With only 38 matches per team, some of this is normal luck. Sunderland's surprise, for example, may partly reflect a run of tight games that happened to go their way. But the size of the gaps for teams like Wolves and Chelsea suggests the market was slow to catch up with how good, or bad, some teams really were.

## Match by match

The team-level test is useful, but it only uses 20 data points. To judge every individual match, I used a **Brier score**. For each match and each outcome, it measures the gap between the chance the odds gave and what actually happened (1 if it happened, 0 if it didn't), squares it, and averages across all matches. Lower is better, and 0 would be perfect.

On its own, a Brier score is hard to interpret. So I compared the odds with the simplest possible guess: give every match the season's average chance of each result, ignoring who was playing. If the odds can't beat that, they aren't adding anything.

![How the odds scored against the simple guess for home wins, draws and away wins.](odds/brier.png)

| Result | Improvement on the simple guess |
|---|---|
| Home win | 11.4% better |
| Away win | 7.2% better |
| Draw | 0.6% worse |

**Wins and losses are well predicted.** The market clearly knows which teams are more likely to win a given match.

**Draws are essentially unpredictable.** On draws, the bookmaker would have done just as well, in fact slightly better, by ignoring every detail of every match and saying "25.5% chance of a draw" each time.

Overall, the odds were **6.4% better than the simple guess**. That's useful, but it's a modest improvement for an industry built on prediction.

## Why are draws so hard?

There are a few reasons draws are so hard to predict.

First, they're the middle outcome. A home win becomes more likely as the home team gets stronger; an away win as the away team does. But a draw is most likely when the teams are evenly matched, and even then, it rarely gets much above 30%.

Second, draws depend heavily on small moments. Most draws are 0-0 or 1-1, and a single goal, from a deflection, a penalty or a late corner, turns a draw into a win.

Third, football's low scoring means randomness has a big say. Two evenly matched teams can play the same match ten times and get a different result each time.

## What it means

Football is hard to predict even for people paid to do it. The betting market is very good at telling strong teams from weak ones, and at pricing who is more likely to win a given match.

But draws are the hardest part: they're common, but almost impossible to see coming. **Any model, tipster or pundit that claims to predict draws well should be treated with suspicion.**

## Limits

- **One bookmaker, one season.** Other bookmakers and other seasons may differ a little.
- **Opening odds.** The data uses Bet365's odds when first published. Odds just before kick-off include more information, such as team news, so they're usually a little more accurate.
- **The team-level test uses 20 teams**, so its numbers are less certain than the match-level ones.
- **Looking back, not forward.** This shows how well the market did, not how to beat it.
