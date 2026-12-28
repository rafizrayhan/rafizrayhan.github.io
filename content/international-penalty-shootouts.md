---
title: Does shooting first win penalty shootouts?
short: A famous study said the team taking the first penalty wins 60% of shootouts. I tested it on 268 international shootouts, with team strength measured from 50,000 matches. Going first barely matters. Neither does being the better team.
card: 268 international shootouts test a famous claim: does the team that shoots first really win more often?
section: research
image: shootouts/who_wins.png
data: 268 international penalty shootouts from 1976 to 2026 with the kick order recorded, and 50,000 international results for team ratings
tools: Python, Elo ratings, logistic regression
links: Code on GitHub|https://github.com/rafizrayhan/international-penalty-shootouts
---

Before every penalty shootout, the referee calls the two captains together and tosses a coin. The captain who wins the toss chooses whether his team kicks first or second. It looks like a formality. For a while, though, there was a strong argument that it might be one of the most important decisions in the whole match.

## The famous 60%

In 2010, two economists, Jose Apesteguia and Ignacio Palacios-Huerta, published a study in one of the top economics journals. They looked at penalty shootouts as a natural experiment. A coin toss decides who goes first, so the order is random, and any difference in results has to come from the order itself.

Their finding was striking. The team that kicked first won about 60% of the time. The explanation was pressure. If you kick second, you are usually trying to keep up. Miss, and you may have lost. That extra weight, they argued, makes players miss more often.

It was the kind of result that spreads. Coaches heard about it, commentators repeated it, and captains who won the toss chose to go first.

But later researchers went back to the question with more shootouts, and the advantage faded. One team of researchers extended the original sample from 129 shootouts to 540 and found no significant first-mover advantage. A 2025 paper using an even larger sample was called, simply, "No evidence of first-mover advantage in a large sample of penalty shootouts."

So I wanted to see what international football says.

## The data

There is a free dataset of every men's international match since 1872, around 50,000 games, kept up to date by volunteers. It includes a list of 734 penalty shootouts between national teams.

For 268 of those shootouts, the dataset records which team kicked first. I checked a few famous ones to make sure it was right. In the 2022 World Cup final, France kicked first and Argentina won. In the Euro 2020 final, Italy kicked first and won. In the 2006 World Cup final, Italy kicked first and won again. The records match.

The other 466 shootouts don't say who went first, so they can't answer the question and are left out. That matters, because the 268 that remain are mostly from big tournaments: the Africa Cup of Nations, the World Cup, the Copa América, the Euros and the Asian Cup. The results apply best to that level of football.

## Accounting for the better team

A simple count could be misleading. If stronger teams happened to win the toss and go first more often, they would win more shootouts anyway, and it would look like an advantage for going first.

So I gave every national team a rating before every match, using the Elo system. Every team starts at 1,500 points. Win and you take points from your opponent. Beat a much stronger team and you take a lot. Big tournaments count more than friendlies, bigger wins count more than narrow ones, and the home team gets a small boost unless the game is at a neutral venue. Run that through 50,000 matches and you get a rating for each team on the day of each shootout, based only on what had happened before it.

Then I used a logistic regression, a standard model for yes-or-no outcomes. It asks whether the team kicking first won the shootout, once the gap in ratings and the venue are taken into account.

## The results

![Who wins international penalty shootouts? The team shooting first won 53%, the higher-rated team 54%, and the home team 61% of the 85 shootouts not at a neutral venue.](shootouts/who_wins.png)

The team that kicked first won **141 of the 268 shootouts, or 52.6%**.

That is barely more than a coin flip. Given the number of shootouts, the true rate could be anywhere from about 47% to 59%. A small advantage of a few percentage points can't be ruled out, but the famous 60% sits outside that range.

Adding team strength and venue to the model changes almost nothing. Between two equally rated teams at a neutral ground, the team kicking first has an estimated **51% to 52%** chance of winning. None of the versions of the model finds a significant effect.

## The better team barely has an edge either

The second finding surprised me more than the first.

On average, the two teams in these shootouts were about 110 Elo points apart. Over 90 minutes, that is a real difference: the stronger side would expect to take about two-thirds of the points. Once the game reaches penalties, that advantage nearly disappears.

![In a normal match, a gap in Elo rating makes a big difference to the expected result. In shootouts, the fitted line is almost flat.](shootouts/strength.png)

The higher-rated team won **145 of the 268 shootouts, 54.1%**. In the chart, the dashed line shows how much a rating gap usually matters in a match. The green line shows how much it matters in a shootout. It is much flatter. Being the better team helps a little, but not by much, and the effect is not statistically significant.

That fits how shootouts feel. They are short, random and decided by a handful of kicks. The skills that make a team strong over 90 minutes, such as passing, pressing and creating chances, play no part.

## Has anything changed over time?

Split by decade, the first-shooter win rate moves around: 59% up to the 1990s, 65% in the 2000s, then 43% in the 2010s and 50% in the 2020s.

![The first shooter's win rate by decade, with 95% ranges that all overlap the 50% line.](shootouts/by_decade.png)

It is tempting to read a story into that. Perhaps teams once felt the pressure of kicking second, and then learned to cope with it. But each decade has only 40 to 109 shootouts, the ranges are wide and they all overlap 50%. When the model tests for a trend over time, there isn't a significant one. The safest reading is that the early numbers were high partly by chance.

## One hint worth watching

Only one factor came close to mattering: playing at home.

In 85 of the shootouts, one team was playing on home soil. The home team won **52 of those 85, or 61%**. In the model, venue is the only factor that reaches statistical significance, and only just (p = 0.04).

I would treat this as a hint, not a finding. It rests on just 85 shootouts. I also tested several factors at once, which makes it more likely that one of them looks significant by chance. A home crowd behind the goal could plausibly help, but it needs more data before anyone should rely on it.

## What about the coin toss?

There is one more possibility that this data can't test. A study of club shootouts by Kassis, Schmidt, Schreyer and Sutter found that what may matter is not the order, but who gets to choose it. Teams whose captain won the toss, and so picked the order, were more likely to win. In that study, only about 56% of captains who won the toss chose to go first.

The international dataset doesn't record who won the toss, so I can't check that here. If someone collected it, it would be the natural next question.

## What it means

The answer for international football is clear enough. Going first doesn't win shootouts, and the famous 60% doesn't hold up here, which matches what later research has found. Even being the better team counts for surprisingly little. If anything gives an edge, it might be the home crowd, and even that needs more evidence.

So the old line that a shootout is a lottery is not quite fair. Players can practise, keepers can study their opponents, and teams can prepare. But in the numbers, once it gets to penalties, the result is about as close to a coin flip as football gets.
