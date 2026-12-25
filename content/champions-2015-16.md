---
title: How did the 2015/16 champions win their leagues?
short: Three of Europe's 2015/16 champions, Barcelona, PSG and Juventus, dominated the ball. The fourth, Leicester, had less of it than almost anyone, and scored faster than anyone instead.
card: Three possession giants and one outsider: the 2015/16 champions compared.
section: stories
image: champions/part1.png
data: StatsBomb open data: every league match of the 2015/16 season in the Premier League, La Liga, Serie A and Ligue 1
tools: Python
links: Read it on Medium|https://medium.com/@rafiz.hridoy/how-did-5-000-1-leicester-actually-win-the-league-becc84101ecd
links: Code on GitHub|https://github.com/rafizrayhan/statsbomb-champions-2015-16
---

The 2015/16 season produced four very different champions in Europe's top four leagues:

| League | Champion | What they were known for |
|---|---|---|
| Premier League | Leicester City | The 5,000-to-1 outsiders |
| La Liga | Barcelona | Messi, Suárez and Neymar up front |
| Serie A | Juventus | The fifth of nine titles in a row |
| Ligue 1 | Paris Saint-Germain | Zlatan Ibrahimović's last season in Paris |

Three of them were among the richest clubs in Europe, expected to win. One was a club that had nearly been relegated the year before.

That raises an interesting question. Is there one way to win a league, a formula that champions share? Or can very different teams get to the same place by very different routes? **Did these four champions win the same way?**

StatsBomb, a football data company, has released free event data for every match of those four leagues in 2015/16, more than 1,500 games. That made it possible to compare each champion not just with the others, but with the rest of its own league.

## A word on the comparisons

Comparing teams across leagues is tricky, because each league has its own style. Serie A has historically been more tactical, the Premier League more physical, Ligue 1 more dominated by one club. So instead of comparing raw numbers across leagues, I ranked each champion against the other 19 teams in its own league. That shows how each champion stood out from its own competition.

## Three possession giants and one outsider

![How each champion ranked in its own league on style, from possession to pressing.](champions/part1.png)

The first question was how each champion played with the ball.

**Barcelona and PSG were the most extreme possession teams in their leagues.** They ranked 1st for possession, 1st for passes per possession and 1st for pass completion, and last for long balls. They kept the ball, passed it short and almost never kicked it long.

**Juventus** were in the same mould, but less extreme: 3rd or 4th on the same measures. They had plenty of the ball, but they were happy to let opponents have it at times.

**Leicester were the opposite.** They ranked **18th of 20 for possession, passes per possession and pass completion**, and **4th for long balls**. By the usual measures of a dominant team, they looked like a side fighting relegation.

But there was one measure where Leicester stood out: they were **2nd in the Premier League for the quality of their shots**. Whatever they were doing with the ball, when they shot, it was from good positions.

## Where they won the ball back

![Where each champion won the ball back, by third of the pitch.](champions/part2.png)

You might expect champions to win the ball higher up the pitch than everyone else. Modern football talks a lot about pressing high and winning the ball near the opponent's goal.

In fact, the four champions were very similar. On average, they won the ball back **between 46 and 49 metres from their own goal**: Leicester the deepest at 46, Barcelona the highest at 49. A three-metre range is small.

Leicester won the ball back most often, **72 times a game**. But that's partly an illusion. Leicester won the ball back so often because their opponents had it so much more. If you measure ball wins for every 100 passes the opponent made, the order flips completely:

| Team | Ball wins per 100 opponent passes |
|---|---|
| Barcelona | 18 |
| PSG | 16 |
| Juventus | 14 |
| Leicester | 13 |

Barcelona, despite rarely being without the ball, were the most aggressive at winning it back once they lost it.

## How they scored

![How each champion's goals came: open play, counter-attacks, set pieces and penalties.](champions/part3.png)

Next, I looked at where each champion's goals came from.

- **PSG and Barcelona** scored most of their goals from open play: **72% and 66%**. With so much of the ball, they created most of their chances through passing moves.
- **Juventus** relied most on set pieces: **28% of their goals came within 10 seconds of a corner, free kick or throw-in**. That fits their reputation: a well-drilled side, dangerous from dead balls.
- **Leicester** scored the highest share from penalties: **15%, 10 goals**. Fast, direct attacks that reach the box before the defence is set are a natural way to win penalties, but 10 goals is a small number, so I wouldn't read too much into it.

There was one surprise. StatsBomb's data includes a tag for counter-attacks, and by that tag, only 9% of Leicester's goals came from counters, the same share as Barcelona's. That didn't fit anything else about Leicester. So I measured speed directly instead.

## Leicester scored fast

This is the key difference. I measured how long after winning the ball each team scored its open-play goals.

![How quickly each champion scored after winning the ball.](champions/part4.png)

**53% of Leicester's open-play goals came within 15 seconds of winning the ball**, against 34% for the rest of the Premier League. They were **1st in their league** for quick shots.

Barcelona, Juventus and PSG were each the opposite: **the slowest team in their league** for quick shots.

The pattern holds on all open-play shots, not just goals, which gives a much bigger sample: 50% of Leicester's shots came within 15 seconds of winning the ball, against 33% for the rest of the league. The counter-attack tag had simply been too narrow to catch what Leicester were doing.

It's worth being fair to the other three, though. Dominant teams face deep, compact defences, so they have fewer chances to score quickly. Barcelona, Juventus and PSG being the slowest is partly a consequence of their dominance, not a weakness.

## What it means

There's more than one way to win a league.

Three of these champions controlled games through the ball. They kept it, passed it patiently and wore opponents down. They won their leagues by being better than everyone else at the same game.

Leicester played a different game entirely. They let opponents have the ball, won it back deep, and struck quickly before defences could recover. Their shots came from good positions because they arrived before the opponent was ready.

For anyone thinking about how to build a team, that's an encouraging lesson. You don't have to copy the richest clubs to beat them. A follow-up project, [how Leicester moved the ball](../leicester-xt/index.html), looks at exactly how they did it.

## Limits

- **Possession here is share of passes**, because the event data doesn't record time on the ball directly.
- **Different leagues.** Each champion is ranked within its own league, not against the others directly.
- **One season.** This describes what the champions did, not why they won.
- **PSG** have 37 of their 38 league matches in the data.
