---
title: Same Golden Boot, different routes?
short: The top scorers in Europe's big four leagues in 2015/16 got their goals in very different ways. Luis Suárez got the best chances, Harry Kane shot the most from distance, and three of the four had finishing seasons almost nobody else matched.
card: Kane, Suárez, Higuaín and Ibrahimović: four top scorers, four very different ways to score.
section: stories
image: top-scorers/shot_maps.png
data: StatsBomb open data: every league match of 2015/16 in the Premier League, La Liga, Serie A and Ligue 1
tools: Python
links: Code on GitHub|https://github.com/rafizrayhan/statsbomb-top-scorers-2015-16
---

In 2015/16, four strikers finished top of the scoring charts in Europe's four biggest leagues. Each had a season to remember.

| League | Top scorer | League goals | Penalties |
|---|---|---|---|
| Premier League | Harry Kane (Tottenham) | 25 | 5 |
| La Liga | Luis Suárez (Barcelona) | 40 | 3 |
| Serie A | Gonzalo Higuaín (Napoli) | 36 | 3 |
| Ligue 1 | Zlatan Ibrahimović (PSG) | 36 | 5 |

*Goals as recorded in the StatsBomb data. Ibrahimović's official total was higher, because the data is missing one PSG match.*

**Harry Kane** won his first Golden Boot at 22, in the season Tottenham pushed Leicester for the title. **Luis Suárez** ended Messi and Ronaldo's long grip on La Liga's top-scorer award with 40 goals. **Gonzalo Higuaín** broke Serie A's single-season scoring record, which had stood since 1950, and was sold to Juventus that summer for €90m. **Zlatan Ibrahimović** signed off his time in Paris with a goal almost every game.

Same prize, four leagues. **But did they score the same way?** To find out, I used StatsBomb's free shot-by-shot data for all four leagues and compared where each striker shot from, and how his goals compared with the quality of his chances.

## Leaving penalties out

For the comparison, I left penalties out. A penalty is a very high-quality chance that has nothing to do with a striker's movement or finishing in open play, and taking penalties depends on who your team's designated taker is. Including them would blur the picture.

The tool for measuring chance quality is **expected goals (xG)**. Every shot gets a value between 0 and 1 for how likely it was to be scored, based on where it was taken from, the angle, the type of shot and the situation. Add up a striker's xG and you get the number of goals an average finisher would have scored from his chances. Compare that with his actual goals and you get a measure of his finishing.

## Four very different shot maps

![Every non-penalty shot by the four top scorers. Bigger circles are better chances; filled circles are goals.](top-scorers/shot_maps.png)

The shot maps show four strikers who went about the job in completely different ways.

| Non-penalty | Kane | Suárez | Higuaín | Ibrahimović |
|---|---|---|---|---|
| Goals | 20 | 37 | 33 | 31 |
| Expected goals | 17.7 | 23.7 | 22.7 | 18.0 |
| Goals above xG | +2.3 | +13.3 | +10.3 | +13.0 |
| Shots | 153 | 134 | 179 | 142 |
| Conversion rate | 13% | 28% | 18% | 22% |
| Average chance (xG per shot) | 0.12 | 0.18 | 0.13 | 0.13 |
| Average shot distance | 17.3 m | 13.5 m | 15.5 m | 17.4 m |
| Shots inside the box | 65% | 88% | 72% | 65% |

**Suárez got the best chances.** 88% of his shots came from inside the box, his average shot was the closest to goal of the four, and his average chance was the best (0.18 xG). He took the fewest shots of the four, but he didn't waste many. Playing alongside Messi and Neymar helped: he spent the season on the end of chances created by two of the best creators in the world. But he also converted **28% of his shots**, more than double Kane's rate.

**Kane was a volume shooter.** He took the second-most shots, and about a third of them came from outside the box. His average chance was the weakest of the four. He shot from everywhere, often from distance, and scored at a normal rate. That's a legitimate way to score lots of goals, and it's typical of a striker who is his team's main source of attacking threat.

**Higuaín took the most shots of all: 179.** Napoli's attack ran through him, and he had the second-best chances of the four. His conversion rate was good, though not as extreme as Suárez's.

**Ibrahimović** was the most surprising. His average shot was taken from as far out as Kane's, and he took about the same share from outside the box. Yet he **scored 31 non-penalty goals from chances worth just 18.0, about 70% more than expected**. Ibrahimović's long-range technique was famous, and this season it showed.

## How unusual were these seasons?

![Goals against expected goals for every player with 40 or more shots in the four leagues.](top-scorers/baseline.png)

Beating xG by 13 goals sounds impressive. But how impressive? To find out, I compared the four with **every player in the four leagues who took at least 40 non-penalty shots: 284 players**.

Most players scored close to their xG. The middle half of those 284 players scored somewhere between about 1 goal below and 2 goals above what their chances deserved. That's what you'd expect: over a season, finishing mostly evens out.

Against that background, three of the four top scorers were extraordinary. **Only four players in all four leagues scored 10 or more goals above their chances:**

1. **Luis Suárez**, +13.3
2. **Zlatan Ibrahimović**, +13.0
3. **Gonzalo Higuaín**, +10.3
4. **Gareth Bale**, +10.0

**Kane ranked 64th**, at +2.3: above average, but well within the normal range.

## Two kinds of Golden Boot

So there were really two kinds of top-scoring season in 2015/16.

**Kane won the Golden Boot on volume.** He took lots of shots, many of them from distance, and finished them at a normal rate. That kind of season is built on getting the ball and shooting a lot, which a striker can repeat as long as he stays fit and his team keeps feeding him. Kane went on to win the Golden Boot again the following season, and many more scoring titles after that.

**Suárez, Ibrahimović and Higuaín had seasons where they turned chances into goals far more often than almost anyone.** Those are the seasons fans remember. They're also the hardest to repeat, because finishing far above xG rarely lasts. [My research on how long stats take to settle](../metric-reliability/index.html) found that finishing is the least reliable attacking stat of all.

## What it means

The Golden Boot is a great prize, but it hides very different stories. One striker scored lots because he shot a lot. Three scored lots because, for one season, almost everything went in. Looking at shots and chance quality, not just goals, tells you which is which, and which is more likely to happen again.

## Limits

- **Penalties are left out** of the comparisons, because they inflate both goals and xG.
- **One season.** A single great finishing season doesn't prove lasting finishing skill.
- **Missing matches.** The Ligue 1 data is missing three matches, including one PSG game, so Ibrahimović's totals are slightly lower than his official ones.
- **One xG model**, StatsBomb's. And xG can't see everything a striker does before he shoots, such as how he gets into position.
