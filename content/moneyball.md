---
title: Which strikers is the transfer market mispricing?
short: A Moneyball-style model that predicts a striker's market value from last season's numbers. Its biggest call was Gonçalo Ramos at PSG, valued at €35m but predicted at €127m. AC Milan later signed him for a reported €74m.
card: A model of what strikers' numbers say they're worth. Its biggest call was Gonçalo Ramos.
section: recruitment
image: moneyball/chart.png
data: FBref 2024/25 Big 5 player statistics and Transfermarkt 2025/26 values (via Kaggle): 167 forwards aged 21+ with 900+ minutes
tools: Python, regression
links: Code on GitHub|https://github.com/rafizrayhan/Football-Moneyball-Valuation-Model
---

In 2002, the Oakland Athletics, one of the poorest teams in Major League Baseball, won 103 games and reached the play-offs with a payroll a third the size of the New York Yankees'. Their general manager, Billy Beane, had worked out that baseball's market was pricing players on the wrong things: how they looked, how they swung, what scouts thought of them. The statistics that actually won games, like how often a batter got on base, were cheap. The book about it, and later the film, was called *Moneyball*.

Football has tried to copy that idea ever since. Clubs like Brentford and Brighton have built their success on finding players the market underrates, then selling them for far more. But football is a harder sport to measure than baseball, and transfer fees are driven by many things that have nothing to do with performance.

So I wanted to test the idea directly. **Does football's striker market make the same kind of mistakes? Which forwards are priced far above, or far below, what their numbers justify?**

## How the model works

I took every forward in Europe's Big 5 leagues aged 21 or over with 900+ minutes in 2024/25: **167 players**. I left out younger players on purpose, because a 19-year-old's price is mostly about potential, which no stats model can measure.

Then I built a model that predicts each player's market value from his numbers. It uses:

- **Age**, because values rise towards a player's mid-twenties and then fall.
- **Club strength**, measured by points per match and whether he plays for one of Europe's top 20 clubs.
- **Scoring**: goals, expected goals (the quality of his chances) and finishing (goals compared with expected goals).
- **Creating**: assists, expected assists and the number of actions that lead to shots.
- **Carrying the ball forward**, shooting accuracy, the quality of his average shot, and how often he wins headers.

I added each measure only if it actually improved the model. One I tested and rejected was touches in the penalty area: it made the predictions slightly worse.

There's one important detail. The model uses **2024/25 numbers to predict 2025/26 values**, not the same season. That's how the real market works: clubs see what a player did last season and price him for the next one.

## How good is it?

The model explains about **69% of the differences in market value** between players. That's a strong result for something built only from on-pitch numbers, and it shows that the market does mostly price strikers on performance.

The other 31% is the interesting part. That's everything numbers can't see: fame, shirt sales, potential, the league a player plays in, and how badly a particular club needs a striker that summer.

![Actual market value against the value predicted from last season's numbers. Players above the line cost more than their numbers suggest; players below cost less.](moneyball/chart.png)

The chart above shows every player. Those on the diagonal line are priced about where their numbers say they should be. Those above the line cost more than their numbers suggest. Those below cost less.

## Who looks overpriced?

| Player | Club | Market value | Predicted from his numbers |
|---|---|---|---|
| Antoine Semenyo | Bournemouth | €65m | €14m |
| Mohammed Kudus | West Ham | €55m | €13m |
| Jarrod Bowen | West Ham | €35m | €9m |
| Jean-Philippe Mateta | Crystal Palace | €40m | €11m |
| Lautaro Martínez | Inter | €85m | €25m |
| Erling Haaland | Manchester City | €200m | €58m |

This list needs careful reading, because each name is "overpriced" for a different reason.

**Haaland** is the clearest case of something the model simply can't see. His value includes his fame, his commercial pull and the fact that there's only one of him. No stats model can price that.

**Lautaro Martínez** is a case of reputation running ahead of current form. His market value still reflected his best seasons, while his 2024/25 numbers were below that level. The model prices what he did last season; the market prices his whole career.

**Semenyo, Kudus, Bowen and Mateta** all play in the Premier League, and that's probably the real story. The Premier League's TV money is so much bigger than other leagues' that every player in it costs more. These players might not be overpriced at all. They might be correctly priced for a market where everyone has more money.

## Who looks underpriced?

| Player | Club | Market value | Predicted from his numbers |
|---|---|---|---|
| Gonçalo Ramos | PSG | €35m | €127m |
| Abdallah Sima | Brest | €4m | €20m |
| Dani Raba | Leganés | €2.4m | €11m |
| Josué Casimir | Le Havre | €3.5m | €14m |
| Randy Nteka | Rayo Vallecano | €1.2m | €7m |

The biggest gap in the whole model was **Gonçalo Ramos at PSG: valued at €35m, but predicted at €127m**. His numbers per 90 minutes were excellent, but he wasn't a regular starter at PSG. Players who rotate at elite clubs get fewer minutes and less attention, which pushes their market value down even when they perform well when they play.

The rest of the list is mostly players at smaller clubs, which comes with its own warning: they faced weaker defences on average, and the model doesn't adjust for the quality of the opposition.

## The Ramos test

The real test of a model like this is whether the market moves the way it suggests. In summer 2026, **AC Milan signed Ramos for a reported €74m**, more than double his market value a year earlier.

The model wasn't right about the number: €74m is a long way from €127m. But it pointed the right way. It said the market had undervalued him, and the market then corrected. For a first-version model built on one season of free data, that's an encouraging sign.

## What it means

The Moneyball idea does carry over to football, but with an important twist. In baseball, the market was undervaluing a particular skill. In football, the biggest pricing gaps come from things that aren't skills at all: which league a player is in, how famous he is, and whether his club plays him every week.

That's useful for a club looking for value. It suggests the cheapest good strikers are likely to be **regular starters outside the Premier League, or rotation players at elite clubs**, whose numbers are better than their reputation. A model like this can't price a player on its own. What it can do is act as a first filter: here are the players worth a closer look.

## Limits

- **One season of numbers.** A single good or bad season can move a prediction a lot.
- **Superstar and league effects.** The model underrates famous players and Premier League players for reasons outside the stats.
- **No adjustment for opponents.** Scoring against weaker defences counts the same as scoring against strong ones.
- **A simple model.** It's a straightforward statistical model. A more advanced machine-learning version, with more seasons and every position, is planned.
- **Transfermarkt values are estimates**, not real fees.
