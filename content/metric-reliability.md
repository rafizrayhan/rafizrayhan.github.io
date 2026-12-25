---
title: How many minutes before a player's stats can be trusted?
short: Shots and key passes settle down within about a season's worth of minutes, often less. Goals and assists take several seasons. Finishing, scoring more or fewer goals than your chances were worth, never settles at all in ten years of Premier League data.
card: Shots settle in under a season. Goals take several. Finishing never settles at all.
section: research
image: metric-reliability/fig2_minutes_to_07.png
thumb: thumbs/metric-reliability.jpg
data: Understat player-match data for the Premier League, 2014/15 to 2023/24: 3,800 matches, 1,505 outfield players
tools: Python, statistics
links: Code on GitHub|https://github.com/rafizrayhan/attacking-metric-reliability
---

Every transfer window, someone gets excited about a player who has scored 8 goals in 1,000 minutes. That's 0.72 goals per 90 minutes, a rate that would put him among the best strikers in Europe. Fans demand the club sign him. Pundits call him the next big thing. Agents quietly raise the price.

But is it real? Or is it a hot streak that will fade as soon as he moves?

Football is a low-scoring sport. A striker might take two or three shots a game, and whether any one of them goes in depends on a deflection, a goalkeeper's fingertips or the width of a post. Over a handful of matches, luck can make an average finisher look brilliant and a brilliant one look average. The question is how much football you need to watch, or how many minutes of data you need to collect, before the luck washes out and the real player shows through.

This research paper asks exactly that: **how many minutes does a player need to play before an attacking stat tells you something real about him, rather than noise?**

## The stats I tested

I looked at ten attacking stats that clubs, scouts and fans use all the time, all measured per 90 minutes:

- **Shots** (not counting penalties)
- **Expected goals (xG):** the quality of the chances a player gets. Each shot is worth between 0 and 1, depending on how often shots like it are scored.
- **xG per shot:** how good his average chance is.
- **Goals** (not counting penalties)
- **Finishing:** goals minus expected goals. Positive means he scores more than his chances suggest.
- **Key passes:** passes that lead directly to a shot.
- **Expected assists (xA):** the quality of the chances his passes create.
- **Assists**
- **xGChain and xGBuildup:** credit for being involved anywhere in a move that ends in a shot.

And I tested them separately for five position groups: strikers, attacking midfielders and wingers, central midfielders, full-backs and centre-backs. A centre-back's shots mean something very different from a striker's.

## How you test whether a stat is "real"

The test is simple to explain. Take all the matches a player played and split them into two random halves. If a stat measures a real, lasting skill, a player who does well in one half should also do well in the other. If it's mostly luck, the two halves won't agree.

Repeat that for hundreds of players and you can measure how strongly the halves agree. Repeat it at different amounts of playing time, and you can see how that agreement grows as the sample gets bigger.

I did this for **1,505 Premier League players over ten seasons, 2014/15 to 2023/24**: 3,800 matches and more than 6.8 million minutes of football. Each split was repeated 500 times so that no single lucky draw could skew the result.

![How strongly the two halves agree as playing time grows, for each stat and position.](metric-reliability/fig1_reliability_curves.png)

Then I worked out how many minutes each stat needs before the two halves agree strongly, using a standard threshold researchers treat as "reliable enough to trust". That's the number in the table below.

## Shots settle fast. Goals don't.

![Minutes needed before each stat can be trusted, by position. The dashed line is one full season, 3,420 minutes.](metric-reliability/fig2_minutes_to_07.png)

Here are the headline numbers. For context, a player who starts every league match and plays every minute gets **3,420 minutes in a Premier League season**.

| Minutes needed | Shots | xG | Goals | Assists |
|---|---|---|---|---|
| Strikers | about 1,400 | about 1,950 | about 4,850 | about 11,300 |
| Attacking mids and wingers | about 1,000 | about 1,150 | about 3,400 | about 6,200 |
| Central midfielders | about 750 | about 1,250 | about 4,000 | about 3,150 |
| Full-backs | about 1,000 | about 2,500 | about 13,000 | about 5,900 |
| Centre-backs | about 2,650 | about 8,600 | not reached | about 13,500 |

**Volume stats settle quickly.** For the positions where they matter, shots, key passes and expected goals become trustworthy in about 700 to 2,000 minutes, somewhere between a third of a season and just over half. A central midfielder's key passes settle in about 700 minutes. A winger's shots settle in about 1,000.

**Goals and assists take much longer.** Goals need about 3,400 minutes for attacking midfielders and wingers, about a full season, and about 4,900 for strikers, almost a season and a half. Assists are slower still: about 3,100 minutes for central midfielders, and much more for everyone else.

The difference makes sense once you think about it. A winger might take three shots a game, so you quickly build up a big sample of shots. But he might score once every three or four games, so it takes a long time to build up a big sample of goals.

## Finishing never settles

"Scoring more goals than your xG" is the stat people love to quote. It's how a striker gets labelled "clinical" or "a natural finisher".

In ten years of Premier League data, **it never became reliable for any position**. For most positions it would need more than 20,000 minutes, roughly six full seasons, and the data never got there. Over one or two seasons, a player's finishing tells you almost nothing about what his finishing will be next season.

That doesn't mean finishing skill doesn't exist. Some players, like Messi, genuinely do beat their xG year after year. It means that for almost everyone, a season or two of beating xG is mostly luck, and it shouldn't be trusted when deciding who to buy.

## Some stats are really about the team

Two stats, xGChain and xGBuildup, credit a player for being involved in moves that lead to shots. At first glance they looked like the most reliable stats of all, settling in about 1,000 minutes for most positions.

But there's a catch. Players in good teams are involved in more good moves, simply because their team has the ball more and creates more chances. So I ran the test again, this time controlling for which team each player was in.

**Most of that reliability disappeared.** For forwards, xGChain stopped being reliable at all. For attacking midfielders and wingers, the minutes needed went from about 1,000 to more than 16,000. These stats mostly describe the team, not the player. A forward who moves from Manchester City to a relegation side will see his xGChain collapse, even if he plays exactly the same way.

The same effect is smaller but still real for other stats. Even a striker's expected goals depend partly on his team: after controlling for team, the minutes needed rose from about 1,950 to about 3,200.

## Using this to predict next season better

Knowing how noisy a stat is lets you do something useful with it. If a player's numbers come from a small sample, you can pull them towards the average for his position, more strongly the fewer minutes he has. A player with 8 goals in 1,000 minutes gets pulled a long way back towards the average. A player with the same rate over 6,000 minutes barely moves. Statisticians call this **shrinkage**.

I tested whether this actually improves predictions, using nine pairs of seasons: this season's numbers to predict next season's.

![How much smaller the prediction errors get after pulling small samples towards the position average.](metric-reliability/fig3_shrinkage.png)

It reduced the errors for every stat. Overall, next-season prediction errors fell by about 10% for shots and expected goals, and 15% for goals. The biggest gains came where you'd expect: **for players with under 450 minutes, errors for shots, expected goals and goals fell by 36% to 46%**. That's exactly the group transfer windows get most excited about.

## What it means

For scouts, analysts and fans, the lessons are practical:

1. **Judge a player on his shots and chances first.** Those settle quickly, so they tell you about the player sooner.
2. **Treat goal and assist totals from less than a season with caution.** They need a lot of minutes before they mean much.
3. **Be very sceptical of "great finishers" sold on one hot season.** Beating xG over a season or two is mostly noise.
4. **Check whether a stat belongs to the player or the team.** Stats like xGChain can make an ordinary player in a great team look special.
5. **Adjust small samples before comparing players.** A simple pull towards the position average makes predictions noticeably better.

So, back to the striker with 8 goals in 1,000 minutes. Before you get excited, look at his shots and his xG. If those are high too, you may have found something. If the goals are running far ahead of the chances, you've probably found a hot streak.

## Limits

- **One league.** The results come from the Premier League only. Other leagues may settle at different speeds.
- **One data provider.** The study uses Understat's data, including its xG model and its definitions of key passes and assists.
- **Stable isn't the same as valuable.** A stat can be reliable and still matter little for winning matches. This study measures how quickly stats settle, not how important they are.
